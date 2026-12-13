# Forecast, D 3.011, M 320 (nh3110r), job 6, `--match valley --plan stored`, sigma 8.7603, no `--newton`, `--tol 1e-15 --max_it 16`, block, 10 threads (written 2026-12-13 04:03 UTC, before the run; lane A after job 4's rerun)

Order: t5 (03:59 UTC), replacing `--match out` (pivots 1e17 at D 3.015). State nh3110r_D3.0110_M320.npz is the stored-plan state (2531 plan steps) before job 5's Newton polish; job 5b reads the polished state (its plan is the fresh one of 4583 steps, |F| 1.125e-27).
Check on this layout (`D3.011_M320r_vs/check.log`): |F| 1.404e-09 (plan stored, match 6, chart designed); control 2.058e-04 fires. On the out layout it was 8.760e-28 (`D3.011_M320r_out/`).
Sigma 8.7603 (t5); job 5's Aitken value is 8.7603265256, job 5b's is not yet known: |lam - sigma| about 3e-5.
Basis: stored plan 2531 steps; 2.79 s per step at 10 threads, like job 3's 2543 steps (7095 s). Rate law with d 3e-5: changes 1e-5, 2e-10, 3e-15, so the bar is met at step 4.
lam(6) - lam(5b): two different discretizations of D 3.011's solution, the 2531-step stored plan's against the 4583-step fresh plan's, which differ by |F| 6.4e-7 at the state, worth about 2.8e-11 relative (job 5's Newton effect, t5's number) = 2.5e-10 absolute; the valley layout's own mismatch (|F| 1.4e-9) adds about 5e-13. So |lam(6) - lam(5b)| about 2.5e-10 [5e-11 to 1e-9], sign unknown.

| quantity | forecast | range |
|---|---|---|
| pivots | 2.8e-05 .. 1.7e3 | max below 1e6 (the stop rule) |
| factor seconds | 7100 s | 5700 to 9300 |
| peak memory (max RSS) | 2.7 GB | 2.1 to 3.6 |
| steps | 4 | 3 to 5 |
| seconds per step | 150 s | 100 to 230 |
| whole run | 7800 s | 6200 to 10300 |
| lam | 8.76033 | 8.7602 to 8.7605 |
| \|lam(6) - lam(5b)\| | 2.5e-10 | 5e-11 to 1e-9 |
| last \|dlam\| / lam | 1e-18 | 1e-21 to 1e-15 (the bar) |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 | 1e-22 to 1e-15 (the bar) |

## Revision, 2026-12-13 05:35 UTC (t5 05:25 UTC order, before the run)

Job 6 runs on lane B after job 2's factor (about 09:17), at 8 threads, not on lane A at 10. Per step 3.04 s at 8 threads (job 3 and 5b's lane B rate)
instead of 2.79: the factor 7700 s (7400 to 8100) and the whole run **8800 s (7000 to 11500)**. Everything else in this forecast stands.

## Score, 2026-12-13 10:58 UTC (run done, rc 0)

| quantity | forecast | measured | |
|---|---|---|---|
| pivots | 2.8e-05 .. 1.7e3 | 2.90e-05 .. 1.67e3 | hit |
| factor seconds | 7700 s (7400 to 8100, revised) | 8809 s | miss, 14% over: nullvec.py runs (10 threads, 9.2 GB to 14.5 GB) shared the machine from 09:17, as did job 2's rii.py until 08:39 |
| peak memory | 2.7 GB (2.1 to 3.6) | 2.87 GB | hit |
| steps | 4 (3 to 5) | 3 | hit |
| seconds per step | 150 s (100 to 230) | 179, 150, 134 | hit |
| whole run | 8800 s (7000 to 11500) | 9324 s | hit |
| lam | 8.76033 (8.7602 to 8.7605) | 8.76032439 | hit |
| \|lam(6) - lam(5b)\| | 2.5e-10 (5e-11 to 1e-9) | 2.132e-06 | miss by 8500: the forecast took the two readings for one solution on two plans; they differ by 2.4e-7 relative, so the stored plan with the unpolished state's \|F\| 1.4e-9 is not the polished state's problem at that level |
| last \|dlam\| / lam | 1e-18 (1e-21 to 1e-15) | 5.0e-16 | hit, near the bar |
| residual max\|M(lam)x\|/max\|x\| | 1e-19 (1e-22 to 1e-15) | 1.765e-23 | miss, better than the range |
