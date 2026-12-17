# Forecast: gamma at D 3.00953125, M 320, 22-node state W44 (written 2026-12-17 01:32 UTC, before any check line)

Basis. Jobs 1 to 3 on venv-1284 (W3, W13, W21), jobs 4 and 5 on venv-1294 (`d300975_m320_h22/` W37 DONE (see its README); `d3009625_m320_h22/` W41 DONE 2026-12-17 01:31 UTC, read: stored check 8.786e-25, Newton 8.786e-25 -> 1.969e-27 -> 1.032e-27, factor 40,589 s, lam 8.98036897215, gamma 0.111353999273, 3 iterations, wall 59,278 s, peak 3.31 GB, cpu 976%). W44 has the plan of W37 and W41 (2431 tilted steps in the valley), so the cost per step is the same. Its own |F| is 9.709e-27, and its own plan has 2549 tilted steps.
Start level. The stored check's |F| is the valley-match offset: it does not follow D, and the ratio to the walk's own |F| ran 3.6 (W37), 321, 133, 75, 179, 413 (W38 to W42, planchk results2.md, not monotone). W43 and W44 have no valley check; planchk's W44 `match None` own plan reads 2.588e-24. The point is 179 (the median of the six) times 9.709e-27, 1.7e-24; the range spans ratios 4 to 500.
Load. This job starts at once after job 5's DONE and runs beside the M 384 check of the walk (unit m384, 10 threads in its calls, the same two-jobs-on-20-threads load as jobs 4 and 5 had), until the m384 run ends or stops. Its first calls start about 02:00, so the first 10 to 30 minutes are lighter. The seconds below are job 5's side-by-side values.

Newton step seconds, jobs 2 to 6:

