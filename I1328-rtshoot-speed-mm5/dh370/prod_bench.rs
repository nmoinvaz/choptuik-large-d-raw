//! rtshoot's products of double-double vectors, as strong.rs and galerkin.rs form them and by multidouble's dd_matmul
use multidouble::dd::DD;
use multidouble::dot::dd_matmul;
use rayon::prelude::*;
use std::time::Instant;
type V = Vec<Vec<DD>>;
fn dot(p: impl Iterator<Item = (DD, DD)>) -> DD { let mut s = DD::ZERO; for (a, b) in p { s = s + a * b; } s }
// strong.rs `times`
fn times(m: &V, c: &V) -> V { let n = m[0].len(); c.par_iter().map(|c| (0..n).map(|i| dot(m.iter().zip(c).map(|(m, &c)| (m[i], c)))).collect()).collect() }
// galerkin.rs `up` and `down` on every field
fn up(e: &V, y: &[DD]) -> Vec<DD> { let m = e.len(); let mut x = vec![DD::ZERO; y.len()]; for i in (0..y.len() / m * m).step_by(m) { for j in 0..m { x[i + j] = dot((0..m).map(|k| (e[k][j], y[i + k]))); } } x }
fn down(e: &V, x: &[DD]) -> Vec<DD> { let m = e.len(); let mut y = vec![DD::ZERO; x.len()]; for i in (0..x.len() / m * m).step_by(m) { for (k, e) in e.iter().enumerate() { y[i + k] = dot(e.iter().copied().zip(x[i..i + m].iter().copied())); } } y }
fn flat<'a>(v: impl Iterator<Item = &'a DD>) -> (Vec<f64>, Vec<f64>) { v.map(|x| (x.hi, x.lo)).unzip() }
/// a (rows of m) times b (m rows of k), a's rows shared out among the threads
fn product(a: &(Vec<f64>, Vec<f64>), b: &(Vec<f64>, Vec<f64>), m: usize, rows: usize) -> (Vec<f64>, Vec<f64>) {
    let k = b.0.len() / m;
    let v: Vec<_> = a.0.par_chunks(rows * m).zip(a.1.par_chunks(rows * m)).map(|(h, l)| dd_matmul(h.len() / m, m, k, (h, l), (&b.0, &b.1), true)).collect();
    let mut r = (vec![], vec![]);
    for (h, l) in v { r.0.extend(h); r.1.extend(l); }
    r
}
fn apart(x: impl Iterator<Item = DD>, r: &(Vec<f64>, Vec<f64>)) -> f64 { x.enumerate().map(|(i, x)| (x - DD { hi: r.0[i], lo: r.1[i] }).hi.abs()).fold(0.0, f64::max) }
fn main() {
    let a: Vec<usize> = std::env::args().skip(1).map(|x| x.parse().unwrap()).collect();
    let (w, n, k) = (a[0], a[1], a[2]);
    let mut seed = 1u64;
    let mut next = || { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; DD { hi: (seed >> 11) as f64 / (1u64 << 52) as f64 - 1.0, lo: ((seed & 1023) as f64 - 512.0) * 1e-20 } };
    let mut make = |r: usize, c: usize| -> V { (0..r).map(|_| (0..c).map(|_| next()).collect()).collect() };
    let (m, c, e) = (make(w, n), make(k, w), make(192, 192));
    println!("{} threads", rayon::current_num_threads());
    let (fm, fc) = (flat(m.iter().flatten()), flat(c.iter().flatten()));
    for _ in 0..2 {
        for rows in [8, 24, 48, 96, 192] {
            let t = Instant::now(); let y = product(&fc, &fm, w, rows); println!("chunks of {rows} rows: {:.2} s {}", t.elapsed().as_secs_f64(), y.0[5]);
        }
        for cols in [64, 256, 1024] {
            let t = Instant::now();
            let v: Vec<_> = (0..n).collect::<Vec<_>>().par_chunks(cols).map(|r| {
                let b: (Vec<f64>, Vec<f64>) = m.iter().flat_map(|m| m[r[0]..r[0] + r.len()].iter().map(|x| (x.hi, x.lo))).unzip();
                dd_matmul(k, w, r.len(), (&fc.0, &fc.1), (&b.0, &b.1), true)
            }).collect();
            println!("blocks of {cols} columns: {:.2} s {}", t.elapsed().as_secs_f64(), v[0].0[5]);
        }
        // one vector at a time, all its fields at once
        let q: V = m[..k].iter().map(|m| m[..n / 192 * 192].to_vec()).collect();
        let fe = flat(e.iter().flatten());
        let t = Instant::now();
        let z: Vec<_> = q.par_iter().map(|q| { let q = flat(q.iter()); dd_matmul(q.0.len() / 192, 192, 192, (&q.0, &q.1), (&fe.0, &fe.1), true) }).collect();
        println!("up, a vector at a time: {:.2} s {}", t.elapsed().as_secs_f64(), z[0].0[5]);
        let t = Instant::now(); let z = product(&flat(q.iter().flatten()), &fe, 192, 64); println!("up, 64 fields at a time: {:.2} s {}", t.elapsed().as_secs_f64(), z.0[5]);
    }
}
