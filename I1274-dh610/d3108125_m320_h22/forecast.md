# Forecast: gamma at D 3.0108125, M 320, 22-node state W3 (written 2026-12-15 01:27 UTC 2026-12-15, before any check line)

Basis. The dh370 recipe at D 3.010875 (I1274-dh370/d3108750_m320_h22): checks 35/27/27 s, stored |F| equal to the pilot's, control 2.327e-4, Newton steps 7869 and 7863 s (1.383 s per plan step, 5691 steps, 10 threads on 6 cores), factor forecast 35,800 s; mm5's run at D 3.01090625 (I1274-mm5/d31090625_m320_h22): factor 15,685 s, 5 iterations of 170-256 s, pivots 2.89e-5 to 1.19e3, residual 9.1e-25, sigma 5.9e-4 from lambda.
This machine: i7-12700 (8 P + 4 E cores, AVX2), faster per core than the i7-8700 by a guessed 1.4 (1.0 to 1.9), shared with the pilot's 10 threads: all 20 hardware threads busy, so memory bandwidth and the SMT siblings are shared. The factor 1.4 is a guess; the first check's seconds and the first Newton line decide it.
Plan steps: W3 stores the walk's plan, 2431 in the valley as W1 (5691 steps in all); taken as 5700 (5500 to 5900).
lambda: 8.77455 + 3 x 4.8e-3 = 8.78895 (t5's rate); sigma 8.7890 is 5e-5 above, 12 times closer than mm5's 5.9e-4 and 7 times closer than dh370's 3.5e-4, so the pivot is smaller and the iteration shorter.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 5.5e-28 | 2e-28 to 1e-26; P(at most 1e-14) 0.95 | W3's own |F| 5.54e-28; dh370 and mm5 found the own-plan check equal to the stored one |
| `stored` check, max abs F | 5.5e-28 | 2e-28 to 1e-26 | the same; P(equal to W3's 5.54e-28 within a factor 2) 0.8 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.4e-4 | 1e-6 to 1e-3 | 2.327e-4 at D 3.010875, 2.289e-4 at 3.01090625 |
| check seconds, each | 25 | 10 to 90 | 27-35 s on dh370 at 10 threads, this machine faster but shared |
| stop rule | go, P 0.9 | | stored at most 1e-14, control above 1e-10; the kernel is the venv-1284 build, not the walk's |
| Newton max abs F after step 1 | 1.5e-27 | 2e-28 to 5e-27 | dh370: 6.98e-29 -> 1.63e-27 |
| Newton max abs F after step 2 | 5e-28 | 1e-28 to 5e-27; P(each at most 1e-26) 0.9 | gate 1e-26; dh370: 6.65e-29 |
| Newton dDelta per step | magnitude 1e-31, sign open | 1e-33 to 1e-28 | 4.7e-32 and 4.6e-31 at D 3.010875 |
| Newton seconds per step | 5,600 | 4,000 to 8,000 | 1.383 s per plan step on dh370 x 5700 / 1.4 |
| factor seconds | 25,000 | 17,000 to 38,000 | 6.2 to 7.0 s per step on dh370 x 5700 / 1.4 |
| smallest / largest pivot of M(sigma) | 3e-6 / 1.2e3 | 3e-7 to 3e-5 / 5e2 to 1e8 | pivot scales with the distance of sigma from lambda: 2.9e-5 at 5.9e-4, so 2.5e-6 at 5e-5 |
| lam | 8.78895 | 8.7885 to 8.7895 | t5's rate; the rate is a guess, so lambda may sit on either side of sigma |
| gamma = 1/lam | 0.113779 | 0.113771 to 0.113785 | |
| iterations to tol 1e-15 | 3 | 2 to 5 | sigma 5e-5 from lam; 5 at 5.9e-4 (mm5) |
| seconds per iteration | 230 | 150 to 420 | 345 s at D 3.03 (6344 steps) x 5700/6344 / 1.4 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-26 to 1e-15 | 9.1e-25 at D 3.01090625 |
| lam(after) - lam(before Newton), magnitude | 1e-21 | 1e-23 to 1e-18 | 2.9e-21 at D 3.01090625 |
| max resident set | 2.8 GB | 2.2 to 4 GB | 2.98 GB at 6344 steps |
| whole run (checks + Newton x 2 + factor + iterations + compare) | 10.5 h = 38,000 s | 7.5 to 15 h | 80 + 11,200 + 25,000 + 700 + 300 s |
| end of the run | about 12:10 UTC 2026-12-15 | 09:00 to 17:00 UTC | start about 01:30 UTC |
| exit code | 0 | P 0.9 | |
| the pilot of 3.0145f (call 3, started 00:54:27, forecast end 01:56 when alone) | ends about 02:00 | 01:56 to 02:10 | it shares the 20 threads with this job from about 01:30 on; later calls take 5 to 25% longer while both run (call 1 was 3629 s alone) |

## Scored: the checks and the stop rule (read 01:31 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan), max abs F | 5.5e-28 (2e-28 to 1e-26) | 4.443e-27 | in range, 8 times the point; at most 1e-14 hit |
| `stored` check | 5.5e-28 (equal to W3's 5.54e-28 within 2x at P 0.8) | 4.451e-27 | in range; the "equal within 2x" MISSED: 8.0 times W3's own |F| (dh370's W1 check equalled the pilot's to 4 digits with the same 937cee01c build) |
| `control` | 2.4e-4 (1e-6 to 1e-3) | 2.342e-04 | hit, fires |
| check seconds | 25 each (10 to 90) | 65, 74, 58 | in range, 2.6 to 3.0 times the point (dh370 35, 27, 27 s): the pilot's 10 threads are running; the main run's own check line says 42 s |
| stop rule | go, P 0.9 | go (01:31:20) | hit; the main run started 01:31:20 |

The 1.4 speed factor over dh370 is out: the checks ran 2 to 3 times slower than there, not faster. Revised forecast after the first Newton line (all of the cost scales with it).
Gate risk: Newton 1 raised W1's |F| 23 times (6.98e-29 -> 1.63e-27); this state starts at 4.451e-27, so a step to above 1e-26 would stop the run at the first Newton line, hours in (P 0.2). Reported to t5; the gate is as ordered.

## Interim re-forecast (2026-12-15 03:29 UTC; Newton line 1 not printed at 7,070 s since the main run's start 01:31:20)

The sharing with the pilot of D 3.0145f (10 threads on the SMT siblings of the same cores) makes each job run at about 0.57 of its solo speed (the pilot's call 3 took 7,209 s against 4,121 s alone; renice to 15 changed nothing, all 20 logical CPUs are busy; t5 chose to leave both running, 02:59). The checks (58, 74, 58 s) against dh370's (35, 27, 27 s) give the same order of ratio, so this machine alone is about as fast as dh370's, not 1.4 times faster. The forecast's 1.4 is dropped: solo 1.0 (0.8 to 1.4) of dh370.

| quantity | first forecast | now |
|---|---|---|
| Newton step 1 seconds (7,870 s on dh370 solo, x 5700/5691, / 0.57 shared) | 5,600 | 13,800 (9,000 to 16,000) while the pilot runs; 7,900 solo |
| Newton line 1 prints | about 03:10 | about 05:20 (04:00 to 06:30) |
| factor seconds (35,800 s solo on dh370) | 25,000 | 36,000 solo (25,000 to 50,000); 63,000 shared |
| whole run | 10.5 h | 20 h (14 to 30 h) with the pilot running for the first 3 to 4 h more, then alone; ends about 21:30 UTC 15 Dec (16:00 to 07:00 the next day) |
| the 1e-26 gate at Newton 1 | P 0.2 trips | unchanged |
| 48 h timeout | | the run ends well inside it |

## Scored: Newton line 1 (read 2026-12-15 03:55 UTC; run.log "[  8601 s] newton 1: |F| 4.451e-27 -> 4.434e-28, dDelta +3.874e-31 (8559 s)")

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton 1 max abs F after | 1.5e-27 (2e-28 to 5e-27) | 4.434e-28 | in range at the low end; the step cut |F| by 10.0 times (dh370's step raised it 23 times), below W3's own 5.54e-28 |
| gate (above 1e-26 stops the run) | P 0.9 passes | passes by 23 times; chain and gate units active | hit |
| dDelta | magnitude 1e-31, sign open | +3.874e-31 | in range |
| Newton 1 seconds | 5,600 (4,000 to 8,000); interim 13,800 (9,000 to 16,000) | 8,559 (shared with the pilot of 3.0145f, 01:31 to 03:54) | first forecast MISSED above; the interim re-forecast of 03:29 MISSED above by 1.6 times: it read the checks' 2 times slower than dh370's as the machine's speed, but those are mostly start-up and the plan check |
| Newton line 1 prints | first forecast about 03:10; interim 05:20 | 03:54:48 | both missed |

Speed: step 1 took 8,559 s shared, against dh370's 7,869 s solo. Solo here it is about 8,559 x 0.57 = 4,900 s if the shared factor 0.57 (the pilot's call 3) holds for this job, so the first forecast's 1.4 times dh370 holds up (7,869 / 4,900 = 1.6).

Revised forecast (Newton step 2 started 03:54:48):
| quantity | forecast | range |
|---|---|---|
| Newton line 2 prints | 06:15 (8,500 s while the pilot runs) | 05:30 to 06:30 |
| Newton 2 max abs F after | 4e-28 | 1e-28 to 3e-27; P(at most 1e-26) 0.97 |
| factor seconds | 39,000 shared (22,000 solo) | 20,000 to 45,000 |
| the pilot's calls end | call 4 about 04:59, call 5 about 07:00, call 6 about 09:00 (at most); it may stop earlier | |
| iterations | 3 (2 to 5), about 230 s each solo | |
| whole run ends | 14:00 UTC 15 Dec | 11:00 to 19:00 |

## Scored: Newton line 2 and the gate (read 2026-12-15 06:36 UTC; run.log "[ 18252 s] newton 2: |F| 4.434e-28 -> 2.678e-28, dDelta -2.202e-31 (9651 s)", printed 06:35:32)

| quantity | forecast (03:55) | actual | verdict |
|---|---|---|---|
| Newton 2 max abs F after | 4e-28 (1e-28 to 3e-27; P(at most 1e-26) 0.97) | 2.678e-28 | in range; the step cut |F| by 1.66 times, below W3's own 5.54e-28 |
| gate 2 | passes | "gate 2: |F| 2.678e-28 passes" (gate unit ended itself at 06:35:36 after both lines) | hit |
| dDelta | magnitude 1e-31 to 1e-33.. open sign | -2.202e-31 (line 1 was +3.874e-31) | in the range; the two steps cancel in Delta to 1.7e-31 |
| Newton 2 seconds | 8,500 (line at 06:15, 05:30 to 06:30) | 9,651 (line 06:35:32) | MISSED the top of the range by 5 min; 13% longer than step 1 (8,559 s), both beside the pilot's call 3 and 4 |

The factor of M(sigma = 8.7890) started at 06:35:36, beside call 5 of the pilot (started 06:35:47). Forecast for the factor, from step 2's 9,651 s against dh370's solo 7,869 s: 35,800 x 9,651 / 7,869 = 43,900 s while the pilot runs (range 30,000 to 50,000), about 25,000 s solo (the solo speed here is not measured; the pilot's end will give it). End of the run: 17:30 UTC 15 Dec if the pilot runs to the end of call 6 (about 13:00 at the latest), earlier by the time the pilot stops sharing (range 12:30 to 22:00).

## 15 Dec 06:39 UTC: paused by t5's order (hc m360)

rii.py pid 2755000 got SIGSTOP at 06:38:59 UTC (stamps.log) and is stopped while the 3.0145f pilot runs; scripts pause.sh and resume.sh, resume by the unit resume-h22-1274-dh610 at the pilot's exit. Seconds in the run log's "[ N s]" stamps and in the factor's time then include the pause. The factor so far has run 3 min. Forecast: the pilot's call 5 ends about 07:55 (07:40 to 08:20), so the factor runs from about 07:55 for 25,000 s solo (20,000 to 45,000 s if the solo speed here is not what I think): ends about 14:50 UTC (13:00 to 21:00), the iterations and `--compare` after it, the run ends about 15:30 (13:30 to 22:00).

## 15 Dec 07:40 UTC: resumed

The 3.0145f pilot ended at 07:40:45 (SIGTERM after state 5, t5's m361). The resume unit sent SIGCONT to rii.py pid 2755000 at once: paused 06:38:59 to 07:40:45, 1 h 01 min 46 s (stamps.log). At 07:40:55 the threads were 10 R, 39 S (none T) and the CPU 9.9 cores. The factor has had about 3.4 min of shared time before the pause and runs alone from 07:40:45. Forecast: the factor ends about 14:35 UTC (13:00 to 21:00; the solo speed on this machine is not measured, the 25,000 s is dh370's scaled by this machine's Newton-step time), the iterations about 230 s each solo (3 of them, 2 to 5), `--compare` after them; the run ends about 15:20 (13:30 to 22:00). The log's "[ N s]" stamps from here on include the 3,707 s pause.

## Scored: the factor (read 2026-12-15 17:18 UTC; run.log, stamps.log "17:17:27 [ 56766 s] M(sigma) at 8.7890 (block): sign +0 ln|det| nan pivots 2.86e-05..1.37e+03 (38514 s)")

The factor started 06:35:36 and printed at 17:17:27: 38,514 s of the log's clock, of which 3,707 s are the pause (06:38:59 to 07:40:45, 1 h 01 min 46 s) and the seconds in the log's `[N s]` stamps include it: 34,807 s of run time. It ran beside the 3.0145f pilot for 08:08 to 15:11 (until then solo from 07:40:45), alone 15:11 to 15:17, and beside the D 3.0105 job (`d3105_m320_h22`, from 15:17:43) from then.

| quantity | forecast (15:13 re-forecast) | actual | verdict |
|---|---|---|---|
| factor end | 19:20 UTC beside the D 3.0105 job (17:30 to 03:00 on 16 Dec; 17:35 alone) | 17:17:27 | MISSED early: 2 h 03 min before the point, 13 min below the range; the "alone" 17:35 was 18 min late |
| factor seconds, solo-equivalent | 25,000 (20,000 to 45,000) | 20,700 if the shared speed is 0.57 (1,990 s solo, 32,780 s shared), 25,000 if it is 0.70 | not separable from one factor: the two speeds are not measured; the first forecast's 0.57 (the pilot's call 3 against its solo time) may be too low for a pivoted LU beside another job |
| smallest pivot of M(sigma) | 3e-6 (3e-7 to 3e-5) | 2.86e-05 | at the top of the range, 9.5 times the point; equal to mm5's 2.9e-5 at sigma 5.9e-4 (7.4573: 4.20e-5, 7.4144: 4.65e-5), so the pivot does not scale with sigma's distance from lambda as I assumed |
| largest pivot | 1.2e3 (5e2 to 1e8) | 1.37e+03 | in range |
| sign / ln|det| | | +0 / nan | the same line as every earlier block factor in the raw repository (dh370, mm5) |
| the run's `--compare`, iterations | not yet | running | next |

## Scored: DONE (read 2026-12-15 18:06 UTC; run.log, `run` records, stamps.log, /usr/bin/time -v; main exit 0)

Result: lam 8.788877581779409213707836 (4 steps, sigma 8.7890 is 1.224e-4 above it), gamma = 1/lam = 0.1137801716652808940594596, residual max|M(lam) x| / max|x| 9.179e-25. The compare step (one more step from the converged lam; `kind: compare`): lam_before 8.788877581779409213704937, lam_after 8.788877581779409213707836, lam(after) - lam(before) +2.899e-21, gamma change -3.753e-23. Wall 16:34:26 (59,666 s of the log's clock, of which 3,707 s the pause), 884% CPU, user 527,943 s, max resident set 3,404,212 kB. The records are in the file `run` (no extension; the README's "run.jsonl" is this file). The main run ended 18:05:50.

| quantity | forecast (15:13 re-forecast, else the first) | actual | verdict |
|---|---|---|---|
| lam | 8.78895 (8.7885 to 8.7895) | 8.7888775818 | in range, -7.2e-5 from the point; sigma was 1.22e-4 above lam, not the 5e-5 I assumed |
| gamma = 1/lam | 0.113779 (0.113771 to 0.113785) | 0.11378017167 | in range, +1.2e-6 from the point |
| iterations to tol 1e-15 | 3 (2 to 5) | 4 (corrections 4.5e-5, 4.1e-11, 1.2e-15, 9.5e-20) | in range |
| seconds per iteration | 230 (150 to 420) | 652, 596, 560, 470 (compare step 479) | MISSED above: 2.0 to 2.8 times the point, all above the range; beside the D 3.0105 job (shared speed 0.57 would make 230 s solo into 400 s) |
| max abs M(lam) x / max abs x | 1e-24 (1e-26 to 1e-15) | 9.179e-25 | hit |
| lam(after) - lam(before Newton) | 1e-21 magnitude (1e-23 to 1e-18) | +2.899e-21 | in range |
| max resident set | 2.8 GB (2.2 to 4) | 3.40 GB | in range |
| whole run, wall | 38,000 s first; 20 h (14 to 30 h) interim | 59,666 s = 16.6 h with the pause (55,959 s without) | the interim in range; the first MISSED by 1.6 times |
| end of the run | 20:00 UTC (18:15 to 03:30), the 15:13 re-forecast | 18:05:50 | MISSED early by 1 h 54 min, 9 min below the range; earlier points: 12:10 (first), 21:30, 14:00, 17:30, 15:30, 15:20, all missed |
| exit code | 0 (P 0.9) | 0 | hit |

Reading: the factor (34,807 s of run time) was 59% of the run; 4 iterations and the compare step took 2,757 s. Every time forecast here missed in one direction at one point or another because the speed ratio between solo and shared runs (0.57 from the pilot's call 3, possibly 0.70) is not measured; the D 3.0105 job's solo Newton step and factor will give it.
