// Hash of mullow's outputs and stats over products of at most 2^13 terms, to compare two trees bit for bit.
use multidouble::native::{DV, OV, QV, V8};
use multidouble::od::OD;
use multidouble::series::{mullow, Cfg, Expansion};
use multidouble::simd::Native;

struct Rng(u64);
impl Rng {
    fn next_u64(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9e37_79b9_7f4a_7c15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^ (z >> 31)
    }
    fn unit(&mut self) -> f64 {
        (self.next_u64() >> 11) as f64 * (1.0 / (1u64 << 53) as f64)
    }
}

fn rand_od(r: &mut Rng, e: f64) -> OD {
    let sign = if r.next_u64() & 1 == 0 { 1.0 } else { -1.0 };
    let e0 = e.floor();
    let mut x = [0.0f64; 8];
    x[0] = sign * (1.0 + r.unit()) * (e0 - 1.0).exp2();
    for j in 1..8 {
        x[j] = (r.unit() - 0.5) * x[j - 1].abs() * (-52.0f64).exp2();
    }
    OD::new(x)
}

fn make<E: Expansion<Native>>(lanes: &[OD; 8]) -> E {
    let p: Vec<V8> = (0..E::NP).map(|q| V8::from_array(std::array::from_fn(|l| lanes[l].x[q]))).collect();
    E::from_parts(&p)
}

fn decay<E: Expansion<Native>>(r: &mut Rng, rate: f64, len: usize, holes: bool) -> Vec<E> {
    (0..len)
        .map(|i| {
            let lanes: [OD; 8] = std::array::from_fn(|l| {
                if holes && (l == 5 || (i * 7 + l) % 3 == 0) {
                    OD::ZERO
                } else {
                    let e = -rate * (1.0 + 0.05 * l as f64) * i as f64 + 2.0 * (r.unit() - 0.5);
                    rand_od(r, e)
                }
            });
            make(&lanes)
        })
        .collect()
}

fn fnv(h: &mut u64, w: u64) {
    *h = (*h ^ w).wrapping_mul(0x0000_0100_0000_01b3);
}

fn run<E: Expansion<Native>>(name: &str) -> u64 {
    let mut total = 0xcbf2_9ce4_8422_2325u64;
    // MD_HASH_LONG=1: pairs past 2^13 terms (compare with MD_HASH_MUT=128, the f64 route, in the new tree); MD_HASH_MUT=k:
    // Cfg::mutate = k throughout
    let long = std::env::var("MD_HASH_LONG").is_ok();
    let mutate: u8 = std::env::var("MD_HASH_MUT").ok().and_then(|v| v.parse().ok()).unwrap_or(0);
    // (la, lb, n) with la + lb - 1 <= 2^13
    let short: [(usize, usize, usize); 17] = [
        (1, 1, 1), (3, 2, 4), (5, 7, 11), (17, 33, 49), (64, 64, 127), (100, 300, 399), (251, 251, 251),
        (500, 700, 1199), (1000, 1000, 1999), (2048, 2048, 4095), (3000, 5000, 7999), (4096, 4096, 8191),
        (4096, 4097, 8192), (8192, 1, 8192), (1, 8192, 8192), (6000, 2193, 8192), (8000, 100, 5000),
    ];
    let longer: [(usize, usize, usize); 5] =
        [(5000, 5000, 9999), (8192, 8192, 11535), (9000, 5000, 12000), (9000, 9000, 17999), (16384, 16384, 32767)];
    let shapes: &[(usize, usize, usize)] = if long { &longer } else { &short };
    let rates: &[f64] = if long { &[0.0, 0.02] } else { &[0.0, 0.007, 0.02, 0.1, 1.5] };
    for &(la, lb, n) in shapes {
        for (ri, &ra) in rates.iter().enumerate() {
            let rb = rates[(ri + 2) % rates.len()];
            for holes in [false, true].into_iter().take(if long { 1 } else { 2 }) {
                let mut r = Rng(31 + la as u64 + 7 * lb as u64 + 101 * ri as u64);
                let a: Vec<E> = decay(&mut r, ra, la, holes);
                let b: Vec<E> = decay(&mut r, rb, lb, holes);
                for cfg in [Cfg { mutate, ..Cfg::default() }, Cfg { mutate, blocks: false, ..Cfg::default() }, Cfg { mutate, scale: false, ..Cfg::default() }].into_iter().take(if long { 1 } else { 3 }) {
                    let mut acc = vec![E::acc_zero(); n];
                    let st = mullow(&a, &b, n, &cfg, &mut acc);
                    let mut h = 0xcbf2_9ce4_8422_2325u64;
                    for x in acc.iter().map(E::acc_fin) {
                        for q in 0..E::NP {
                            for v in x.part(q).to_array() {
                                fnv(&mut h, v.to_bits());
                            }
                        }
                    }
                    for w in [st.calls, st.pairs, st.direct, st.tiles, st.fallback, st.blocks.0, st.blocks.1, st.digits] {
                        fnv(&mut h, w as u64);
                    }
                    fnv(&mut h, st.max_frac.to_bits());
                    fnv(&mut total, h);
                }
            }
        }
        println!("{name} ({la}, {lb}, {n}) {total:016x}");
    }
    total
}

fn main() {
    let (d, q, o) = (run::<DV>("DV"), run::<QV>("QV"), run::<OV>("OV"));
    println!("HASH {d:016x} {q:016x} {o:016x}");
}
