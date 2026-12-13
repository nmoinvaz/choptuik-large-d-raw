# Forecast, D 3.011, M 320 (nh3110r), sigma 9.2365, --newton 3 --compare (written 2026-12-12 17:26 UTC, before the main run; lane B, 8 threads)

Basis: sigma by the task's rule from D 3.04 and D 3.0425 (slope -0.2706), extrapolated over ln(D-3) from -3.2 to -4.5:
no lam below D 3.04 is known yet, so sigma may sit more than the 0.5 guard from lam. Chart check |F| 6.399e-07 on a fresh
plan (t5: segment 5 [0.0025, 0.005] has 92 stored steps against 365 fresh); the state solves its stored plan to 1e-27.
One mixed Newton step at M 320 took 5517 s on the Mac Air (t5). Block factor of D 3.0425 M 320 took 4806 s beside 8
threads. Lane A runs D 3.026 M 384 (Newton, 10 threads) beside it. Newton steps 2 and 3 may start at a floor below
1e-20 and cut by less than 10x there. Guard 0.5.

| quantity | forecast | range |
|---|---|---|
| Newton step seconds (each) | 5500 s | 3500 to 9500 |
| \|F\| after Newton step 1, 2, 3 | 1e-12, 1e-24, 1e-27 | step 1 1e-15 to 1e-9; end below 1e-20 (bar) |
| dDelta of Newton step 1 | 1e-9 | 1e-12 to 1e-5 |
| factor seconds | 5000 s | 3800 to 8000 |
| peak memory (max RSS) | 3.0 GB | 2.2 to 5 |
| steps | 6 | 4 to 12 (sigma may be off) |
| seconds per step | 55 s | 40 to 110 |
| whole run | 22500 s | 15000 to 36000 |
| lam | 9.24 | 8.5 to 10.2 (guard 0.5 around 9.2365: odds of landing outside about 1 in 3) |
| lam(after) - lam(before) | 1e-8 | 1e-12 to 1e-4 (either sign) |

Restarted 17:31 UTC on rii.py 8259d1c4 with `--save` by the coordinator's order; this forecast, sigma and bars are unchanged. The first start (17:26, ed15ac91) was stopped after 5 min in the first Newton step.

## Revised 2026-12-12 21:52 UTC after t5's step-count note (the table above stays as the first forecast, to be scored too)

Plan steps (sum of segment steps, from the state's meta segs): stored 2531, fresh 4583 (t5 counts 4584), ratio 1.811. t5's revised factor forecast: 6091 s x 1.81 = 11000 s (8000 to 14000).

| quantity | revised forecast | range |
|---|---|---|
| factor seconds | 11000 s | 8000 to 14000 (t5) |
| seconds per step | 100 s | 72 to 200 (the first forecast x 1.81) |
| cap: report before killing | 28000 s of factorization with no new log line | twice the revised upper end |

## Scored (run ended 2026-12-13 00:33:49 UTC, rc 0, started 2026-12-12 17:31:37; the main run is NOT converged)

| quantity | first forecast (range) | revised (range) | actual | |
|---|---|---|---|---|
| Newton step seconds (each) | 5500 (3500 to 9500) | | 2032, 1750, 1808 | miss, 3x low |
| \|F\| after Newton steps 1, 2, 3 | 1e-12, 1e-24, 1e-27 | | 3.955e-12, 3.456e-22, 1.125e-27 | in range; end below 1e-20 (bar met) |
| dDelta of Newton step 1 | 1e-9 (1e-12 to 1e-5) | | +1.227e-10 | in range |
| factor seconds | 5000 (3800 to 8000) | 11000 (8000 to 14000) | 14397 | miss: 1.8x the first upper end, 3% above the revised upper end |
| peak memory (max RSS) | 3.0 GB (2.2 to 5) | | 4.08 GB | in range |
| steps | 6 (4 to 12) | | 16, the cap, unconverged | miss: sigma was 0.476 from lam (ratio 0.254 per step) |
| seconds per step | 55 (40 to 110) | 100 (72 to 200) | 147 to 242, mean 189 (16 steps) | first: miss high; revised: in range, 5 of 16 above 200 |
| whole run | 22500 (15000 to 36000) | | 25332 | in range |
| lam | 9.24 (8.5 to 10.2) | | 8.76032653 | in range (guard: 0.476 from sigma, inside 0.5) |
| lam(after) - lam(before) | 1e-8 (1e-12 to 1e-4, either sign) | | -2.762e-11 | in range, but it contains the main run's unconverged tail |

The forecast gave "steps 6 (4 to 12), sigma may be off". The error of sigma, not the count of steps in the transient, set the cap. The rate law of desk/steps_law.py came from this run and job 1.

Compare phase: 15 steps at tol 1e-13 (150 s each, 2260 s), from the main run's unconverged state; lam(before) 8.760326525805019, converged to 2e-16. The main's lam 8.760326525777404 differs from it by -2.76e-11. The main tail (Aitken from steps 14 to 16, ratio 0.2544) is -2.2e-10, so the Newton effect is near -2.5e-10 (an extrapolation); job 5b measures lam of the Newton state converged.
