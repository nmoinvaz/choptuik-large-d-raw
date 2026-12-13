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

## Scored (2026-12-13 07:57 UTC, job rc 0)

| quantity | forecast (range) | measured | |
|---|---|---|---|
| pivots | 2.8e-05 .. 1e3 | 2.83e-05 .. 9.50e+02 | hit |
| factor seconds | 6400 (5300 to 8500) | 6217 (2.63 s per plan step) | hit |
| peak memory | 2.5 GB (2.0 to 3.4) | 2.61 GB | hit |
| steps | 4 (3 to 5) | 5 | hit, at the top: step 4's change 2.2e-14 is 2.7e-15 of lam, above the 1e-15 bar |
| seconds per step | 150 (100 to 230) | 156, 129, 103, 103, 103 | hit |
| whole run | 7100 (5800 to 9500) | 6852 | hit |
| lam | 8.23479 (8.2345 to 8.2350) | 8.2354556114722077698 | MISS by 6.7e-4 (above the range) |
| last \|dlam\| / lam | 1e-18 (1e-21 to 1e-15) | 1.09e-18 | hit |
| residual | 1e-19 (1e-22 to 1e-15) | 1.467e-24 | MISS below the range (smaller) |
| \|lam - sigma\| | 1e-5 (1e-6 to 1e-3) | 6.56e-4 | hit, near the top |

The lam miss: the forecast took the out run's iterates 8.234787 and 8.234790 as a reading. They were not one, since the out run's factor is not an inverse at that layout (pivots 1e17). The stored lam is 8.23545561147, so 3.015's gamma is 0.121426190265293.

Corrections: 6.568e-04 change at step 1 (correction 4.3e-4), then 1.2e-6, 7.0e-11, 2.2e-14, 9.0e-18; each change is smaller than the last by 570, 1.7e4, 3.1e3 and 2.5e3. Not the 3e-6, 2e-11, 1e-16 of the forecast: sigma was 6.6e-4 away, not 1e-5.
