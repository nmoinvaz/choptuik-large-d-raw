// walk.rs -- the criterion `walk` and `decayed` shapes of benches/series.rs without criterion: mullow by the NTT and by
// the f64 tiles (MUT_NO_NTT), minimum and median of REPS timed calls after one warm-up call, one thread.
// usage: walk [REPS]
use multidouble::native::{DV, OV, QV, V8};
use multidouble::od::OD;
use multidouble::series::{mullow, Cfg, Expansion, MUT_NO_NTT};
use multidouble::simd::Native;
use std::time::Instant;

struct Rng(u64);

impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9e37_79b9_7f4a_7c15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^ (z >> 31)
    }
    fn unit(&mut self) -> f64 {
        (self.next() >> 11) as f64 / (1u64 << 53) as f64
    }
}

fn drifting<E: Expansion<Native>>(r: &mut Rng, len: usize, rate: f64, step: f64) -> Vec<E> {
    let mut w = 0.0;
    (0..len)
        .map(|i| {
            w += step * (2.0 * r.unit() - 1.0);
            let lanes: [OD; 8] = std::array::from_fn(|_| {
                let mut x = [0.0f64; 8];
                x[0] = (if r.next() & 1 == 0 { 1.0 } else { -1.0 })
                    * (1.0 + r.unit())
                    * (r.unit() - 4.0 - rate * i as f64 * std::f64::consts::LOG2_E + w).exp2();
                for j in 1..8 {
                    x[j] = (r.unit() - 0.5) * x[j - 1].abs() * (-52.0f64).exp2();
                }
                OD::new(x)
            });
            let p: Vec<V8> = (0..E::NP)
                .map(|q| V8::from_array(std::array::from_fn(|l| lanes[l].x[q])))
                .collect();
            E::from_parts(&p)
        })
        .collect()
}

fn time<E: Expansion<Native>>(name: &str, group: &str, side: usize, n: usize, rate: f64, step: f64, reps: usize) {
    let mut r = Rng(0xa1c + side as u64 + (rate * 1e3) as u64);
    let (a, b) = (drifting::<E>(&mut r, side, rate, step), drifting::<E>(&mut r, side, rate, step));
    let mut res = [(0.0, 0.0); 2];
    for (i, mutate) in [0u8, MUT_NO_NTT].into_iter().enumerate() {
        let cfg = Cfg { mutate, ..Cfg::default() };
        let mut acc = vec![E::acc_zero(); n];
        let mut ts = Vec::new();
        for k in 0..=reps {
            acc.iter_mut().for_each(|x| *x = E::acc_zero());
            let t0 = Instant::now();
            let st = mullow(&a, &b, n, &cfg, &mut acc);
            let dt = t0.elapsed().as_secs_f64();
            if k > 0 {
                ts.push(dt);
            } else if i == 0 {
                println!("  stats {name} {group} {side}: pairs {} tiles {} ntt {} blocks {:?} digits {}", st.pairs, st.tiles, st.ntt, st.blocks, st.digits);
            }
        }
        ts.sort_by(|x, y| x.partial_cmp(y).unwrap());
        res[i] = (ts[0], ts[ts.len() / 2]);
    }
    println!(
        "{group} {name} {side} n {n}: ntt min {:.1} med {:.1} ms, f64 min {:.1} med {:.1} ms, min change {:+.1}%",
        res[0].0 * 1e3,
        res[0].1 * 1e3,
        res[1].0 * 1e3,
        res[1].1 * 1e3,
        (res[0].0 / res[1].0 - 1.0) * 100.0
    );
}

fn main() {
    let reps: usize = std::env::args().nth(1).and_then(|s| s.parse().ok()).unwrap_or(5);
    // WALK_SIDES=1024,2048: full products (n = 2 side - 1) of those sides instead of the D 50000 shapes
    let sides: Option<Vec<usize>> = std::env::var("WALK_SIDES")
        .ok()
        .map(|v| v.split(',').filter_map(|x| x.trim().parse().ok()).collect());
    for (group, rate, step, shapes) in [
        ("walk", 0.0, 1.8, vec![(8192usize, 11535usize), (16384, 21000), (32768, 21000)]),
        ("decayed", 0.02, 0.0, vec![(8192, 11535), (16384, 14000), (32768, 14000)]),
    ] {
        let shapes: Vec<(usize, usize)> = match &sides {
            Some(v) => v.iter().map(|&s| (s, 2 * s - 1)).collect(),
            None => shapes,
        };
        for (side, n) in shapes {
            time::<DV>("dd", group, side, n, rate, step, reps);
            time::<QV>("qd", group, side, n, rate, step, reps);
            time::<OV>("od", group, side, n, rate, step, reps);
        }
    }
}
