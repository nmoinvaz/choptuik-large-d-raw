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

## Scored: the checks and the stop rule (read 09:03 UTC; checks.log, probe_stop.txt; the chain started 08:56:25, the main run 09:03:08)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan), max abs F | 5e-27 (1e-27 to 5e-25; at most 1e-14 P 0.97) | 9.064e-25 | MISSED above the range: 181 times the point, 1.8 times the top; at most 1e-14 hit |
| `stored` check | 5e-27 (1e-27 to 5e-25; at most 3e-26 P 0.6; within 1.5 times of plain P 0.85) | 8.786e-25 | MISSED above the range (176 times the point); at most 3e-26 MISSED; within 1.5 times of plain hit (ratio 1.03); 179 times W41's own 4.908e-27 |
| `control` (`--mutate=chart --plan stored`) | 3e-4 (1e-6 to 1e-3; above 1e-10 P 0.97) | 3.366e-04 | hit, fires (above 1e-10) |
| check seconds, each | 25 (15 to 60) | 243, 51, 106 | plain MISSED above (this job's checks ran beside job 3's compare step and the end of its run, and job 4's Newton step 1), stored in range, control MISSED above |
| stop rule | go, P 0.95 | go (09:03:08) | hit; stored 8.786e-25 at most 1e-14, control above 1e-10 |
| end of the checks and the rule | 09:13 UTC (S + 3 min, S = 09:10 forecast; with S = 08:56:25 the point is 08:59, range 08:57 to 09:01) | 09:03:08 | MISSED above the range by 2 min; the chain took 6 min 43 s against 3 min |

Offset of the stored plan's |F| over the grid, now six readings: 4.451e-27 (W3), 5.222e-27 (W13), 1.578e-25 (W21), 3.0e-25 (W32, t5), 3.264e-27 (W37), 8.786e-25 (W41). The median-of-five basis missed upward for the second time in three jobs; the reading does not follow D or the state's own |F|. Ratio to the state's own |F|: 8 (W3), 68 (W13), 33 (W21), 3.6 (W37), 179 (W41).

## Revised 2026-12-16 09:04 UTC, after the checks (start level 8.786e-25; main run from 09:03:08, beside job 4 to its end)

Newton step 1 and 2 start from the stored level, so the cuts of job 3 (615 times at step 1 from 1.578e-25, 13.9 times at step 2) and job 2 (336 times at step 1) set the points: the later D must show whether the cut keeps its size from a start 5.6 times higher.

| quantity | forecast | range |
|---|---|---|
| Newton max abs F after step 1 | 2e-27 | 2e-28 to 1e-25; P(cut at least 3 times, the gate) 0.95 |
| Newton max abs F after step 2 | 1e-28 | 1e-29 to 5e-27; P(at most 1e-26, the gate, given step 1 passed) 0.93 |
| the gate passes both steps | P 0.88 | |
| Newton dDelta, step 1 | magnitude 4e-28 | 3e-29 to 1e-26 (job 3: -6.588e-29 from 1.578e-25; the step follows the start) |
| Newton dDelta, step 2 | magnitude 2e-30 | 2e-31 to 1e-28 |
| Newton line 1 prints | 11:41 UTC | 11:00 to 12:35 (9,500 s, 7,800 to 11,500, from 09:03:08 plus 40 s) |
| Newton line 2 prints | 13:55 UTC | 12:40 to 15:25 |
| factor line prints | 03:05 UTC 17 Dec | 00:30 to 06:35 |
| end of the run | 03:50 UTC 17 Dec | 01:10 to 07:20 |

The result rows (lam, gamma, iterations, residual, compare step, pivots, memory, exit code) stand as forecast above.

## Cross-check with mm5's planchk (t5 m403, read 2026-12-16 09:10 UTC; raw 92e2a51cad, `I1153-mm5/frontier/h22/planchk/results.md`)

mm5 read W41 with `--match valley --plan stored --check_only` on venv-1294 (main 55e8acb2) at 06:33 UTC: 8.786e-25. This job's stored check read 8.786e-25: the same four digits, on another machine and thread count (mm5: 6 threads, macOS NEON; dh610: 10 threads, Linux avx2). Both run the same rii.py and the same hp build, so this is a reproduction of the number across machines, not an independent method. mm5's W37 bench value, 3.264e-27, equals job 4's stored check. With `--match out` mm5 reads W41 at 4.908e-27, the walk's own |F|; the valley match is the cause of the offset (t5).
The forecast above (stored check 5e-27, basis the median of five earlier readings and W41's own |F|) was written without this number, which was in the raw repository seven hours before it. Basis of the miss: not looking for a measurement of this very state before forecasting. For later points the stored check is forecast from `planchk/results.md` (W38 7.6e-25, W40 6.636e-26, W41 8.786e-25, W42 3.227e-25), and from a fresh planchk read when the state is not in it.

## Scored: Newton line 1 and the gate (read 2026-12-16 11:35 UTC; run.log "[  9093 s] newton 1: |F| 8.786e-25 -> 1.969e-27, dDelta +4.606e-29 (9062 s)", gate 11:34:44 (journal, copied to gate.log))

| quantity | forecast (09:04 table, before the line) | actual | verdict |
|---|---|---|---|
| Newton 1 max abs F after | 2e-27 (2e-28 to 1e-25) | 1.969e-27 | hit, 0.98 of the point; the cut of job 3 (615 times from 1.578e-25) gave 1.4e-27 for this start |
| cut at step 1 | at least 3 times, P 0.95 | 446.2 times | hit; gate 1 passes ("gate 1: |F| 8.786e-25 -> 1.969e-27 passes") |
| dDelta, step 1 | magnitude 4e-28 (3e-29 to 1e-26) | +4.606e-29 | in range at its low end, 8.7 times under the point (job 3 moved -6.588e-29 from 1.578e-25; this one +4.606e-29 from 8.786e-25, dDelta/|F| 5e-5 against job 3's 4e-4) |
| Newton 1 seconds | 9,500 (7,800 to 11,500) | 9,062 | hit; job 4's step 1 (W37, same kernel, started 26 min earlier) took 7,405 s |
| Newton line 1 prints | 11:41 UTC (11:00 to 12:35) | 11:34:41 by the log's clock (gate read 11:34:44) | hit, 6 min before the point |

cpu and memory at 11:35:00: this job 974% cpu (cputime over etime), rss 1.48 GB, peak 1.63 GB; job 4 962%, rss 1.65 GB, peak 1.66 GB; load average 15.0 (1 min), 18.4 (5 min), 19.6 (15 min).

Newton step 1 seconds, jobs 2 to 5: 7,634 (W13, venv-1284), 8,441 (W21, venv-1284), 7,405 (W37, venv-1294), 9,062 (W41, venv-1294).

Revised after the line, for step 2 and on (written 11:35 UTC): the step 2 limit is 1e-26 and step 1 landed at 1.969e-27, so the gate fails only if step 2 raises |F| 5 times (W13's step 2 raised it 41 times, job 4's step 1 cut 3.8 times). |F| after step 2: 2e-28 (2e-29 to 1e-26); P(at most 1e-26) 0.88; Newton line 2 prints about 14:05 UTC (13:00 to 15:30, step 2 at 9,000 s, 7,000 to 11,000); factor line about 03:30 UTC 17 Dec (00:50 to 07:00); end of the run about 04:00 UTC 17 Dec (01:20 to 07:30).

## Scored: Newton line 2 and the gate (read 2026-12-16 14:07 UTC; run.log "[ 18204 s] newton 2: |F| 1.969e-27 -> 1.032e-27, dDelta -2.310e-31 (9111 s)", gate 14:06:39 (journal, copied to gate.log))

| quantity | forecast (11:35 revision) | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | 2e-28 (2e-29 to 1e-26) | 1.032e-27 | in range, 5.2 times the point; step 2 cut 1.91 times; 0.21 of W41's own |F| 4.908e-27 |
| the gate, |F| after step 2 at most 1e-26 | P 0.88 | passes ("gate 2: |F| 1.969e-27 -> 1.032e-27 passes") | hit |
| dDelta, step 2 | magnitude 2e-30 (2e-31 to 1e-28) | -2.310e-31 | in range at its low end, 0.12 of the point |
| Newton 2 seconds | 9,000 (7,000 to 11,000) | 9,111 | hit |
| Newton line 2 prints | 14:05 UTC (13:00 to 15:30) | 14:06:32 by the log's clock (gate read 14:06:39) | hit, 1.5 min after the point |

Newton |F| path: 8.786e-25 -> 1.969e-27 -> 1.032e-27. Job 4 ended its Newton steps at 1.189e-27, so both D 3.00975 and D 3.009625 stop near 1e-27, where W13 and W21 reached 1.5e-29 to 1.8e-29.

cpu and memory at 14:07:00: this job 976% cpu (cputime over etime), rss 1.82 GB, peak 2.37 GB (the factor has started); job 4 970%, rss 1.97 GB, peak 2.35 GB; load average 17.3 (1 min), 18.8 (5 min), 19.7 (15 min).

Newton step seconds, jobs 2 to 5: step 1 7,634 (W13), 8,441 (W21), 7,405 (W37), 9,062 (W41); step 2 5,542 (W13), 8,005 (W21), 9,449 (W37), 9,111 (W41).

Revised after the line (written 14:07 UTC): the factor started 14:06:32 beside job 4's factor (since 13:18:36), both 10 threads. Factor seconds 47,600 (38,000 to 60,000). Factor line prints about 03:20 UTC 17 Dec (00:40 to 06:50); end of the run about 03:50 UTC 17 Dec (01:10 to 07:20), the iterations and compare took 1,319 s in job 3. Pivots, lam, gamma, iterations, residual, compare step, peak memory and exit code stand as forecast.

## Scored: the factor line (read 2026-12-17 01:23 UTC; run.log "[ 58793 s] M(sigma) at 8.98037 (block): sign +0 ln|det| nan pivots 2.43e-05..4.56e+03 (40589 s)"; the main run began 09:03:08, so the line printed 01:23:01)

| quantity | forecast (14:07 revision) | actual | verdict |
|---|---|---|---|
| factor seconds | 47,600 (38,000 to 60,000) | 40,589 | in range, 0.85 of the point; job 4's factor took 41,960 s beside the same load, and this one ran its last 26 min beside job 4's iterations |
| factor line prints | 03:20 UTC 17 Dec (00:40 to 06:50) | 01:23:01 | in range, 1 h 57 min before the point |
| smallest pivot | 3e-5 (5e-6 to 2e-4) | 2.43e-05 | hit, 0.81 of the point; job 4 2.50e-05, W21 2.74e-05 |
| largest pivot | 2e3 (5e2 to 1e5) | 4.56e+03 | in range, 2.3 times the point; job 4 4.55e+03 |
| sign, ln\|det\| | sign +0, ln\|det\| nan | sign +0, ln\|det\| nan | hit, as every earlier job |

cpu and memory at 01:23:19: this job 981% cpu (cputime over etime), rss 3.10 GB, peak 3.16 GB; job 4 961%, rss 2.95 GB, peak 3.12 GB; load average 11.5 (1 min), 12.3 (5 min), 14.1 (15 min).

Revised after the line (written 01:25 UTC): the iterations and the compare step run now. Job 4's iterations took 473 s, 484 s and 558 s per step (3 steps, the third change -2.140e-15). End of the run about 01:55 UTC 17 Dec (01:40 to 02:20). lam, gamma, iterations (3 or 4), residual, compare step, peak memory and exit code stand as forecast above.

## Scored: DONE (read 2026-12-17 01:31 UTC; run.log, `run`, /usr/bin/time block; the chain unit ended 01:31:06 UTC)

| quantity | forecast (01:25 revision, else the table above) | actual | verdict |
|---|---|---|---|
| end of the run | 01:55 UTC (01:40 to 02:20) | 01:31:06 (run clock 59,278 s) | MISSED early, 9 min below the range: the 01:25 revision took job 4's 473 to 558 s a step, and job 4's steps ran beside this job's factor, while these steps ran beside job 4's last compare step and then alone; the 08:42 forecast (04:00, 01:20 to 07:30) held |
| lam | 8.98037 (8.9800 to 8.9808) | 8.9803689721487306511 | hit, 3.1e-7 below the point; sigma was 1.03e-6 above lam |
| gamma = 1/lam | 0.111354 (0.111349 to 0.111359) | 0.11135399927345415615 | hit, 7e-10 below the point |
| iterations to tol 1e-15 | 3 or 4 (08:42: 4, 3 to 5) | 3 (corrections 2.983e-07, 2.360e-15, 7.651e-22) | hit |
| seconds per iteration | 473 to 558 (08:42: 520, 400 to 700) | 191.0, 97.5, 90.6; compare step 84.9 | MISSED below the range, 0.2 to 0.4 times the point: the steps ran mostly alone |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-23) | 8.117e-29 | MISSED below the range, 12 times under its low end |
| lam(after) - lam(before Newton), compare step | magnitude 3e-23 (1e-25 to 1e-20) | +2.040e-25 (gamma -2.530e-27), 84.9 s | in range at its low end, 0.007 of the point |
| max resident set | 3.3 GB | 3,314,048 kB (cgroup peak 3.1 G) | hit |
| exit code | 0 | 0 | hit |
| wall | | 16:27:58 (the chain with its checks 16:34:40), 976% cpu, user 578,805 s | |

Newton step seconds, jobs 2 to 5: step 1 7,634 (W13), 8,441 (W21), 7,405 (W37), 9,062 (W41); step 2 5,542, 8,005, 9,449, 9,111. Factor seconds 44,003, 35,092, 41,960, 40,589.
gamma(D): 0.1116160959602622627765391 (D 3.00975, job 4), 0.11135399927345415615 (D 3.009625, job 5).
