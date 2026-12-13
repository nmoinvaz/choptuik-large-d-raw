# Forecast, D 3.015, M 320 (nh3150r), job 4 rerun, `--match valley --plan stored`, sigma 8.2348, no `--newton`, `--tol 1e-15 --max_it 16`, block, 10 threads (written 2026-12-13 04:03 UTC, before the run; lane A after the pilot runs)

Why: the first run (`D3.015_M320_out/`, `--match out`) had pivots 2.83e-05 .. 1.08e+17 and did not contract (corrections 0.11, 0.10, 0.22, 0.34 after step 2; lam 8.2347871, 8.2347896); killed after step 6 by t5's order of 03:59 UTC. The valley layout runs the segments from the match node inward, as jobs 1, 3, 5 and 5b (pivots at most 1.7e3).
Check on this layout (`D3.015_M320_vs/check.log`): |F| 1.380e-22 (plan stored, match 6, chart designed); control (`--mutate=chart`) 4.258e-05 fires. (`D3.015_M320/`, own plan: 2.067e-16.)
Sigma 8.2348 is t5's value, from the out run's iterates 8.234787 and 8.234790 (not a converged reading, since its factor is not an inverse to O(1)); the interpolated sigma was 8.2356. Expected |lam - sigma| 1e-5 [1e-6 to 1e-3].
Basis: stored plan 2366 steps; job 4's factor took 6327 s at 10 threads (2.67 s per step), job 3's 7095 s at 2543 steps (2.79). Step time at 10 threads in jobs 3: 129 to 228 s with 4 to 7 evaluations. Stop rule from t5 (03:59): a pivot range above 1e6 at the factor stops the run and is reported.

| quantity | forecast | range |
|---|---|---|
| pivots | 2.8e-05 .. 1e3 | max below 1e6 (the stop rule) |
| factor seconds | 6400 s | 5300 to 8500 |
| peak memory (max RSS) | 2.5 GB | 2.0 to 3.4 |
| steps | 4 | 3 to 5 (d about 1e-5: changes 3e-6, 2e-11, 1e-16) |
| seconds per step | 150 s | 100 to 230 |
| whole run | 7100 s | 5800 to 9500 |
| lam | 8.23479 | 8.2345 to 8.2350 |
| last \|dlam\| / lam | 1e-18 | 1e-21 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 | 1e-22 to 1e-15 (the bar) |
