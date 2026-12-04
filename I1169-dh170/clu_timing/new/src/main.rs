use std::time::Instant;

// splitmix64
fn next(s: &mut u64) -> f64 {
    *s = s.wrapping_add(0x9e37_79b9_7f4a_7c15);
    let mut z = *s;
    z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
    z ^= z >> 31;
    (z >> 11) as f64 * (1.0 / (1u64 << 53) as f64) - 0.5
}

fn main() {
    for &n in &[8usize, 32, 128, 256] {
        let ld = n.div_ceil(8) * 8;
        let mut s = 99u64;
        let mut cols = vec![vec![0.0f64; n * ld]; 4];
        for (k, c) in cols.iter_mut().enumerate() {
            for j in 0..n {
                for i in 0..n {
                    c[j * ld + i] = if k % 2 == 0 { next(&mut s) } else { next(&mut s) * 1e-17 };
                }
            }
        }
        let reps = (2_000_000 / (n * n * n)).max(3);
        let mut best = f64::MAX;
        let mut o = None;
        for _ in 0..7 {
            let t = Instant::now();
            for _ in 0..reps {
                o = Some(md::linalg::clu_logdet(n, ld, cols[0].clone(), cols[1].clone(), cols[2].clone(), cols[3].clone(), false).unwrap());
            }
            best = best.min(t.elapsed().as_secs_f64() / reps as f64);
        }
        println!("n {n:4}  {:10.1} us  {:?}", best * 1e6, o.unwrap());
    }
}
