# Forecast: gamma at D 3.01025, M 320, 22-node state W21 (written 2026-12-15 18:09 UTC, before any check line)

Basis. `d3108125_m320_h22/` (W3, D 3.0108125; done 18:05:50 UTC): checks 65, 74 and 58 s; stored |F| 4.451e-27; Newton steps 8,559 s and 9,651 s beside a pilot (cuts 10.0 and 1.66 times); factor 34,807 s of run time beside other jobs (20,700 to 25,000 s solo, by a shared speed of 0.57 to 0.70); 4 iterations from a sigma 1.22e-4 above lam, 470 to 652 s each beside the second job; lam 8.788877581779, peak 3.40 GB. `d3105_m320_h22/` (W13, D 3.0105; running): checks 55, 39 and 56 s; stored |F| 5.222e-27 (own 7.73e-29); Newton step 1 7,634 s, |F| 5.222e-27 -> 1.554e-29 (cut 336 times); step 2 running alone since 18:06.
W21 has the first job's plan (5691 steps, 2431 tilted in the valley), so the cost per step is the same. Its own |F| is 4.77e-27: mm5 stopped at the first chord below 1e-26, where W3 and W13 were converged further (5.5e-28 and 7.7e-29). This kernel read 4.45e-27 and 5.22e-27 on those, so its floor at the stored chart is about 5e-27 and the check should read near W21's own value.
The machine runs this job and the second beside each other (10 threads each, 20 logical CPUs): about 0.57 to 0.70 of solo speed for each. The second job's factor starts about 19:05 and ends about 01:28 UTC 16 Dec (its run about 01:55); this job's Newton steps run beside it, its factor starts beside it and runs alone after 01:55.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, 1976 valley steps; information), max abs F | 5e-27 | 2e-27 to 2e-26; P(at most 1e-14) 0.97 | 5.211e-27 at W13, whose own plan differs the same way |
| `stored` check, max abs F | 5e-27 | 2e-27 to 2e-26; P(at most 1e-14) 0.97 | 4.45e-27 (W3) and 5.22e-27 (W13); W21's own 4.77e-27; P(within 2 times of the own 4.77e-27) 0.7 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-6 to 1e-3; P(above 1e-10) 0.97 | 2.342e-4 (W3), 2.341e-4 (W13) |
| check seconds, each | 55 | 35 to 100 | 39 to 74 s |
| stop rule | go, P 0.93 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 2e-28 | 1e-29 to 3e-27; P(cut at least 3 times, the gate) 0.85 | cuts of 10 (W3) and 336 (W13) from the same start level |
| Newton max abs F after step 2 | 1e-28 | 1e-29 to 3e-27; P(at most 1e-26, the gate, given step 1 passed) 0.95 | 2.678e-28 (W3 step 2) |
| the gate passes both steps | P 0.8 | | |
| Newton dDelta per step | magnitude 1e-31, sign open | 1e-33 to 1e-28 | +3.9e-31, -2.2e-31 (W3); -6.5e-31 (W13) |
| Newton seconds per step | 7,600 | 6,500 to 10,000 | 7,634 s (W13 step 1 beside the first job's factor); this job runs beside the second job |
| factor seconds | 23,000 solo | 20,000 to 30,000 | the first job's 20,700 to 25,000 s solo-equivalent |
| smallest / largest pivot of M(sigma) | 3e-5 / 1.4e3 | 5e-6 to 2e-4 / 5e2 to 1e5 | 2.86e-5 / 1.37e3 at W3 (sigma 1.22e-4 from lam); 2.9e-5 at mm5's sigma 5.9e-4 |
| lam | 8.8771 | 8.8762 to 8.8780 | sigma 8.8772 (t5's fits 8.8770 to 8.8773); the first job's sigma was 1.22e-4 above its lam, so the point is 1e-4 under sigma; the second job will show whether the fits run high |
| gamma = 1/lam | 0.112649 | 0.112638 to 0.112661 | |
| iterations to tol 1e-15 | 4 | 3 to 5; P(at most 16) 0.97 | 4 at W3 (corrections 4.5e-5, 4.1e-11, 1.2e-15, 9.5e-20) |
| seconds per iteration | 330 solo, 500 to 650 shared | 250 to 450 solo | 470 to 652 s beside the second job at W3 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-25 to 1e-23 | 9.18e-25 (W3) |
| lam(after) - lam(before Newton), compare step | magnitude 3e-21 | 1e-23 to 1e-18 | +2.899e-21 (W3) |
| max resident set | 3.4 GB | 2.8 to 4.2 GB | 3.40 GB (W3); mm5's own Newton run 1.85 GB |
| end of the checks and the rule | about 18:14 UTC | 18:12 to 18:18 | started about 18:11 |
| Newton line 1 prints | 20:20 UTC | 19:55 to 21:15 | from the main run's start at about 18:14 plus 7,600 s |
| Newton line 2 prints | 22:30 UTC | 21:50 to 23:50 | |
| factor line prints | 06:10 UTC 16 Dec | 04:15 to 10:00 | starts 22:30 beside the second job to 01:55 (about 7,750 s solo-equivalent at 0.63), then alone for the rest of 23,000 s |
| end of the run | 06:40 UTC 16 Dec | 04:45 to 10:30 | 4 iterations and `--compare` about 27 min solo |
| exit code | 0 | P 0.78 | the gate or the rule stops it with P 0.2 |

## Scored: the checks and the stop rule (read 18:14 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan), max abs F | 5e-27 (2e-27 to 2e-26; at most 1e-14 P 0.97) | 1.578e-25 | MISSED above the range: 32 times the point, 7.9 times the top; at most 1e-14 hit |
| `stored` check | 5e-27 (2e-27 to 2e-26; within 2 times of the own 4.77e-27 P 0.7) | 1.578e-25 | MISSED above the range, and 33 times W21's own 4.77e-27, so "within 2 times" MISSED; own and stored plans agree to 4 digits (W13: 0.2%) |
| `control` | 2.3e-4 (1e-6 to 1e-3) | 2.543e-04 | hit, fires (above 1e-10) |
| check seconds, each | 55 (35 to 100) | 128, 54, 74 | the first MISSED above the range (the second job's Newton step 2 and this job's first start at once), the other two in range |
| stop rule | go, P 0.93 | go (18:14:27) | hit; the main run started 18:14:27 |
| end of the checks | 18:14 (18:12 to 18:18) | 18:14:27 | hit |

The "floor of about 5e-27 at the stored chart" of the basis is wrong: W3 and W13 read 4.45e-27 and 5.22e-27, W21 reads 1.578e-25. The cause is not found; the control fires and the stored plan matches the own plan, so the chart is read right. The start is 15.8 times the gate's 1e-26 for after step 2.

Revised after the checks (the other rows stand):

| quantity | forecast | range | basis |
|---|---|---|---|
| Newton max abs F after step 1 | 2e-26 | 1e-27 to 4e-25; P(cut at least 3 times, the gate) 0.8 | cuts of 10 (W3) and 336 (W13), a rise of 23 times at dh370's D, from a start of 1.578e-25 |
| Newton max abs F after step 2 | 1e-26 | 1e-27 to 2e-25; P(at most 1e-26, the gate, given step 1 passed) 0.5 | step 2 cut 1.66 times at W3 |
| the gate passes both steps | P 0.4 | | |
| exit code | 0 | P 0.4 | the gate stops it with P 0.55 |

## t5's forecast (hc m379, 18:15 UTC) and the restart rule, to score at the lines

| quantity | t5 | mine (revised 18:14) |
|---|---|---|
| Newton max abs F after step 1 | about 2e-27 (3e-28 to 2e-26) | 2e-26 (1e-27 to 4e-25) |
| P(after step 2 at most 1e-26) | about 0.85 | 0.5 |

t5's reason: rii matches at the valley node, the walk at the outer end, so the start is that discretization's offset, larger at lower D (1.6e-25 here, 3.0e-25 at dh370's W32); the Newton step should take it to a level near the walk's own. The gate stays as written; a stop after step 2 with a cut of at least 3 times is restarted from the saved state (one Newton step, the 1e-26 gate), a cut below 3 times is reported. The restart path was read before it is needed (`restart_test/`: the first job's saved state reads at its saved |F| 2.678e-28, control 2.342e-4).

## Revised 2026-12-15 19:02 UTC, after the second job's Newton line 2

The second job's factor started 19:00:33 and runs beside this job until its end, about 04:50 UTC 16 Dec (03:30 to 07:45); this job runs beside it to then. Newton line 1 about 20:20 and line 2 about 22:30 stand (the second job's step 1 took 7,634 s beside another job, its step 2 5,542 s). This job's factor from 22:30: shared to 04:50 (6.3 h at 0.63 is about 14,300 s solo-equivalent of the 23,000), the rest alone: the factor line about 07:10 UTC 16 Dec (05:15 to 10:30), the run end about 07:40 (05:45 to 11:00). The row of 18:09 (06:10 and 06:40) is replaced.

## Scored: Newton line 1 and the gate (read 2026-12-15 20:36 UTC; run.log "[  8483 s] newton 1: |F| 1.578e-25 -> 2.565e-28, dDelta -6.588e-29 (8441 s)", gate.log 20:36:03)

| quantity | t5 (m379) | mine (18:14) | actual | verdict |
|---|---|---|---|---|
| Newton 1 max abs F after | about 2e-27 (3e-28 to 2e-26) | 2e-26 (1e-27 to 4e-25) | 2.565e-28 | t5: MISSED below the range, by 15% under its low end and 7.8 times under its point; mine: MISSED below the range, 3.9 times under its low end and 78 times under the point |
| cut at step 1 | | at least 3 times, P 0.8 | 615 times | hit; gate 1 passes ("gate 1: |F| 1.578e-25 -> 2.565e-28 passes") |
| dDelta | | magnitude 1e-31 (1e-33 to 1e-28) | -6.588e-29 | in range at its upper edge, 650 times the point; the first two jobs moved 6.5e-31 at most from a start of 5e-27, so the step's size follows the start |
| Newton 1 seconds | | 7,600 (6,500 to 10,000) | 8,441 | in range |
| Newton line 1 prints | | 20:20 (19:55 to 21:15) | 20:35:50 by the log's clock (gate read 20:36:03) | in range, 16 min after the point |

Revised after the line: |F| is 2.565e-28, 39 times under the gate's 1e-26, so step 2 fails the gate only if it raises |F| 39 times (the second job's step 2 raised it 41 times, from 1.554e-29; the first job's cut it 1.66 times). P(after step 2 at most 1e-26) 0.9; the gate passes both steps with P 0.9, the exit code 0 with P 0.85; a step 2 stop by the gate with a cut of at least 3 times would be restarted (m379). Newton line 2 about 22:55 (22:15 to 23:50), 8,000 s beside the second job's factor; the factor line about 07:25 UTC 16 Dec (05:30 to 10:45), the run end about 07:55 (06:00 to 11:15).

## Scored: Newton line 2 and the gate (read 2026-12-15 22:49 UTC; run.log "[ 16488 s] newton 2: |F| 2.565e-28 -> 1.843e-29, dDelta -1.324e-30 (8005 s)", gate.log 22:49:15)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | row 1e-26 (18:09); P(at most 1e-26) 0.9 (20:36), t5 0.85 | 1.843e-29 | gate 2 passes ("gate 2: |F| 2.565e-28 -> 1.843e-29 passes"): P hit for both; the point 1e-26 MISSED high by 540 times (step 2 cut |F| 13.9 times; the second job's raised it 41 times, the first job's cut it 1.66 times); no restart (m379) needed |
| dDelta | magnitude 1e-31 (1e-33 to 1e-28), sign open | -1.324e-30 | in range, 13 times the point, in the first two jobs' size range (to 6.5e-31) and 50 times under step 1's -6.588e-29 |
| Newton 2 seconds | 8,000 (20:36) | 8,005 | hit |
| Newton line 2 prints | 22:55 (22:15 to 23:50) | 22:49:15 | hit, 6 min before the point |

Revised after the line: the factor starts 22:49:15 beside the second job's factor (runs to about 04:50 UTC 16 Dec) and, until about 23:35, the hp build of #1294 (4 jobs, nice 10, unit i1294build). Shared speed 0.57 to 0.70 to 04:50 (about 13,000 to 15,000 s solo-equivalent of the 20,700 to 25,000), the rest alone: the factor line about 07:20 UTC 16 Dec (05:30 to 10:45), the run end about 07:50 (06:00 to 11:15). Gate and iterations as forecast: 4 iterations after the factor; lam 8.8771 (8.8762 to 8.8780), gamma 0.112649, peak RSS 3.4 GB.

Note on the point scored above: the table's first row for step 2 (18:09, before the checks) was 1e-28 (1e-29 to 3e-27); 1.843e-29 is inside that range, 5.4 times under its point. The 1e-26 point is the revision made after the checks read 1.578e-25.

## Scored: the factor line (read 2026-12-16 08:35 UTC; run.log "[ 51580 s] M(sigma) at 8.8772 (block): sign +0 ln|det| nan pivots 2.74e-05..2.15e+03 (35092 s)", stamps.log 08:34:20)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor line prints | 07:20 UTC 16 Dec (05:30 to 10:45), revised 22:49 | 08:34:20 | in range, 1 h 14 min after the point; the 18:09 table's 06:10 (04:15 to 10:00) also held |
| factor seconds | 23,000 solo (20,000 to 30,000) | 35,092 s of run time: 32,460 s beside the second job (to its end 07:50:14), the last 2,646 s alone | not comparable (shared); the second job's 44,003 s, beside this job all the way, was 1.25 times this one |
| smallest / largest pivot of M(sigma) | 3e-5 / 1.4e3 (5e-6 to 2e-4 / 5e2 to 1e5) | 2.74e-05 / 2.15e+03 | both in range; the largest 1.5 times the point |

Revised after the line: the iterations (4, then the compare step) run beside the D 3.00975 job's checks and Newton step 1 (chain started 08:36:16); the second job's took 2,169 s beside this job. The run ends about 09:10 UTC (08:55 to 09:45). lam 8.8771 (8.8762 to 8.8780), gamma 0.112649, 4 iterations, peak RSS 3.4 GB, exit 0 as before; the compare step: the second job's -4.1e-24 is under this table's range (1e-23 to 1e-18), so its point stays 3e-21 and the range is open below.

## Scored: the iterations, the compare step and the end of the run (read 2026-12-16 08:56 UTC; run.log, run, /usr/bin/time -v; unit ended 08:56:15)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| end of the run | 09:10 UTC (08:55 to 09:45), revised 08:35; the 18:09 table's 06:40 UTC 16 Dec (04:45 to 10:30) | 08:56:15 (unit end) | in range, 14 min before the revised point and 2 h 16 min after the 18:09 point |
| lam | 8.8771 (8.8762 to 8.8780) | 8.877189085632558088329657 | in range; the point 8.9e-5 under, sigma 8.8772 was 1.091e-5 above lam (the first job's sigma was 1.22e-4 above, the second's 3.28e-5 below) |
| gamma = 1/lam | 0.112649 (0.112638 to 0.112661) | 0.1126482707931125954126804 | in range; the point 7.3e-7 above |
| iterations to tol 1e-15 | 4 (3 to 5; at most 16 P 0.97) | 3 (corrections 3.611e-06, 2.884e-13, 9.085e-19) | point MISSED by one, range and P hit; the first two jobs took 4 |
| seconds per iteration | 330 solo, 500 to 650 shared (250 to 450 solo) | 128.7, 125.8, 130.9 (cumulative 128.7, 254.5, 385.4 s; 6, 5, 4 evaluations) | MISSED low, 2.6 times under the solo low end and about 4 times under the shared range; the first two jobs' iterations took 470 to 652 s each beside another job's step. Cause not known. This job's iterations ran beside the D 3.00975 job's checks and Newton step 1 (cpu 913% and 965% at 08:42) |
| max abs M(lam)x / max abs x | 1e-24 (1e-25 to 1e-23) | 7.157e-25 | hit |
| lam(after) - lam(before Newton), compare step | magnitude 3e-21 (1e-23 to 1e-18) | +2.460e-21 (gamma -3.122e-23); 416.1 s, 4 evaluations | hit, same sign as the first job's +2.899e-21 and 1.2 times under the point |
| max resident set | 3.4 GB (2.8 to 4.2) | 3.33 GB (3,327,120 kB) | hit |
| wall | not forecast | 14:41:39 | run clock 52,899 s: Newton 16,488 s, factor 35,092 s, iterations and compare 1,319 s |
| exit code | 0, P 0.78 | 0 | hit |
