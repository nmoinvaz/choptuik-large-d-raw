//! Scalar replica of series.rs's pair(): packed digit FFTs, unpack, fma-chain conv, inverse, 1/(4L) scale.
//! Measures the worst |z - c| (z the inverse's scaled value, c the exact integer) for full-magnitude digits.
use multidouble::dd::DD;

type C = (f64, f64);

struct Tb {
    tw: Vec<C>,
    rev: Vec<usize>,
}

fn tables(m: usize, exact: bool) -> Tb {
    let l = 1usize << m;
    let tw = (0..l / 2)
        .map(|k| {
            if exact {
                // exactly rounded cos, sin of -2 pi k / L from DD (7.85 u^2 relative, rounded to nearest f64)
                let ang = mul_dd_f64(DD::TWO_PI, k as f64).mul_pwr2(1.0 / l as f64);
                let (s, c) = ang.sin_cos();
                (c.hi, -s.hi)
            } else {
                let a = -2.0 * std::f64::consts::PI * k as f64 / l as f64;
                (a.cos(), a.sin())
            }
        })
        .collect();
    let rev = (0..l).map(|i| if m == 0 { 0 } else { i.reverse_bits() >> (usize::BITS as usize - m) }).collect();
    Tb { tw, rev }
}

// DD times an exact f64 (k < 2^17): two-product by fma
fn mul_dd_f64(a: DD, k: f64) -> DD {
    let p = a.hi * k;
    let e = a.hi.mul_add(k, -p);
    DD::new(p, e + a.lo * k)
}

fn fft_dif(x: &mut [C], tb: &Tb) {
    let l = x.len();
    let mut h = l / 2;
    while h >= 1 {
        let step = l / (2 * h);
        for g in (0..l).step_by(2 * h) {
            for k in 0..h {
                let (wr, wi) = tb.tw[k * step];
                let (ur, ui) = x[g + k];
                let (vr, vi) = x[g + k + h];
                x[g + k] = (ur + vr, ui + vi);
                let (dr, di) = (ur - vr, ui - vi);
                x[g + k + h] = (dr.mul_add(wr, -(di * wi)), dr.mul_add(wi, di * wr));
            }
        }
        h /= 2;
    }
}

fn ifft_dit(x: &mut [C], tb: &Tb) {
    let l = x.len();
    let mut h = 1;
    while h < l {
        let step = l / (2 * h);
        for g in (0..l).step_by(2 * h) {
            for k in 0..h {
                let (wr, wi) = tb.tw[k * step];
                let (vr, vi) = x[g + k + h];
                let tr = vr.mul_add(wr, vi * wi);
                let ti = vi.mul_add(wr, -(vr * wi));
                let (ur, ui) = x[g + k];
                x[g + k] = (ur + tr, ui + ti);
                x[g + k + h] = (ur - tr, ui - ti);
            }
        }
        h *= 2;
    }
}

fn cmac(ar: &mut f64, ai: &mut f64, x: &[f64; 3], y: &[f64; 2]) {
    *ar = x[0].mul_add(y[0], x[2].mul_add(y[1], *ar));
    *ai = x[0].mul_add(y[1], x[1].mul_add(y[0], *ai));
}

/// series.rs conv, weights q0..=2t-2 (q0 = 0 here), c[2q], c[2q+1] = (re, im)
fn conv(x: &[[f64; 3]], y: &[[f64; 2]], t: usize, c: &mut [f64]) {
    let qe = 2 * t - 2;
    let mut q = 0;
    while q < qe {
        let (lo, hi) = (q.saturating_sub(t - 1), q.min(t - 1));
        let (lo1, hi1) = ((q + 1).saturating_sub(t - 1), (q + 1).min(t - 1));
        let (mut ar, mut ai, mut br, mut bi) = (0.0, 0.0, 0.0, 0.0);
        if lo < lo1 {
            cmac(&mut ar, &mut ai, &x[lo], &y[q - lo]);
        }
        let mut p = y[q + 1 - lo1];
        for (xv, y0) in x[lo1..=hi].iter().zip(y[q - hi..=q - lo1].iter().rev()) {
            ar = xv[0].mul_add(y0[0], xv[2].mul_add(y0[1], ar));
            ai = xv[0].mul_add(y0[1], xv[1].mul_add(y0[0], ai));
            br = xv[0].mul_add(p[0], xv[2].mul_add(p[1], br));
            bi = xv[0].mul_add(p[1], xv[1].mul_add(p[0], bi));
            p = *y0;
        }
        if hi1 > hi {
            cmac(&mut br, &mut bi, &x[hi1], &y[q + 1 - hi1]);
        }
        let j = 2 * q;
        c[j] = ar;
        c[j + 1] = ai;
        c[j + 2] = br;
        c[j + 3] = bi;
        q += 2;
    }
    if q == qe {
        let (lo, hi) = (q.saturating_sub(t - 1), q.min(t - 1));
        let (mut ar, mut ai) = (0.0, 0.0);
        for (xv, yv) in x[lo..=hi].iter().zip(y[q - hi..=q - lo].iter().rev()) {
            cmac(&mut ar, &mut ai, xv, yv);
        }
        c[2 * q] = ar;
        c[2 * q + 1] = ai;
    }
}

