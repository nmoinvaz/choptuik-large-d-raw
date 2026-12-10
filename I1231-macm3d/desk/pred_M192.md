# D 3.72, 3.74, 3.75, 3.76, 3.78, 3.8 at M 192, default f64 Jacobian, ks 400: predictions, written 2026-12-10 11:40 UTC before the first start
Command (run_point.py, HP choptuik-i1153m3/hp, venv-macm3-i1153): highm_check.py lift --M=192 --start=inputs/lift1231_D<D>_M160.npz --threads=4
--tag=lift1231 --no_dtau_timing --ks=400 (kc 100 from the start). Resumes lift1231_p1_D<D>_M192_ckpt.npz (pass 1, |F| 2e-11 to 1e-10 at ks 250).
Two lanes in the end, each 4 threads (one M 128 point and one M 192 point at a time).

Predictions for each of the six points:
- Converges in both passes to |F| <= 1e-28: 55%. (No exact Jacobian above M 128; the f64 steps stalled at lam 1/16 to 1/4 at ks 250, as the M 128 ones did
  before the exact steps. dh170's ks 400 at M 128 converged with exact steps; I have no f64 ks 400 run to compare.)
- Start |F| at ks 400: 1e-11 to 2e-10 (the ks 250 checkpoints were at 1.9e-11 to 6.9e-11 and fail_tails reads tail_h 1.5e-11 to 8.3e-11).
- Wall at 4 threads if it converges: 1300 s (900 to 2000): pass 1 two to four calls of 190 to 210 s (the old M 192 calls at 4 threads), a re-plan, pass 2 two to three
  calls of 120 s, one timing step. Limit (2x): 2600 s. If it does not converge the stop rule ends it earlier or at the limit.
- Peak RSS: 2 to 5 GB (the M 160 lifts held under 3 GB; M 192 f64 Jacobian is 1.7x larger).
- tail_h at the end below 1e-50 (M 160 ended 2e-41 at ks 250 with ratio 0.89; at ks 400 the terms fall by 0.89^150 = 2e-8 more).

| D | M 160 Delta (hi+lo) change M 128 -> 160 | predicted |Delta(192) - Delta(160)| | table err (M 80, dM neighbours) |
|---|---|---|---|
| 3.72 | -5.48e-15 | 1e-16 (1e-17 to 1e-15) | 1.3e-9 |
| 3.74 | -5.30e-15 | 1e-16 | 1.3e-9 |
| 3.75 | -4.57e-15 | 9e-17 | 1.3e-9 |
| 3.76 | -3.67e-15 | 7e-17 | 1.3e-9 |
| 3.78 | -1.89e-15 | 4e-17 | 1.3e-9 |
| 3.8 | -6.71e-16 | 1e-17 | 1.3e-9 |
Rule used: the 128 -> 160 change divided by 50 (LOW_D.md: the next M step is 50 to 90x smaller at D 3.05); an extrapolation, factor 10 either way, not an error bar.
The M step is the estimator of the point's error (issue text), not a bound; the table err of these six is a 3-neighbour estimate and is 1e7 larger.
