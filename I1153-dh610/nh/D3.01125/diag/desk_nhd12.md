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