const MAGIC: f64 = 6755399441055744.0;
fn rnd(x: f64) -> f64 {
    (x + MAGIC) - MAGIC
}

/// digits dx[r][i], dy[r][j] (integers as f64); returns the scaled inverse values z[q][k], k < la + lb - 1
fn run(dx: &[Vec<f64>], dy: &[Vec<f64>], m: usize, tb: &Tb) -> Vec<Vec<f64>> {
    let t = dx.len();
    let l = 1usize << m;
    let mut xs: Vec<Vec<C>> = (0..t / 2)
        .map(|u| {
            let mut s = vec![(0.0, 0.0); l];
            for i in 0..dx[0].len() {
                s[i] = (dx[2 * u][i], dx[2 * u + 1][i]);
            }
            fft_dif(&mut s, tb);
            s
        })
        .collect();
    let mut ys: Vec<Vec<C>> = (0..t / 2)
        .map(|u| {
            let mut s = vec![(0.0, 0.0); l];
            for j in 0..dy[0].len() {
                s[j] = (dy[2 * u][j], dy[2 * u + 1][j]);
            }
            fft_dif(&mut s, tb);
            s
        })
        .collect();
    let nq = 2 * t - 1 + (2 * t - 1) % 2;
    let mut vs: Vec<Vec<C>> = vec![vec![(0.0, 0.0); l]; nq / 2];
    let mut xh = vec![[0.0f64; 3]; t];
    let mut yh = vec![[0.0f64; 2]; t];
    let mut cq = vec![0.0f64; 2 * nq];
    for f in 0..=l / 2 {
        let (pf, pg) = (tb.rev[f], tb.rev[(l - f) & (l - 1)]);
        for u in 0..t / 2 {
            let (z, w) = (xs[u][pf], xs[u][pg]);
            let (ei, oi) = (z.1 - w.1, w.0 - z.0);
            xh[2 * u] = [z.0 + w.0, ei, -ei];
            xh[2 * u + 1] = [z.1 + w.1, oi, -oi];
            let (z, w) = (ys[u][pf], ys[u][pg]);
            yh[2 * u] = [z.0 + w.0, z.1 - w.1];
            yh[2 * u + 1] = [z.1 + w.1, w.0 - z.0];
        }
        conv(&xh, &yh, t, &mut cq);
        for u in 0..nq / 2 {
            let (er, ei, or, oi) = (cq[4 * u], cq[4 * u + 1], cq[4 * u + 2], cq[4 * u + 3]);
            if pf == pg {
                vs[u][pf] = (er, or);
            } else {
                vs[u][pf] = (er - oi, ei + or);
                vs[u][pg] = (er + oi, or - ei);
            }
        }
    }
    xs.clear();
    ys.clear();
    for s in vs.iter_mut() {
        ifft_dit(s, tb);
    }
    let sc = 0.25 / l as f64;
    let lc = dx[0].len() + dy[0].len() - 1;
    let mut z = vec![vec![0.0; lc]; 2 * t - 1];
    for q in 0..2 * t - 1 {
        for k in 0..lc {
            let v = if q % 2 == 0 { vs[q / 2][k].0 } else { vs[q / 2][k].1 };
            z[q][k] = v * sc;
        }
    }
    z
}

// ---- exact convolution of two +-1 patterns by a Goldilocks NTT ----
const P: u64 = 0xffff_ffff_0000_0001;
fn mulm(a: u64, b: u64) -> u64 {
    ((a as u128 * b as u128) % P as u128) as u64
}
fn powm(mut a: u64, mut e: u64) -> u64 {
    let mut r = 1;
    while e > 0 {
        if e & 1 == 1 {
            r = mulm(r, a);
        }
        a = mulm(a, a);
        e >>= 1;
    }
    r
}
fn ntt(a: &mut [u64], inv: bool) {
    let n = a.len();
    let mut j = 0;
    for i in 1..n {
        let mut bit = n >> 1;
        while j & bit != 0 {
            j ^= bit;
            bit >>= 1;
        }
        j ^= bit;
        if i < j {
            a.swap(i, j);
        }
    }
    let mut len = 2;
    while len <= n {
        let mut w = powm(7, (P - 1) / len as u64);
        if inv {
            w = powm(w, P - 2);
        }
        for i in (0..n).step_by(len) {
            let mut wn = 1;
            for k in 0..len / 2 {
                let (u, v) = (a[i + k], mulm(a[i + k + len / 2], wn));
                a[i + k] = ((u as u128 + v as u128) % P as u128) as u64;
                a[i + k + len / 2] = ((u as u128 + P as u128 - v as u128) % P as u128) as u64;
                wn = mulm(wn, w);
            }
        }
        len <<= 1;
    }
    if inv {
        let ni = powm(n as u64, P - 2);
        for x in a.iter_mut() {
            *x = mulm(*x, ni);
        }
    }
}
fn conv_exact(sx: &[i64], sy: &[i64], l: usize) -> Vec<i64> {
    let enc = |v: i64| if v >= 0 { v as u64 } else { P - (-v) as u64 };
    let mut a = vec![0u64; l];
    let mut b = vec![0u64; l];
    for (i, &v) in sx.iter().enumerate() {
        a[i] = enc(v);
    }
    for (i, &v) in sy.iter().enumerate() {
        b[i] = enc(v);
    }
    ntt(&mut a, false);
    ntt(&mut b, false);
    for i in 0..l {
        a[i] = mulm(a[i], b[i]);
    }
    ntt(&mut a, true);
    a.iter().map(|&v| if v > P / 2 { -((P - v) as i64) } else { v as i64 }).collect()
}

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9e37_79b9_7f4a_7c15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^ (z >> 31)
    }
}

