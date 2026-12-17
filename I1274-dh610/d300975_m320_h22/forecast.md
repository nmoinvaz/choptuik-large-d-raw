# Forecast: gamma at D 3.00975, M 320, 22-node state W37 (written 2026-12-15 23:51 UTC, before any check line)

Basis. `d3108125_m320_h22/` (W3, D 3.0108125, done), `d3105_m320_h22/` (W13, D 3.0105, in its factor), `d31025_m320_h22/` (W21, D 3.01025, in its factor). W37 has the same plan sizes as W21 (5691 steps, 2431 tilted in the valley), so the cost per step is the same. mm5 stopped W37 at the first chord below 1e-26 (its own |F| 9.18e-28, all 22 nodes' match at the outer end); rii matches at the valley node, so the start |F| is the valley-match offset of the discretization, not a floor: 1.578e-25 at W21 (own and stored plans agree to 4 digits), 3.0e-25 at W32 (t5). The offset grows as D falls; an exponential through those two points gives 4.0e-25 at 3.00975 (t5: about 4e-25). Newton step 1 at W21 cut 1.578e-25 to 2.565e-28 (615 times; dDelta -6.588e-29, 8,441 s), step 2 to 1.843e-29 (14 times; 8,005 s); W13 went 5.222e-27 to 1.554e-29 and then up to 6.353e-28 (step 2 stopped at the chord noise of the stored plan's residual, dDelta +3.8e-31). The step-1 level scales between linear (6.5e-28) and quadratic (1.6e-27) in the start |F|; step 2 sits at 1e-29 to 1e-27.
Load. This job starts when the second job has ended (its end forecast 04:50 UTC 16 Dec, range 03:30 to 07:45) and runs beside the third (factor line forecast 08:55, run end 09:35), each 10 threads on 20 logical CPUs: about 0.57 to 0.70 of solo speed. Times below are for a start S = 04:55 UTC; they move with the second job's real end. The build (venv-1294, main 55e8acb2) is untried in a job; hp_bits passed all 14 jobs (t5).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, 2289 valley steps; information), max abs F | 4e-25 | 2e-25 to 8e-25; P(at most 1e-14) 0.97 | exponential in D through W21 1.578e-25 and W32 3.0e-25 |
| `stored` check, max abs F | 4e-25 | 2e-25 to 8e-25; P(at most 1e-14) 0.97; P(within 1.5 times of plain) 0.9 | W21: 1.578e-25 both; W13 0.2% apart |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.5e-4 | 1e-6 to 1e-3; P(above 1e-10) 0.97 | 2.342e-4 (W3), 2.341e-4 (W13) |
| check seconds, each | 60 | 35 to 110 | 39 to 74 s; beside two jobs |
| stop rule | go, P 0.95 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 5e-27; P(cut at least 3 times, the gate) 0.95 | W21 2.565e-28 from 1.578e-25; t5 5e-28 (1e-28 to 5e-27) |
| Newton max abs F after step 2 | 6e-29 | 5e-30 to 3e-27; P(at most 1e-26, the gate, given step 1 passed) 0.93 | 1.843e-29 (W21), 6.353e-28 (W13); t5 P 0.9 |
| the gate passes both steps | P 0.88 | | |
| Newton dDelta per step | step 1 about -2e-28 (3e-29 to 1e-27), step 2 about 1e-30 in magnitude, sign open | 1e-33 to 1e-28 for step 2 | -6.588e-29 and -1.324e-30 (W21): dDelta/|F| about 4e-4 at step 1 |
| Newton seconds per step | 8,400 (step 1), 7,500 (step 2) | 7,000 to 10,000 | 8,441 and 8,005 s (W21 beside the second job); the third job's factor ends about 09:35, inside step 2 |
| factor seconds | 23,000 solo | 20,000 to 30,000 | 20,700 to 25,000 s solo-equivalent (the first job); the second and third jobs' factors are not yet read |
| smallest / largest pivot of M(sigma) | 3e-5 / 1.4e3 | 5e-6 to 2e-4 / 5e2 to 1e5 | 2.86e-5 / 1.37e3 at W3 (sigma 1.22e-4 from lam) |
| lam | 8.9592 | 8.9582 to 8.9604 | sigma 8.9593 (t5's fit; its 5-to-10-reading fits give 8.9590 to 8.9603); the first job's sigma was 1.22e-4 above its lam; the second and third jobs will show whether the fits run high |
| gamma = 1/lam | 0.111617 | 0.111602 to 0.111632 | |
| iterations to tol 1e-15 | 4 | 3 to 5; P(at most 16) 0.97 | 4 at W3 (corrections 4.5e-5, 4.1e-11, 1.2e-15, 9.5e-20) |
| seconds per iteration | 330 solo, 500 to 650 shared | 250 to 450 solo | 470 to 652 s beside the second job at W3 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-25 to 1e-23 | 9.18e-25 (W3) |
| lam(after) - lam(before Newton), compare step | magnitude 3e-21 | 1e-23 to 1e-18 | +2.899e-21 (W3) |
| max resident set | 3.4 GB | 2.8 to 4.2 GB | 3.40 GB (W3); mm5's own Newton run 2.82 GB |
| end of the checks and the rule | 04:58 UTC (S + 3 min) | S + 2 to S + 7 min | 3 checks of about 1 min |
| Newton line 1 prints | 07:20 UTC (S + 2 h 25 min) | 06:50 to 08:15 | S + 8,400 s |
| Newton line 2 prints | 09:25 UTC (S + 4 h 30 min) | 08:45 to 11:30 | S + 8,400 + 7,500 s |
| factor line prints | 15:45 UTC | 12:30 to 21:30 | runs alone from about 09:35 (the third job ends): about 23,000 s solo after step 2 |
| end of the run | 16:15 UTC | 13:00 to 22:00 | 4 iterations and `--compare` about 27 min solo |
| exit code | 0 | P 0.85 | the gate or the rule stops it with P 0.12 |

## Revised at the start (chain unit started 2026-12-16 08:36:16 UTC, written 2026-12-16 08:36:44 UTC, before any check line)

The second job ended 07:50:14 (DONE reported 08:36). The chain, gate and stamps units started 08:36:16, S = 08:36. The third job's factor line printed 08:34:20 (35,092 s, the last 2,646 s alone); its four iterations and compare step run beside this job's checks and Newton step 1 until about 09:10 to 09:15 (the second job's took 2,169 s beside the third), so this job shares the machine for about 2,000 s only and then runs alone. A solo Newton step is not measured: 3,500 to 5,300 s solo-equivalent (7,634 to 8,441 s shared at 0.57 to 0.70; the second job's 5,542 s mostly beside the third job); the factor 23,000 s solo (20,000 to 30,000; the second job's 44,003 s and the third job's 35,092 s were shared).
The table's time rows move to these, the others are unchanged except the compare step, whose range follows the second job's -4.1e-24 and the first job's +2.9e-21:

| quantity | forecast | range | basis |
|---|---|---|---|
| end of the checks and the rule | 08:39:30 UTC | 08:38:30 to 08:43 | three checks of about 60 s beside the third job |
| Newton line 1 prints | 10:05 UTC | 09:35 to 10:50 | 2,000 s shared at 0.63 (1,260 s of progress), then 3,240 s of a 4,500 s solo step |
| Newton line 2 prints | 11:20 UTC | 10:35 to 12:15 | alone, 4,500 s |
| factor line prints | 17:45 UTC | 16:15 to 19:45 | 23,000 s solo after step 2 |
| end of the run | 18:15 UTC | 16:45 to 20:30 | 4 iterations (about 330 s solo each) and `--compare` about 30 min |
| Newton seconds per step | 7,500 (step 1, beside the third job to 09:12), 4,500 (step 2, alone) | step 1: 5,500 to 9,000; step 2: 3,500 to 5,500 | as above |
| lam(after) - lam(before Newton), compare step | magnitude 3e-23 | 1e-25 to 1e-20 | +2.899e-21 (W3), -4.132e-24 (W13) |
| max resident set | 3.3 GB | 2.8 to 4.2 GB | 3.40 GB (W3), 3.27 GB (W13) |

## Scored: the checks and the stop rule (read 2026-12-16 08:38 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan, 2289 valley steps), max abs F | 4e-25 (2e-25 to 8e-25; at most 1e-14 P 0.97) | 3.587e-27 | MISSED below the range: 112 times under the point, 56 times under its low end; at most 1e-14 hit. t5's 4e-25 missed the same way |
| `stored` check, max abs F | 4e-25 (same range; within 1.5 times of plain P 0.9) | 3.264e-27 | MISSED below the range, 123 times under the point; within 1.5 times of plain hit (0.91); 3.6 times W37's own 9.18e-28 (W21: 33 times, W13: 67.6 times) |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.5e-4 (1e-6 to 1e-3; above 1e-10 P 0.97) | 3.048e-04 | hit, 1.2 times the point; fires (above 1e-10) |
| check seconds, each | 60 (35 to 110) | 27, 20, 17 (logged run seconds; 66 s for the three, 08:36:16 to 08:37:22) | MISSED below the range |
| stop rule | go, P 0.95 | go (08:37:22) | hit |
| end of the checks and the rule | 08:39:30 (08:38:30 to 08:43) | 08:37:22 | MISSED early by 2 min 8 s, 1 min under the range |

The valley-match offset did not keep growing as D falls: 1.578e-25 at W21, 3.0e-25 at W32 (t5), 3.3e-27 at W37. The ratio of the offset to the state's own |F| is 3.6 here and was 33 to 68 at W21 and W13, so the offset is not set by D alone.

Revised after the checks (08:38 UTC), from the start level 3.264e-27 (W13 started at 5.222e-27, W21 at 1.578e-25, W3 at 4.451e-27); the main run started 08:37:22, 2 min before the time rows above, which move 2 min earlier and are otherwise unchanged:

| quantity | forecast | range | basis |
|---|---|---|---|
| Newton max abs F after step 1 | 2e-29 | 2e-30 to 5e-28; P(cut at least 3 times, the gate) 0.9 | W13: 5.222e-27 to 1.554e-29 (cut 336); W3: 4.451e-27 to 4.434e-28 (cut 10); W21: 1.578e-25 to 2.565e-28 |
| Newton max abs F after step 2 | 1e-28 | 1e-29 to 2e-27; P(at most 1e-26, given step 1 passed) 0.95 | 1.843e-29 (W21), 6.353e-28 (W13), 2.678e-28 (W3) |
| the gate passes both steps | P 0.88 | | |
| Newton dDelta, step 1 | magnitude 3e-31 | 3e-32 to 1e-29 | -6.486e-31 (W13), dDelta/|F| about 4e-4 at W21 |
| Newton line 1 prints | 10:03 UTC | 09:33 to 10:48 | |
| Newton line 2 prints | 11:18 UTC | 10:33 to 12:13 | |
| factor line prints | 17:43 UTC | 16:13 to 19:43 | |
| end of the run | 18:13 UTC | 16:43 to 20:28 | |

## Revised 2026-12-16 2026-12-16 08:42 UTC, before the Newton lines (t5's m400: job 5 starts when job 3 prints DONE, about 09:10)

This job now runs beside job 3 to about 09:10 and then beside job 5 to its end, so the 08:38 table's alone-after-09:12 times (Newton line 1 10:03, factor line 17:43) no longer hold. Side by side at the venv-1284 speeds (0.57 to 0.70 of solo) and t5's 19% for venv-1294 on two 10-thread processes: Newton step 1 9,500 s (7,800 to 11,500), step 2 8,000 s (5,800 to 10,000), factor 47,600 s (38,000 to 60,000); the other rows as forecast. The Newton step seconds of jobs 2 to 5 are in `../d3009625_m320_h22/forecast.md`.

| quantity | forecast | range |
|---|---|---|
| Newton line 1 prints | 11:15 UTC | 10:30 to 12:15 |
| Newton line 2 prints | 13:30 UTC | 12:20 to 15:00 |
| factor line prints | 02:40 UTC 17 Dec | 00:00 to 06:30 |
| end of the run | 03:25 UTC 17 Dec | 00:45 to 07:15 |

## Scored: Newton line 1 and the gate (read 2026-12-16 10:41 UTC; run.log "[  7420 s] newton 1: |F| 3.264e-27 -> 8.491e-28, dDelta -2.106e-30 (7405 s)", gate 10:41:09 (journal, copied to gate.log), stamps.log 10:41:18)

| quantity | forecast (08:42 table, before the line) | actual | verdict |
|---|---|---|---|
| Newton 1 max abs F after | 2e-29 (2e-30 to 5e-28) | 8.491e-28 | MISSED above the range: 42 times the point, 1.7 times the top. The start was 3.264e-27 (the stored check), the walk's own |F| 9.18e-28: step 1 landed at 0.93 of the own |F| |
| cut at step 1 | at least 3 times, P 0.9 | 3.844 times | hit by a margin of 1.28 times; gate 1 passes ("gate 1: |F| 3.264e-27 -> 8.491e-28 passes"). The earlier jobs cut 10 (W3), 336 (W13), 615 (W21) from starts 3 to 5 orders above their own level; this one starts 3.6 times above its own |F| (mm5's planchk, t5 m403), so the cut is small |
| dDelta, step 1 | magnitude 3e-31 (3e-32 to 1e-29) | -2.106e-30 | in range, 7 times the point |
| Newton 1 seconds | 9,500 (7,800 to 11,500; the 08:38 table 7,500, 5,500 to 9,000) | 7,405 | MISSED below the 08:42 range by 395 s (5%); in the 08:38 range. Beside job 3's iterations and compare to 08:56 and job 5 from 09:03 |
| Newton line 1 prints | 11:15 UTC (10:30 to 12:15); 08:38 table 10:05 (09:35 to 10:50) | 10:41:02 by the log's clock (gate read 10:41:09) | in both ranges, 34 min before the 08:42 point and 36 min after the 08:38 point |

cpu and memory at 10:41:38: this job 960% cpu (cputime over etime), rss 1.64 GB, peak 1.66 GB; job 5 979%, rss 0.91 GB; load average 12.8 (1 min), 16.0 (5 min), 18.5 (15 min).

The Newton step seconds of jobs 2 to 4 (venv-1284 for 2 and 3, venv-1294 for 4): step 1 7,634 (W13), 8,441 (W21), 7,405 (W37); step 2 5,542, 8,005, not yet. The venv-1294 step 1 is the shortest of the three, not 19% longer.

Revised after the line, for step 2 and on (written 10:42 UTC): the step 2 limit is 1e-26 and step 1 landed at 8.491e-28, so the gate fails only if step 2 raises |F| by 12 times (W13 step 2 raised it 41 times from 1.554e-29). |F| after step 2: 5e-28 (5e-29 to 8e-27); P(at most 1e-26) 0.93; P(step 2 cuts at least 3 times) 0.5. Newton line 2 prints about 12:40 UTC (11:55 to 13:45); factor line about 01:55 UTC 17 Dec (23:30 to 04:45); end of the run about 02:25 UTC 17 Dec (00:10 to 05:15), the iterations and compare took 1,319 s in job 3.

## Scored: Newton line 2 and the gate (read 2026-12-16 13:19 UTC; run.log "[ 16869 s] newton 2: |F| 8.491e-28 -> 1.189e-27, dDelta +2.781e-31 (9449 s)", gate 13:18:45 (journal, copied to gate.log))

| quantity | forecast (10:42 revision) | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | 5e-28 (5e-29 to 8e-27) | 1.189e-27 | in range, 2.4 times the point; step 2 raised |F| by 1.40 times (cut 0.71), no cut |
| the gate, |F| after step 2 at most 1e-26 | P 0.93 | passes ("gate 2: |F| 8.491e-28 -> 1.189e-27 passes") | hit |
| step 2 cuts at least 3 times (the restart rule's second condition) | P 0.5 | no, 0.71 times | MISSED; the restart rule does not apply (|F| is under 1e-26) |
| dDelta, step 2 | magnitude 1e-30 (08:38 table; range 1e-33 to 1e-28) | +2.781e-31 | in range, 0.28 of the point |
| Newton 2 seconds | 8,000 (5,800 to 10,000) | 9,449 | in range at its upper side; step 2 took 1.28 times step 1's 7,405 s |
| Newton line 2 prints | 12:40 UTC (11:55 to 13:45) | 13:18:36 by the log's clock (gate read 13:18:45) | in range, 39 min after the point |

Newton |F| path: 3.264e-27 -> 8.491e-28 -> 1.189e-27. It does not go below the walk's own |F| of 9.18e-28 by more than 10% (step 1) and step 2 rises above it: the iteration is at its floor at the 1e-27 level here, unlike W13 (1.554e-29) and W21 (1.843e-29).

cpu and memory at 13:19:07: this job 967% cpu (cputime over etime), rss 1.83 GB, peak 2.35 GB (the factor has started); job 5 978%, rss 1.69 GB, peak 1.69 GB; load average 17.4 (1 min), 18.9 (5 min), 19.8 (15 min).

Newton step seconds, jobs 2 to 4: step 1 7,634 (W13), 8,441 (W21), 7,405 (W37); step 2 5,542 (W13), 8,005 (W21), 9,449 (W37).

Revised after the line (written 13:19 UTC): the factor started at 13:18:36 and runs beside job 5, in its Newton step 2 until about 14:05 and then in its own factor. Factor seconds 47,600 (38,000 to 60,000). Factor line prints about 02:30 UTC 17 Dec (23:55 to 06:00); end of the run about 03:00 UTC 17 Dec (00:30 to 06:30), the iterations and compare took 1,319 s in job 3 beside one other job. Pivots, lam, gamma, iterations, residual, compare step, peak memory and exit code stand as forecast.

## Scored: the factor line (read 2026-12-17 00:58 UTC; run.log "[ 58829 s] M(sigma) at 8.9593 (block): sign +0 ln|det| nan pivots 2.50e-05..4.55e+03 (41960 s)", stamps.log 00:57:55)

| quantity | forecast (13:19 revision) | actual | verdict |
|---|---|---|---|
| factor line prints | 02:30 UTC 17 Dec (23:55 to 06:00); 10:42 table 01:55 (23:30 to 04:45); 08:42 table 02:40 (00:00 to 06:30) | 00:57:36 by the log's clock (stamps read 00:57:55) | in the 13:19 range, 1 h 33 min before its point; the 10:42 table's 01:55 and the 08:42 table's 02:40 also held |
| factor seconds | 47,600 (38,000 to 60,000), side by side | 41,960 s of run time, 13:18:36 to 00:57:36, beside job 5 in its Newton step 2 until 14:06 and in its own factor after | hit, 12% under the point. Job 2's 44,003 s (venv-1284, beside job 3 throughout) and job 3's 35,092 s (2,646 s of it alone) |
| smallest / largest pivot of M(sigma) | 3e-5 / 2e3 (5e-6 to 2e-4 / 5e2 to 1e5) | 2.50e-05 / 4.55e+03 | both in range; the largest 2.3 times the point (W3 1.37e3, W13 1.44e3, W21 2.15e3) |

cpu and memory at 00:57:56: this job 979% cpu (cputime over etime), rss 3.11 GB, peak 3.12 GB; job 5 981%, rss 2.45 GB, peak 2.45 GB (its factor); load average 16.6 (1 min), 19.2 (5 min), 19.9 (15 min).

Factor seconds, jobs 2 to 4: 44,003 (W13), 35,092 (W21), 41,960 (W37); job 4's was the whole way beside another job's step or factor.

Revised after the line (written 00:58 UTC): the iterations (3 to 4 steps, then the compare step) run beside job 5's factor; job 3's took 903 s for 3 steps (129 s each) and 416 s for the compare. The run ends about 01:20 UTC (01:10 to 02:00). lam about 8.9592 (8.9582 to 8.9604) and gamma 0.111617 as forecast; iterations 3 or 4 (P 3: 0.5); peak RSS 3.3 GB (3.12 GB so far, the iterations add the solves); exit 0.

## Scored: DONE (read 2026-12-17 01:26 UTC; run.log, `run`, /usr/bin/time block; the chain unit ended 01:26:06 UTC)

| quantity | forecast (00:58 revision) | actual | verdict |
|---|---|---|---|
| end of the run | 01:20 UTC (01:10 to 02:00) | 01:26:06 (run clock 60,524 s) | in range, 6 min after the point |
| lam | 8.9592 (8.9582 to 8.9604) | 8.959281288211527892375129 | hit, 8e-5 above the point; sigma 8.9593 was 7.1e-6 above lam |
| gamma = 1/lam | 0.111617 (0.111602 to 0.111632) | 0.1116160959602622627765391 | hit, 1e-6 below the point |
| iterations to tol 1e-15 | 3 or 4 (P 3: 0.5) | 3 (corrections 5.568e-06, 7.982e-13, 4.398e-18) | hit |
| seconds per iteration | 500 to 650 shared | 473.0, 484.1, 557.8 | the first two 5% and 3% under the range, the third in it |
| max abs M(lam)x / max abs x | 1e-24 (1e-25 to 1e-23) | 6.649e-24 | in range, 6.6 times the point |
| lam(after) - lam(before Newton), compare step | magnitude 3e-23 (1e-25 to 1e-20) | +2.218e-20 (gamma -2.763e-22), 143.7 s | MISSED above the range by 2.2 times, 740 times the point; the Newton steps at 1.189e-27 left lam(before) 2.2e-20 from the series' fixed point |
| max resident set | 3.3 GB | 3,271,984 kB (cgroup peak 3.1 G) | hit |
| exit code | 0 | 0 | hit |
| wall | | 16:48:44 (the chain with its checks 16:49:50), 959% cpu, user 580,556 s | |
