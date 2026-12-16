# Forecast: gamma at D 3.0105, M 320, 22-node state W13 (written 2026-12-15 15:17 UTC, before any check line)

Basis. `d3108125_m320_h22/` (W3, D 3.0108125, the same 5691 plan steps and 2431 tilted valley steps): checks 65, 74 and 58 s with the 3.0145f pilot's 10 threads running; stored |F| 4.451e-27 against W3's own 5.54e-28 (8.0 times); control 2.342e-4; Newton steps 8,559 s and 9,651 s beside that pilot (cuts 10.0 and 1.66 times, |F| 4.434e-28 and 2.678e-28); factor still running (forecast 25,000 s solo, 20,000 to 45,000). `d3108750_m320_h22` (dh370): Newton 1 raised |F| 23 times.
This job runs beside the first gamma job (10 threads each, 20 logical CPUs): each job runs at about 0.57 of its solo speed, as beside the pilot (the pilot's call 3: 7,209 s against 4,121 s alone). The first job's factor has run about 16,250 s of solo-equivalent time by 15:11 (1,630 s solo from 07:40:45, 25,400 s shared from 08:08 at 0.57, 115 s before its pause), so about 8,750 s are left; beside this job it ends about 19:20 UTC (17:30 to 03:00 on 16 Dec; 17:35 if this job did not run), its iterations and `--compare` about 20:00.
W13 and W3 have the same plan, so the cost per step is the first job's. lambda at 3.0105: t5's fit 8.83743, fits 8.8373 to 8.8375; sigma 8.8374 sits about 1e-4 from it (W3's sigma was 5e-5 above its forecast lambda), so the pivot is smaller than in the first job and the iteration about as long.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 6e-28 | 1e-28 to 1e-26; P(at most 1e-14) 0.97 | W13's own 7.73e-29 times the 8.0 of W3 |
| `stored` check, max abs F | 6e-28 | 1e-28 to 1e-26; P(at most 1e-14) 0.97 | the same; P(within 2 times of 7.73e-29) 0.3 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-6 to 1e-3; P(above 1e-10) 0.97 | 2.342e-4 at W3, 2.327e-4 at dh370's D |
| check seconds, each | 70 | 40 to 120 | 58 to 74 s beside the pilot |
| stop rule | go, P 0.9 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 3e-28 | 3e-29 to 3e-26; P(at most 1e-26) 0.85 | the first job's cut of 10; dh370's rise of 23 times from 6e-28 would be 1.4e-26, over the gate |
| Newton max abs F after step 2 | 2e-28 | 3e-29 to 3e-26; P(each at most 1e-26) 0.8 | 2.678e-28 in the first job |
| Newton dDelta per step | magnitude 1e-31, sign open | 1e-33 to 1e-28 | +3.874e-31 and -2.202e-31 |
| Newton seconds per step | 8,500 | 6,500 to 11,500 | 8,559 and 9,651 s beside the pilot; this job has the first job's factor beside it |
| factor seconds | 25,000 solo | 20,000 to 45,000 | the first job's forecast; about 44,000 s shared |
| smallest / largest pivot of M(sigma) | 5e-6 / 1.2e3 | 5e-7 to 5e-4 / 5e2 to 1e8 | 2.9e-5 at sigma 5.9e-4 (mm5), pivot scales with the distance of sigma from lambda |
| lam | 8.8374 | 8.8365 to 8.8385 | t5's fits; the sign of lam - sigma is open |
| gamma = 1/lam | 0.113156 | 0.113141 to 0.113167 | |
| iterations to tol 1e-15 | 3 | 2 to 5; P(at most 16) 0.97 | sigma 1e-4 from lam; 5 at 5.9e-4 (mm5) |
| seconds per iteration | 230 solo | 150 to 420 | |
| max abs M(lam)x / max abs x | 1e-24 | 1e-26 to 1e-15 | 9.1e-25 at mm5's D 3.01090625 |
| max resident set | 2.8 GB | 2.2 to 4 GB | 1.8 GB for mm5's own Newton run; 2.98 GB at 6344 steps |
| end of the checks and the rule | 15:23 UTC | 15:21 to 15:27 | started about 15:19 |
| Newton line 1 prints | 17:45 | 17:15 to 18:40 | |
| Newton line 2 prints | 20:00 | 19:15 to 21:00 | the first job's iterations end about 20:00 |
| end of the run | about 03:15 UTC 16 Dec | 01:45 to 09:30 | factor from 20:00 for 25,000 s solo, 3 iterations, `--compare` |
| exit code | 0 | P 0.9 | |
| first job (pid 2755000), the re-forecast | factor ends 19:20 UTC | 17:30 to 03:00 on 16 Dec | as in the basis; run ends about 20:00 (18:15 to 03:30) |

## Scored: the checks and the stop rule (read 15:20 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan), max abs F | 6e-28 (1e-28 to 1e-26; at most 1e-14 P 0.97) | 5.211e-27 | in range, 8.7 times the point; at most 1e-14 hit |
| `stored` check | 6e-28 (within 2 times of 7.73e-29 P 0.3) | 5.222e-27 | in range, 8.7 times the point; 67.6 times W13's own 7.73e-29 (W3: 8.0 times), so the "within 2 times" MISSED; own and stored plans agree to 0.2% |
| `control` | 2.3e-4 (1e-6 to 1e-3) | 2.341e-04 | hit, fires (above 1e-10) |
| check seconds | 70 (40 to 120) | 55, 39, 56 | in range, the second at the low edge |
| stop rule | go, P 0.9 | go (15:20:15) | hit; the main run started 15:20:15 |
| end of the checks | 15:23 (15:21 to 15:27) | 15:20:15 | MISSED early by 45 s: the chain started 15:17:43, not about 15:19 |

The checks' |F| sits at 5.2e-27 (W3: 4.45e-27 from the same kernel), a floor of this kernel's evaluation of the stored chart rather than of W13's own 7.73e-29. The gate (1e-26) is 1.9 times above the start, so a Newton step that raises |F| 2 times trips it; the first job's step 1 cut it 10 times. P(Newton 1 passes the gate) revised from 0.85 to 0.75. Newton line 1 forecast 17:42 (the main run's start plus 8,500 s), the rest as above.

## Re-forecast (2026-12-15 17:18 UTC), after the first job's factor line

The first job's factor printed at 17:17:27, 2 h before its re-forecast (see its forecast.md): its work was 20,700 s solo-equivalent if the shared speed is 0.57, or 25,000 s if 0.70. This job's Newton line 1 is on track (the main run's start 15:20:15 plus 8,500 s at 0.57 shared is 17:42; the first job's factor no longer shares from 17:17, its iterations until about 17:50).

| quantity | forecast (15:17) | now | range |
|---|---|---|---|
| Newton line 1 prints | 17:42 | 17:41 | 17:20 to 18:30 |
| Newton line 2 prints | 20:00 | 19:10 | 18:30 to 20:00; the first job ends about 17:50, so step 2 runs mostly alone (4,900 s at 0.57, 6,000 s at 0.70) |
| factor seconds | 25,000 solo (20,000 to 45,000) | 23,000 solo | 20,000 to 30,000 |
| factor ends | | 01:35 UTC 16 Dec | 00:30 to 04:00 |
| end of the run | 03:15 UTC 16 Dec (01:45 to 09:30) | 01:50 UTC 16 Dec | 00:45 to 04:30 |

## Scored: Newton line 1 and the gate (read 2026-12-15 17:29 UTC; run.log "[  7674 s] newton 1: |F| 5.222e-27 -> 1.554e-29, dDelta -6.486e-31 (7634 s)", gate.log 17:28:23)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton 1 max abs F after | 3e-28 (3e-29 to 3e-26) | 1.554e-29 | MISSED below the range (2 times under its low end); the step cut |F| 336 times (the first job's cut 10.0) |
| gate 1 (above 1e-26 stops the run) | P 0.75 passes | passes ("gate 1: |F| 1.554e-29 passes") | hit |
| dDelta | magnitude 1e-31, sign open | -6.486e-31 | in range |
| Newton 1 seconds | 8,500 (6,500 to 11,500) | 7,634 (beside the first job's factor to 17:17:27, then its iterations) | in range |
| Newton line 1 prints | 17:41 (17:20 to 18:30) | 17:28:23 | in range, 13 min early |

Revised after the line: Newton step 2 runs beside the first job's iterations until about 17:50, then alone: 4,350 s solo at 0.57 shared speed, 5,340 s at 0.70 (7,634 / 0.57 or 0.70). Newton line 2 prints about 18:58 (18:40 to 19:30); the factor from then, 23,000 s solo (20,000 to 30,000), ends about 01:25 UTC 16 Dec (00:20 to 03:45); the run about 01:40 (00:35 to 04:15). Gate 2: P(|F| at most 1e-26 after step 2) 0.95.

## Revised after the first job's end (2026-12-15 18:08 UTC)

The first job's iterations took 470 to 652 s beside this job (forecast 230 s solo): solo-equivalent about 320 s at 0.57, 390 s at 0.70; its sigma was 1.22e-4 above its lam and it needed 4 iterations. This job ran alone from 18:05:50. Newton line 2 about 19:05 (18:40 to 19:35); iterations 4 (3 to 5) at 330 s solo (250 to 450), then `--compare` 330 s; the run ends about 01:55 UTC 16 Dec (00:50 to 04:30).

## Scored: Newton line 2 and the gate (read 2026-12-15 19:01 UTC; run.log "[ 13216 s] newton 2: |F| 1.554e-29 -> 6.353e-28, dDelta +3.826e-31 (5542 s)", gate.log 19:00:33)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | 2e-28 (3e-29 to 3e-26), revised 17:29 as the same | 6.353e-28 | in range, 3.2 times the point; step 2 RAISED |F| 41 times from 1.554e-29 (the first job's step 2 cut it 1.66 times) |
| gate 2 (above 1e-26 stops) | P 0.95 passes (17:29) | passes ("gate 2: |F| 6.353e-28 passes") | hit |
| dDelta | magnitude 1e-31, sign open | +3.826e-31 | in range |
| Newton 2 seconds | 8,500 (6,500 to 11,500) first; 4,350 to 5,340 alone, at 17:29 | 5,542 | the first range MISSED below (5,542 under 6,500); the alone range MISSED by 4% above: the job ran beside the first job's iterations to 18:06, alone to 18:10, then beside the third gamma job (D 3.01025, 10 threads) |
| Newton line 2 prints | 19:05 (18:40 to 19:35), 18:58 at 17:29 | 19:00:33 | hit, 4 min before the point |

Revised after the line: the factor starts 19:00:33 and runs beside the third job (10 threads, from 18:10 to its end, about 07:55 UTC 16 Dec) the whole time, so the shared speed 0.57 to 0.70 applies to all of it, not the solo speed of the 18:08 revision. Factor 33,000 s (28,000 to 43,000; the first job's factor took 34,807 s of run time beside other jobs, 20,700 to 25,000 s solo), so the factor line prints about 04:10 UTC 16 Dec (02:50 to 07:00); the iterations (4, 330 s solo each, about 500 s shared) and `--compare` about 40 min, the run ends about 04:50 (03:30 to 07:45). Peak RSS 2.8 GB (2.2 to 4) as before; lam, gamma, iterations as in the table above.

## Scored: the factor line, the iterations and the end of the run (read 2026-12-16 08:35 UTC; run.log, stamps.log, run, /usr/bin/time -v)

The factor line printed at 07:14:11 UTC ("[ 57219 s] M(sigma) at 8.8374 (block): sign +0 ln|det| nan pivots 2.84e-05..1.44e+03 (44003 s)"), the run ended 07:50:14 with exit 0.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor line prints | 04:10 UTC 16 Dec (02:50 to 07:00), revised 19:01 | 07:14:11 | MISSED late: 14 min above the range, 3 h 04 min after the point; the 18:08 revision (01:35, 00:30 to 04:00) and the first table's 25,000 s solo were also under |
| factor seconds | 33,000 shared (28,000 to 43,000); 25,000 solo in the table | 44,003 shared | MISSED above the range by 2.3%, 1.33 times the point; beside the third job from start to end; the first job's factor took 34,807 s beside other jobs |
| smallest / largest pivot of M(sigma) | 5e-6 / 1.2e3 (5e-7 to 5e-4 / 5e2 to 1e8) | 2.839e-05 / 1.443e+03 | both in range; the smallest 5.7 times the point |
| lam | 8.8374 (8.8365 to 8.8385) | 8.837432812940322514550514 | in range, +3.3e-5 from the point; sigma was 3.28e-5 below lam (the first job's sigma was 1.22e-4 above) |
| gamma = 1/lam | 0.113156 (0.113141 to 0.113167) | 0.1131550328208139 | in range, -9.7e-7 from the point |
| iterations to tol 1e-15 | 3 (2 to 5) | 4 (corrections 1.1e-5, 2.7e-12, 2.4e-17, 5.1e-22) | in range, one above the point |
| seconds per iteration | 230 solo (150 to 420); about 500 shared (19:01) | 476.1, 425.9, 342.4, 433.9 (compare step 406.5) | the shared 500 hit; the solo range does not apply (beside the third job) |
| max abs M(lam) x / max abs x | 1e-24 (1e-26 to 1e-15) | 1.277e-27 | in range, 780 times under the point |
| lam(after) - lam(before Newton), compare step | no row in this table; the third job's row, 3e-21 (1e-23 to 1e-18), is the nearest | -4.132e-24 (dgamma +5.290e-26) | for the third job's row: MISSED below the range (low end 1e-23); the first job's +2.899e-21 is 700 times larger |
| max resident set | 2.8 GB (2.2 to 4) | 3.27 GB | in range |
| after the factor line: iterations and compare | about 40 min (19:01) | 2,169 s = 36 min | hit |
| end of the run | 04:50 UTC 16 Dec (03:30 to 07:45), revised 19:01 | 07:50:14 | MISSED late: 5 min above the range; the first table's 03:15 (01:45 to 09:30) held |
| exit code | 0 (P 0.9) | 0 | hit |

Reading: the factor (44,003 s, 74% of the 16:30 wall) ran 27% longer than the first job's 34,807 s; this job and the third job shared the machine for all of it (both 10 threads, each at 97% CPU per thread, 20 logical CPUs). Run seconds by phase: Newton 1 7,634, Newton 2 5,542, factor 44,003, iterations and compare 2,169, checks 3 min. The sigma offset (lam - sigma) was +3.28e-5 here and -1.22e-4 at 3.0108125: t5's fit sigmas do not run high or low systematically.
