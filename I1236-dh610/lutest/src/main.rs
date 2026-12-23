use multidouble::dd::DD;
use multidouble::linalg::DDLu;
fn rd(p: &str) -> Vec<f64> {
    let b = std::fs::read(p).unwrap();
    b.chunks(8).map(|c| f64::from_le_bytes(c.try_into().unwrap())).collect()
}
fn ri(p: &str) -> Vec<usize> {
    let b = std::fs::read(p).unwrap();
    b.chunks(8).map(|c| i64::from_le_bytes(c.try_into().unwrap()) as usize).collect()
}
fn pad(a: &[f64], n: usize) -> (Vec<f64>, usize) {
    let ld = (n + 7) / 8 * 8;
    let mut o = vec![0.0; ld * n];
    for j in 0..n { o[j * ld..j * ld + n].copy_from_slice(&a[j * n..(j + 1) * n]); }
    (o, ld)
}
fn fac(n: usize, ld: usize, h: Vec<f64>, l: Vec<f64>) -> Result<DDLu, String> {
    match std::env::var("LU").as_deref() {
        Ok("unblocked") => DDLu::factor_unblocked(n, ld, h, l, true),
        Ok("blocked") => DDLu::factor_blocked(n, ld, h, l, true),
        _ => DDLu::factor(n, ld, h, l, true),
    }
}
fn main() {
    let n = 1281;
    let (jh, ld) = pad(&rd("Jh.bin"), n);
    let (jl, _) = pad(&rd("Jl.bin"), n);
    let (bh, bl) = (rd("bh.bin"), rd("bl.bin"));
    let lu = fac(n, ld, jh, jl).unwrap();
    let mut b: Vec<DD> = (0..n).map(|i| DD { hi: bh[i], lo: bl[i] }).collect();
    lu.solve(&mut b);
    let n2 = 2 * n;
    let (ah, ld2) = pad(&rd("Ah.bin"), n2);
    let (al, _) = pad(&rd("Al.bin"), n2);
    let (rr, cc) = (ri("rr.bin"), ri("cc.bin"));
    let sh: usize = std::env::var("SHIFT").ok().and_then(|v| v.parse().ok()).unwrap_or(0);
    let (mut ah, mut al) = (ah, al);
    if sh > 0 {
        // contiguous: J at rows/cols sh..sh+n, J again after, sh leading identity rows
        ah.iter_mut().for_each(|x| *x = 0.0); al.iter_mut().for_each(|x| *x = 0.0);
        let (j0, _) = pad(&rd("Jh.bin"), n); let (j1, _) = pad(&rd("Jl.bin"), n);
        let ldn = (n + 7) / 8 * 8;
        for j in 0..n { for i in 0..n {
            ah[(sh + j) * ld2 + sh + i] = j0[j * ldn + i]; al[(sh + j) * ld2 + sh + i] = j1[j * ldn + i];
        } }
        for k in 0..sh { ah[k * ld2 + k] = 1.0; }
        for k in sh + n..n2 { ah[k * ld2 + k] = 1.0; }
    }
    let lu2 = fac(n2, ld2, ah, al).unwrap();
    let mut b2 = vec![DD { hi: 0.0, lo: 0.0 }; n2];
    for i in 0..n { b2[if sh > 0 { sh + i } else { rr[i] }] = DD { hi: bh[i], lo: bl[i] }; }
    lu2.solve(&mut b2);
    let rep = |p: &Vec<usize>| { let mut id: Vec<usize> = (0..p.len()).collect(); let mut o = vec![0; p.len()];
        for k in 0..p.len() { id.swap(k, p[k]); o[k] = id[k]; } o };
    let (o1, o2) = (rep(&lu.perm), rep(&lu2.perm));
    let mut inv = vec![usize::MAX; n2]; for i in 0..n { inv[rr[i]] = i; }
    let mut bad = 0; let mut first = usize::MAX;
    for k in 0..n { let r = o2[cc[k]]; if inv[r] != o1[k] { bad += 1; if first == usize::MAX { first = k; } } }
    println!("pivot rows differing: {bad} of {n}, first at step {first}");
    let mut dl = 0; let mut dh = 0; let mut mx = 0.0f64;
    for i in 0..n {
        let y = b2[if sh > 0 { sh + i } else { cc[i] }];
        if y.hi != b[i].hi { dh += 1; }
        if y.lo != b[i].lo { dl += 1; }
        mx = mx.max(((y.hi - b[i].hi) + (y.lo - b[i].lo)).abs() / b[i].hi.abs().max(1e-300));
    }
    println!("embedded doubled vs real: hi differ {dh} lo differ {dl} max rel {mx:e}");
}