| job | state, D | kernel | step 1 s | step 2 s | beside |
|---|---|---|---|---|---|
| 2 | W13, 3.0105 | venv-1284 | 7,634 | 5,542 | job 1's factor and iterations, then job 3's Newton and the build |
| 3 | W21, 3.01025 | venv-1284 | 8,441 | 8,005 | job 2's Newton 2 and factor |
| 4 | W37, 3.00975 | venv-1294 | 7,405 | 9,449 | job 3's iterations, then job 5 |
| 5 | W41, 3.009625 | venv-1294 | 9,062 | 9,111 | job 4 |
| 6 | W44, 3.00953125 | venv-1294 | 9,100 forecast (7,500 to 11,500) | 9,100 forecast (7,000 to 11,500) | the M 384 check (B384 calls) |

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, 2549 valley steps; information), max abs F | 2e-24 | 1e-25 to 8e-24; P(at most 1e-14) 0.97 | W41 9.064e-25 against stored 8.786e-25; planchk's W44 own plan 2.588e-24 (outward) |
| `stored` check, max abs F | 1.7e-24 | 4e-26 to 5e-24; P(at most 1e-14) 0.97; P(at most 1e-26) 0.05; P(within 1.5 times of plain) 0.8 | ratio 179 to the walk's 9.709e-27; W41 8.786e-25, W37 3.264e-27 |
| `control` (`--mutate=chart --plan stored`), max abs F | 3.5e-4 | 1e-4 to 1e-3; P(above 1e-10) 0.97 | 2.34e-4 (W3, W13), 2.54e-4 (W21), 3.05e-4 (W37), 3.37e-4 (W41), rising with the point |
| check seconds, plain / stored / control | 150 / 50 / 70 | 30 to 350 / 20 to 120 / 20 to 200 | 243 / 51 / 106 (W41, beside job 4 and job 3's factor), 27 / 20 / 17 (W37) |
| stop rule | go, P 0.95 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 4e-27 | 5e-28 to 1e-25; P(cut at least 3 times, the gate) 0.93 | 1.969e-27 (W41, cut 446), 8.491e-28 (W37, no cut room), 1.554e-29 (W13) |
| Newton max abs F after step 2 | 1.5e-27 | 3e-28 to 2e-26; P(at most 1e-26, given step 1 passed) 0.9 | 1.032e-27 (W41), 1.189e-27 (W37): the step-2 floor sits at about 1e-27 |
| the gate passes both steps | P 0.85 | | |
| Newton dDelta, step 1 | magnitude 5e-29, sign open | 1e-31 to 1e-27 | +4.606e-29 (W41), -2.106e-30 (W37) |
| factor seconds | 41,000 side by side | 35,000 to 50,000 | 40,589 (W41), 41,960 (W37), 35,092 (W21); solo 23,000 to 28,000 |
| smallest / largest pivot of M(sigma) | 2.4e-5 / 4.6e3 | 5e-6 to 1e-4 / 1e3 to 3e4 | 2.43e-5 / 4.56e3 (W41), 2.50e-5 / 4.55e3 (W37) |
| lam | 8.99634 | 8.9962 to 8.9965 | t5's sigma 8.99634 (degrees 2 and 3 agree); lam - sigma was -1.03e-6 (W41), -3.3e-5 (W13), +1.22e-4 (W3) |
| gamma = 1/lam | 0.1111563 | 0.111154 to 0.111158 | |
| iterations to tol 1e-15 | 3 | 3 to 4; P(at most 16) 0.98 | 3 at W41 and W37 |
| seconds per iteration step | 100 | 60 to 600 | 191, 98, 91 (W41); 473, 484, 558 (W37, factor line late in the other job's iterations) |
| max abs M(lam)x / max abs x | 1e-28 | 1e-29 to 1e-23 | 8.117e-29 (W41), 6.649e-24 (W37) |
| lam(after) - lam(before), compare step | magnitude 1e-22 | 1e-25 to 1e-19 | +2.040e-25 (W41), +2.218e-20 (W37), -4.132e-24 (W13), +2.899e-21 (W3) |
| max resident set | 3.3 GB | 2.8 to 4.2 GB | 3.31 GB (W41) |
| end of the checks and the rule | S + 8 min | S + 3 to S + 14 min | 7 min (W41) |
| Newton line 1 prints | 04:15 UTC 17 Dec | 03:40 to 05:30 | S + 8 min + 9,100 s, with S = 01:33 UTC (units started 01:32:44, this edit before any check line) |
| Newton line 2 prints | 06:45 UTC | 05:30 to 09:00 | + 9,100 s |
| factor line prints | 18:10 UTC 17 Dec | 15:30 to 23:00 | + 41,000 s |
| end of the run | 18:20 UTC 17 Dec | 15:40 to 23:30 | factor line + 485 s (W41), 1,700 s (W37) |
| exit code | 0 | P 0.8 | the gate or the rule stops it with P 0.15 |

## Scored: the checks and the stop rule (read 01:34 UTC; checks.log, probe_stop.txt; the chain started 01:32:42, the main run 01:33:25)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| \`plain\` check, max abs F | 2e-24 (1e-25 to 8e-24) | 2.949e-24 | hit, 1.5 times the point; planchk's W44 own plan outward read 2.588e-24 |
| \`stored\` check, max abs F | 1.7e-24 (4e-26 to 5e-24) | 3.571e-24 | in range, 2.1 times the point; ratio 368 to the walk's 9.709e-27; plain / stored 0.83 (P within 1.5 times: hit) |
| \`control\`, max abs F | 3.5e-4 (1e-4 to 1e-3) | 3.293e-04 | hit; 3.366e-4 at W41, so the rise with the point did not continue |
| check seconds, plain / stored / control | 150 / 50 / 70 | 23 / 10 / 10 (run clocks) | MISSED below the ranges: the machine was idle (load 3 to 5), job 5's checks ran beside two factors |
| stop rule | go, P 0.95 | go stored 3.571e-24 control 0.0003293 plain 2.949e-24 | hit |
| end of the checks and the rule | S + 8 min (S + 3 to S + 14) | 01:33:25, S + 41 s | MISSED early, for the same reason |

The main run began 01:33:25 with the machine idle but for the M 384 check's setup, so the Newton steps may run faster than forecast until that job's calls start; the Newton rows stand until line 1 prints.

## Scored: Newton line 1 and the gate (read 2026-12-17 03:51 UTC; run.log "[ 8268 s] newton 1: |F| 3.571e-24 -> 4.847e-29, dDelta +6.416e-27 (8258 s)", gate 03:51:17 (journal, copied to gate.log))

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton 1 max abs F after | 4e-27 (5e-28 to 1e-25) | 4.847e-29 | MISSED below the range, 10 times under its low end; the step cut 73,700 times, W41's cut 446; the stored start was 3.571e-24, so the series' exact Newton step removed nearly all of it |
| the gate, cut at least 3 times | P 0.93 | passes ("gate 1: |F| 3.571e-24 -> 4.847e-29 passes") | hit |
| dDelta, step 1 | magnitude 5e-29 (1e-31 to 1e-27), sign open | +6.416e-27 | MISSED above the range, 6.4 times over its top: dDelta follows the size of the start |F| (W41 8.8e-25 gave +4.6e-29; this 3.6e-24 gave +6.4e-27) |
| Newton 1 seconds | 9,100 (7,500 to 11,500) | 8,258 | hit, 0.91 of the point |
| Newton line 1 prints | 04:15 UTC (03:40 to 05:30) | 03:51:13 by the log's clock (gate read 03:51:17) | hit, 24 min before the point |

cpu and memory at 03:51:28: this job 976% cpu (cputime over etime), rss 1.63 GB, peak 1.64 GB; the m384 job's call 1 beside it (see the m384 folder); load average 15.1 (1 min), 18.4 (5 min), 19.6 (15 min).

Revised after the line (written 03:52 UTC): step 2 limit 1e-26 against a step-1 end of 4.847e-29, so the gate fails only if step 2 raises |F| 200 times. |F| after step 2: 3e-28 (3e-29 to 1e-26); P(at most 1e-26) 0.95. Newton line 2 prints about 06:10 UTC (05:20 to 08:00, step 2 at 8,300 s, 7,000 to 11,000). dDelta step 2: magnitude 1e-29 (1e-31 to 1e-27). The factor, pivots, lam, gamma, iterations, residual, compare step, memory and exit code stand as forecast; factor line about 17:40 UTC 17 Dec (15:00 to 22:00), end of run about 17:50.

## Scored: Newton line 2 and the gate (read 2026-12-17 06:18 UTC; run.log "[ 17106 s] newton 2: |F| 4.847e-29 -> 7.992e-29, dDelta -3.064e-31 (8838 s)", gate 06:18:50, copied to gate.log)

| quantity | forecast (revised 03:52) | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | 3e-28 (3e-29 to 1e-26) | 7.992e-29 | hit; the step did not cut |F| (4.847e-29 -> 7.992e-29, 1.65 times up): the run is at its floor, as W41's step 2 was |
| the gate at step 2, |F| at most 1e-26 | passes, P 0.95 | "gate 2: |F| 4.847e-29 -> 7.992e-29 passes" | hit; the restart rule (m379, |F| above 1e-26) does not apply |
| dDelta, step 2 | magnitude 1e-29 (1e-31 to 1e-27) | -3.064e-31 | hit, low in the range |
| Newton 2 seconds | 8,300 (7,000 to 11,000) | 8,838 | hit, 1.06 of the point |
| Newton line 2 prints | 06:10 UTC (05:20 to 08:00) | 06:18:34 | hit, 9 min after the point |

Delta after the two steps: step 1 +6.416e-27 and step 2 -3.064e-31, so the second step moved Delta by 5e-5 of the first, and the factor starts from a state converged to its floor.

cpu and memory at 06:18:58: this job 975% cpu, rss 1.87 GB, peak 2.44 GB (Newton steps); the B384 pilot beside it 921% cpu, rss 0.88 GB; load average 16.8 (1 min), 18.4 (5 min), 18.7 (15 min).

Revised after the line (written 06:20 UTC): the factor starts at 06:18:50. Factor line (factor seconds 41,000, 35,000 to 50,000): 17:45 UTC 17 Dec (16:10 to 20:10). The iterations, the compare step and the end of run follow it: end of run 17:55 UTC (16:20 to 20:40; the iteration steps run 3 to 5 times faster alone, and B384 stays beside until then). The rest stands as forecast: pivots 2.4e-5 / 4.6e3, lam 8.99634 (8.9962 to 8.9965), gamma 0.1111563, iterations 3, M(lam)x residual 1e-28, compare step 1e-22, rss 3.3 GB, exit 0 P 0.8.

## Scored: the factor line (read 2026-12-17 18:50 UTC; run.log "[ 62211 s] M(sigma) at 8.99634 (block): sign +0 ln|det| nan pivots 2.38e-05..6.70e+03 (45104 s)", written 18:50:16)

| quantity | forecast (revised 06:20) | actual | verdict |
|---|---|---|---|
| factor seconds | 41,000 (35,000 to 50,000) | 45,104 | hit, 1.10 of the point; the longest of jobs 2 to 5 (44,003, 35,092, 41,960, 40,589) and 4,500 s over job 5's, with two 10-thread jobs on 20 CPUs throughout |
| factor line prints | 17:45 UTC (16:10 to 20:10) | 18:50:16 | hit, 65 min after the point |
| sigma | 8.99634 | 8.99634 | hit (the line's M(sigma)) |
| pivots, smallest | 2.4e-5 | 2.38e-5 | hit |
| pivots, largest | 4.6e3 | 6.70e3 | MISSED, 1.46 times over the point (jobs 4 and 5: 4.55e3, 4.56e3) |
| sign, ln det | sign +0, nan as in jobs 4 and 5 | sign +0, nan | hit |

cpu and memory at 18:50:36: this job 981% cpu (cputime over etime 62,230 s), rss 3.16 GB, peak 3.18 GB; the B384 pilot beside it 960% cpu, rss 2.33 GB (call 5, 2.2 h in); load average 20.5 (1 min), 21.9 (5 min), 21.3 (15 min).

Revised after the line (written 18:52 UTC): the iterations and the compare step follow, 3 steps from sigma 8.99634 (lam 8.9962 to 8.9965 stands, gamma 0.1111563, residual max|M(lam) x| / max|x| 1e-28, compare step 1e-22). My 06:20 revision assumed the steps run 3 to 5 times faster, which holds only when the job runs alone (job 5: 191, 98, 91 s and 85 s for the compare step); B384's call 5 stays beside to the end, so they run as in job 4 (473, 484, 558 s and 144 s). End of run 19:18 UTC (19:00 to 19:40): factor line 18:50:16 + 1,700 s. Peak rss 3.3 GB (3.2 to 3.5). Exit 0 P 0.8.

## Scored: DONE (read 2026-12-17 19:21 UTC; run.log, `run`, /usr/bin/time block; the chain unit ended 19:21:08 UTC)

| quantity | forecast (18:52 revision, else the table above) | actual | verdict |
|---|---|---|---|
| end of the run | 19:18 UTC (19:00 to 19:40) | 19:21:08 (run clock 64,062 s) | hit, 3 min after the point; the 06:20 forecast (17:55) was 85 min early because it took the steps as running alone |
| lam | 8.99634 (8.9962 to 8.9965) | 8.9963393473631052038 | hit, 6.5e-7 below the point; sigma was 6.5e-7 above lam |
| gamma = 1/lam | 0.1111563 | 0.11115632274288402971 | hit, 2.3e-8 above the point |
| iterations to tol 1e-15 | 3 | 3 (corrections 1.857e-07, 9.319e-16, 2.013e-22) | hit |
| seconds per iteration, compare step | job 4's 473 / 484 / 558 and 144 s (revision) | 510.2 / 438.3 / 360.5 and 454.1 s | step 1 in line; steps 2 and 3 at 0.9 and 0.65 of job 4's; the compare step 3.2 times job 4's, no explanation read |
| max abs M(lam)x / max abs x | 1e-28 (no range stated) | 2.012e-29 | below the point by 5 times |
| lam(after) - lam(before Newton), compare step | magnitude 1e-22 (no range stated) | +1.615e-26 (gamma -1.995e-28) | below the point by 6,200 times; job 4 2.2e-20, job 5 2.0e-25 |
| max resident set | 3.3 GB (3.2 to 3.5) | 3,330,056 kB (cgroup peak 3.1 G) | hit |
| exit code | 0, P 0.8 | 0 | hit |
| wall | | 17:47:42 (the chain with its checks 17:48:26), 961% cpu, user 616,087 s | |

Newton step seconds, jobs 2 to 6: step 1 7,634 (W13), 8,441 (W21), 7,405 (W37), 9,062 (W41), 8,258 (W44); step 2 5,542, 8,005, 9,449, 9,111, 8,838. Factor seconds 44,003, 35,092, 41,960, 40,589, 45,104.
gamma(D): 0.1116160959602622627765391 (D 3.00975, job 4), 0.11135399927345415615 (D 3.009625, job 5), 0.11115632274288402971 (D 3.00953125, this job).
Time note: the factor-line section above is headed "written 18:52 UTC" for its revision; the clock read 18:51:19 when it was pushed.
gate.log is the journal of the gate unit, cmp-identical to the copy made at 06:18; the unit ended with the chain.
