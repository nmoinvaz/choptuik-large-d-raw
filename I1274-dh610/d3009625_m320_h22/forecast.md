# Forecast: gamma at D 3.009625, M 320, 22-node state W41 (written 2026-12-16 08:42 UTC, before any check line)

Basis. Jobs 1 to 3 on venv-1284 (`d3108125_m320_h22/` W3, `d3105_m320_h22/` W13, `d31025_m320_h22/` W21), job 4 on venv-1294 (`d300975_m320_h22/`, W37, running since 08:36:16; its checks and sigma are read, its Newton lines are not). This is the machine's second tilted run on venv-1294 (main 55e8acb2). W41 has the plan of W37 and W21 (5691 steps, 2431 tilted in the valley), so the cost per step is the same; its own |F| is 4.908e-27 (mm5 stopped at the first chord below 1e-26, like W21 at 4.77e-27; W37 was converged further, 9.18e-28).
Start level. The stored check's |F| (the valley-match offset) read 4.451e-27 (W3), 5.222e-27 (W13), 1.578e-25 (W21), 3.0e-25 (W32, t5) and 3.264e-27 (W37) over the grid: it does not follow D, and not the state's own |F| (ratios to it: 8, 68, 33, -, 3.6). The point is the median of the five, the range spans them.
Load. This job starts when job 3 prints DONE (about 09:10 UTC) and runs beside job 4 (10 threads each, 20 logical CPUs) to the end. Side by side, the first four jobs ran at about 0.57 to 0.70 of solo speed. t5 (m400): on mm5 venv-1294 was about 19% slower than an older kernel for two 10-thread processes side by side; the step and factor seconds below are the venv-1284 side-by-side values times 1.19. S = 09:10 UTC; times move with job 3's real end.

Newton step seconds, jobs 2 to 5 (jobs 4 and 5: forecast, to be filled with the lines):

| job | state, D | kernel | step 1 s | step 2 s | beside |
|---|---|---|---|---|---|
| 2 | W13, 3.0105 | venv-1284 | 7,634 | 5,542 | job 1's factor and iterations, then job 3's Newton and the build |
| 3 | W21, 3.01025 | venv-1284 | 8,441 | 8,005 | job 2's Newton 2 and factor |
| 4 | W37, 3.00975 | venv-1294 | 9,500 forecast (7,800 to 11,500) | 8,000 forecast (5,800 to 10,000) | job 3's iterations to about 09:12, then job 5 |
| 5 | W41, 3.009625 | venv-1294 | 9,500 forecast (7,800 to 11,500) | 8,000 forecast (5,800 to 10,000) | job 4 |

The forecasts are the mean of jobs 2 and 3 (8,040 and 6,770 s) times 1.19.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, 2385 valley steps; information), max abs F | 5e-27 | 1e-27 to 5e-25; P(at most 1e-14) 0.97 | median of the five stored readings; own |F| 4.908e-27 |
| `stored` check, max abs F | 5e-27 | 1e-27 to 5e-25; P(at most 1e-14) 0.97; P(at most 3e-26) 0.6; P(within 1.5 times of plain) 0.85 | W37: 3.587e-27 plain, 3.264e-27 stored |
| `control` (`--mutate=chart --plan stored`), max abs F | 3e-4 | 1e-6 to 1e-3; P(above 1e-10) 0.97 | 2.342e-4 (W3), 2.341e-4 (W13), 2.543e-4 (W21), 3.048e-4 (W37) |
| check seconds, each | 25 | 15 to 60 | 27, 20, 17 (W37); 66 s for the three |
| stop rule | go, P 0.95 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 3e-29 | 2e-30 to 5e-28; P(cut at least 3 times, the gate) 0.9 | 1.554e-29 (W13 from 5.222e-27), 4.434e-28 (W3 from 4.451e-27), 2.565e-28 (W21 from 1.578e-25) |
| Newton max abs F after step 2 | 1e-28 | 1e-29 to 2e-27; P(at most 1e-26, given step 1 passed) 0.93 | 1.843e-29 (W21), 6.353e-28 (W13), 2.678e-28 (W3) |
| the gate passes both steps | P 0.85 | | |
| Newton dDelta, step 1 | magnitude 3e-31, sign open | 3e-32 to 1e-28 | -6.486e-31 (W13), +3.874e-31 (W3) |
| factor seconds | 47,600 side by side | 38,000 to 60,000 | 44,003 (W13, beside job 3 throughout) and 35,092 (W21, 2,646 s of it alone), times 1.19 for the kernel; solo 23,000 to 28,000 |
| smallest / largest pivot of M(sigma) | 3e-5 / 2e3 | 5e-6 to 2e-4 / 5e2 to 1e5 | 2.86e-5 / 1.37e3 (W3), 2.84e-5 / 1.44e3 (W13), 2.74e-5 / 2.15e3 (W21) |
| lam | 8.98037 | 8.9800 to 8.9808 | t5's sigma; its fit missed W13's lam by 3e-6, but this is a longer extrapolation, and sigma - lam read +1.22e-4 (W3) and -3.3e-5 (W13) |
| gamma = 1/lam | 0.111354 | 0.111349 to 0.111359 | |
| iterations to tol 1e-15 | 4 | 3 to 5; P(at most 16) 0.97 | 4 at W3 and W13 |
| seconds per iteration | 520 side by side | 400 to 700 | 476, 426, 342, 434 (W13), 470 to 652 (W3) |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-23 | 9.18e-25 (W3), 1.277e-27 (W13) |
| lam(after) - lam(before Newton), compare step | magnitude 3e-23 | 1e-25 to 1e-20 | +2.899e-21 (W3), -4.132e-24 (W13) |
| max resident set | 3.3 GB | 2.8 to 4.2 GB | 3.40 GB (W3), 3.27 GB (W13); mm5's Newton run 2.87 GB |
| end of the checks and the rule | 09:13 UTC (S + 3 min) | S + 1 to S + 5 min | |
| Newton line 1 prints | 11:50 UTC | 11:10 to 12:50 | S + 3 min + 9,500 s |
| Newton line 2 prints | 14:05 UTC | 12:50 to 15:40 | + 8,000 s |
| factor line prints | 03:15 UTC 17 Dec | 00:40 to 06:45 | + 47,600 s |
| end of the run | 04:00 UTC 17 Dec | 01:20 to 07:30 | 4 iterations and `--compare` about 2,600 s |
| exit code | 0 | P 0.8 | the gate or the rule stops it with P 0.15 |
