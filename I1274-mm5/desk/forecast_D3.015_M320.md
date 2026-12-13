# Forecast, D 3.015, M 320 (nh3150r), `--match out --plan stored`, sigma 8.2356, no `--newton`, `--tol 1e-15` (written 2026-12-13 01:50 UTC, before the main run; lane A, 10 threads)

Order: t5 (hc 17:23 and the queue changes): job 4 as `--match out --plan stored`, no `--newton`, no `--compare`. Check on that layout (D3.015_M320_out/check.log) |F| 1.568e-28, control (`--mutate=chart`) 1.982e-05, fires.
Sigma by interpolation (t5's rule of 23:40): the quadratic through three measured readings in ln(D-3), ln lam, D 3.026 (7.272968115, job 1), D 3.02 (7.735429940, job 3) and D 3.011 (8.7603265256, job 5, converged to about 2e-10 in the tail); D 3.015 lies inside their range. desk/next_sigma.py: quadratic 8.2356, linear through D 3.02 and D 3.011 8.2127. Leave-one-out on the measured points favors the quadratic: predicting D 3.02 from D 3.04, 3.026, 3.011 it errs by 3.5e-4 (linear from D 3.026 and 3.011: 0.038); predicting D 3.026 from D 3.04, 3.02, 3.011 it errs by 3e-4 (linear 0.025). Expected |lam - sigma| about 1e-3, ratio 0.55 d about 5e-4.

Basis: stored plan 2366 steps (meta segs, summed over segments of nodes - 1); job 3's factor took 7095 s for its 2543-step plan at 10 threads (2.79 s per step), max RSS 2.61 GB, steps 129 to 228 s with 4 to 7 evaluations (step 1 and 2 slowest). Rate law (desk/steps_law.py; observed r/d 0.53 to 0.60 over jobs 1, 3, 5): d about 1e-3 gives 5 steps at tol 1e-15 (3 to 4 for the transient plus the last).

| quantity | forecast | range |
|---|---|---|
| factor seconds | 6600 s | 5300 to 8500 |
| peak memory (max RSS) | 2.5 GB | 2.0 to 3.4 |
| steps | 5 | 4 to 6 |
| seconds per step | 130 s | 100 to 200 |
| whole run | 7500 s | 6000 to 10000 |
| lam | 8.2356 | 8.230 to 8.241 |
| lam - sigma | +5e-4 | -3e-3 to +3e-3 |
| last \|dlam\| / lam | 1e-18 | 1e-21 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 | 1e-22 to 1e-15 (the bar) |
