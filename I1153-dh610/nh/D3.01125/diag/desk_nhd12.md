# jac_diag at the D 3.01125 start and at 3.0115r: predictions, written before either job starts (03:50 UTC 11 Dec 2026)

Order (t5, 03:46 UTC): after 3.01125 and its replan, run `jac_diag.py` on the 3.01125 start (`nh31125s_D3.011250_M320.npz`) and on 3.0115r (`../D3.0115/nh3115r_D3.0115_M320.npz`), two jobs at 5 threads each in parallel, the
same settings as the 3.0150 run (`--A 0.00145 --threads 5`, defaults for `--w 8 --gmres 12`, no `--perturb`; tags nhd31125s and nhd3115r). Question: does the growth of c1 and c2 (64 and 22 here, 1790 at 3.0115) come from the start's distance to
the solution, or from a direction J has at the start but not at the solution?

Baselines (`../D3.015/diag/`, 3.0150 start and the converged 3.0155, same chart, M 320): smallest sigma 5.110e-7 at the 3.0150 start and 4.595e-7 at 3.0155 (its second 5.136e-7, 4.599e-7: pairs; next pair 6.8e-7, 6.3e-7);
the weakest vector sits 100% in the centre series, p1 block, harmonics 311, 313, 309 (3.0150 start) and 303, 305, 301 (3.0155), each 0.024 to 0.030 of the vector; Delta component about 1e-10 to 5e-8.
The 3.0150 start's f64 step: linear model exact (|F + J dz| 4e-12 |F|), but |F(z + dz)| 0.587 |F|. mm5 (via t5): sigma at the solution rises smoothly with falling D, about 6e-7 at 3.0140.

## Predictions (value, range)

1. Smallest sigma at 3.0115r (converged): **8e-7 (5e-7 to 1.2e-6)** (4.6e-7 at 3.0155, about 6e-7 at 3.0140, rising about 9e-8 per 0.001 of D). Weak vector 100% in the centre, p1 block, top harmonic odd, in 295 to 317 (centre of that range 305).
2. Smallest sigma at the 3.01125 start: **within 25% of 3.0115r's** (same value 8e-7; range 5e-7 to 1.2e-6). No weak direction that is new: the sigma 0 and 1 pair at the start is the same pair as at the solution.
3. The weak spans: the 8 weak directions of the start against the 8 of 3.0115r, principal angles from the saved `_weak.npz` by `weak_overlap.py` (in this folder, selftest passes, both mutations fail). Baseline, run at 03:48 UTC
   on the 3.0150 start against the converged 3.0155 (a step of D 0.0005 and a start 4e-3 from its solution): cosines 0.998, 0.998, 0.990, 0.989, 0.928, 0.923, 0.480, 0.462. **Prediction: the four lowest cosines at least 0.95 (0.9 to 1.0),
   the smallest of the eight 0.46 (0.3 to 0.7)**; the pairs and the weak sector (top p1 harmonics of the centre) stay as they are.
4. Linear model at the 3.01125 start, lam 1: |F + J dz| below 1e-10 |F|, and |F(z + dz)| 0.26 |F| (0.2 to 0.3), the measured call 1 of the pilot (1.07e-3 / 4.08e-3). F by block: the start's maximum in a node block of the valley segment, as at 3.0150.
5. What it settles, as predicted: the weak direction is the same at the start and at the solution, with the same sigma, so the growth of c1 and c2 comes from the start's distance from the solution (the nonlinear remainder of the step, |dz| 1.8 at call 1),
   not from a direction J has at the start and not at the solution. If the start's smallest sigma is under 4e-7 (half of the solution's) or the cosine of its two lowest directions with the solution's is under 0.9, this prediction fails.

## Results (06:03 UTC 11 Dec 2026; both jobs 2322 s, f64 step 2261 and 2264 s, 5 threads each, run alone side by side; raw files nhd31125s_*, nhd3115r_*)

Weakest sigmas (start | 3.0115r): 7.552e-7 | 7.793e-7; 9.599e-7 | 9.355e-7; 9.640e-7 | 9.464e-7; 1.184e-6 | 1.141e-6; 1.185e-6 | 1.142e-6; 1.432e-6 | 1.395e-6; 1.441e-6 | 1.397e-6; 1.654e-6 | 1.614e-6.
Sigma 0 at both: centre section 100%, p1 harmonics 63, 43, 57 (start) and 63, 57, 55 (solution), **Delta component 5.2e-6 | 5.2e-6** (all others 1e-9 to 8e-9). Sigmas 1-2 (a pair): p1 k 311/309/313 (start), 313/315/311 (solution). Pairs 3-4 at k 309 / 299, 5-6 at k 315, 263 / 287, 7 at k 315 / 279.
Weak spans (`weak_overlap.py`, start against 3.0115r): principal cosines 0.9997, 0.9971, 0.9934, 0.9846, 0.9023, 0.8160, 0.3283, 0.0372. Per column of the start: 0.9997, 0.966, 0.966, 0.846, 0.880, 0.640, 0.414, 0.777.
Linear model at the start, lam 1: |F + J dz| 3.57e-14 (8.8e-12 |F|); |F(z + dz)| 1.073e-3 (0.263 |F|; the pilot's call 1 gave 1.07e-3). lam 1.5: 5.0e-1 |F| linear, 1.9e4 |F| actual. |dz| 1.832, pivots 2.69e-5 to 37.8. F at the start by block: horizon block 21 4.08e-3 (m, k 160), node 6 3.85e-3 (p, k 52), valley segment 2.2e-3.
At 3.0115r the f64 step is at the floor (|F| 6.4e-28, |dz| 4.9e-26); the linear model holds to 7.8e-13 |F|; lam 1 |F(z + dz)| 0.527 |F|.

Scores: 1 smallest sigma at 3.0115r 7.79e-7 (8e-7, 5e-7 to 1.2e-6): **hit on size; missed on the vector**: the weak vector is not the k ~ 305 one but p1 k 63 with a Delta component 5e-6 (written: top harmonic odd, in 295 to 317). The k 311 pair has sigma 9.4e-7 here (5.1e-7 at 3.0150).
2 start's smallest sigma 7.55e-7, 3.1% below the solution's (within 25%): hit; no new weak direction: hit (same k 63 vector).
3 four lowest cosines 0.9997, 0.9971, 0.9934, 0.9846 (>= 0.95): hit; smallest of the eight 0.037 (0.46, 0.3 to 0.7): **missed below**. The 7th and 8th directions belong to near-degenerate groups cut at 8, so the span's smallest cosine is not a measure of a changed direction.
4 linear model 8.8e-12 |F| (< 1e-10): hit; |F(z + dz)| 0.263 |F| (0.26, 0.2 to 0.3): hit; F's maximum at the start in the horizon block 21, not a node block of the valley segment: **missed** (written: valley segment node block).
5 the weak direction (sigma 0) is the same at the start and at the solution, sigma within 3%, cosine 0.9997: holds. The refuting conditions (start's sigma under 4e-7, lowest cosines under 0.9) did not occur.