fn pattern(name: &str, n: usize, rng: &mut Rng) -> Vec<i64> {
    (0..n)
        .map(|i| match name {
            "flat" => 1,
            "alt" => if i % 2 == 0 { 1 } else { -1 },
            "sq8" => if (i / 4) % 2 == 0 { 1 } else { -1 },
            "sq64" => if (i / 32) % 2 == 0 { 1 } else { -1 },
            "sqL/4" => if (i / (n / 4).max(1)) % 2 == 0 { 1 } else { -1 },
            "rand" => if rng.next() & 1 == 0 { 1 } else { -1 },
            "chirp" => {
                let ph = (i as u128 * i as u128 % (2 * n as u128)) as f64 / (2 * n) as f64;
                if (2.0 * std::f64::consts::PI * ph).cos() >= 0.0 { 1 } else { -1 }
            }
            "rs" => if (i & (i >> 1)).count_ones() % 2 == 0 { 1 } else { -1 }, // Rudin-Shapiro
            _ => unreachable!(),
        })
        .collect()
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let exact_tw = args.iter().any(|a| a == "--exact-tw");
    let get = |k: &str, d: &str| -> String {
        args.iter().position(|a| a == k).and_then(|i| args.get(i + 1)).cloned().unwrap_or(d.to_string())
    };
    let ms: Vec<usize> = get("--m", "13").split(',').map(|v| v.parse().unwrap()).collect();
    let bs: Vec<i32> = get("--b", "16").split(',').map(|v| v.parse().unwrap()).collect();
    let h: i32 = get("--h", "128").parse().unwrap();
    let pats: Vec<String> = get("--pat", "flat,alt,sq8,sq64,sqL/4,rand,chirp,rs").split(',').map(String::from).collect();
    let mut rng = Rng(12345);
    for &m in &ms {
        let l = 1usize << m;
        let tb = tables(m, exact_tw);
        for &b in &bs {
            let t0 = (424 + h + 7 + b - 1) / b;
            let t = (t0 + t0 % 2) as usize;
            let mag = (1i64 << (b - 1)) as f64;
            let la = l / 2;
            for pat in &pats {
                let sx = pattern(pat, la, &mut rng);
                // y aligned so the output at la - 1 sums |.| of every product term
                let sy: Vec<i64> = (0..la).map(|j| sx[la - 1 - j]).collect();
                let dx: Vec<Vec<f64>> = (0..t).map(|_| sx.iter().map(|&v| v as f64 * mag).collect()).collect();
                let dy: Vec<Vec<f64>> = (0..t).map(|_| sy.iter().map(|&v| v as f64 * mag).collect()).collect();
                let z = run(&dx, &dy, m, &tb);
                let e = conv_exact(&sx, &sy, l);
                let (mut werr, mut wfrac) = (0.0f64, 0.0f64);
                let mut wbad = 0usize;
                for q in 0..2 * t - 1 {
                    let nq = (q + 1).min(2 * t - 1 - q) as f64;
                    for k in 0..la + la - 1 {
                        let c = nq * mag * mag * e[k] as f64;
                        let er = (z[q][k] - c).abs();
                        werr = werr.max(er);
                        wfrac = wfrac.max((z[q][k] - rnd(z[q][k])).abs());
                        if rnd(z[q][k]) != c {
                            wbad += 1;
                        }
                    }
                }
                println!(
                    "m {m:>2} L {l:>6} b {b:>2} t {t:>2} tw {} pat {pat:<6} max|z-c| {werr:.4e} max_frac {wfrac:.4} misrounded {wbad}",
                    if exact_tw { "dd" } else { "libm" }
                );
            }
        }
    }
}
