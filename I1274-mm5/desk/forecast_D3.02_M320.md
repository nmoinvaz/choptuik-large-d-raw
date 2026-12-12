# Forecast, D 3.02, M 320 (nh), sigma 7.7787, no --newton, --tol 1e-15 (written 2026-12-12 23:26 UTC, before the main run; lane A, 10 threads)

Basis: sigma by the task's rule from D 3.04 (6.5129) and D 3.026 (7.27297, job 1, posted next): slope -0.2562. D 3.011's lam (job 5, about 8.76, still iterating) is not posted, so it is not used. Chart check |F| 3.555e-22 on the state's fresh plan (`plan own`, match valley), control 3.309e-06: no Newton step. Plan steps: stored 2543; the fresh plan's count is unknown (job 5: 1.81x the stored, job 1: 1.33x; D 3.02's fresh |F| is already 3.6e-22, so I take 1.0 to 1.5x). Calibration: job 5 factored 4583 steps in 14397 s (3.14 s per step, M 320, beside a 10-thread job); job 1 3785 steps in 16487 s. Lane B runs job 5's compare, then D 3.03 (Newton steps first, then a factorization) beside this job. Guard 0.5. The last step must have |dlam| at most 1e-15 |lam| (--tol 1e-15).

| quantity | forecast | range |
|---|---|---|
| factor seconds | 9500 s | 6500 to 13500 |
| peak memory (max RSS) | 3.2 GB | 2.5 to 4.5 |
| steps | 11 | 8 to 15 (tol 1e-15; job 1 took 8 at tol 1e-13, job 5 more) |
| seconds per step | 130 s | 80 to 220 |
| whole run | 11000 s | 7500 to 17000 |
| lam | 7.72 | 7.4 to 8.1 (interpolating D 3.011 and 3.026 gives about 7.7) |
