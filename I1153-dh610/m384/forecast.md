# I1153-dh610/m384 forecast: written 2026-12-17 01:23 UTC, before the stub test ends and before any solve

Machine dh610, runner t2t. Orders t5 m421. B384 runs beside a gamma job (job 4 is in its iterations, job 5 in its factor),
and after job 5 ends beside the W44 gamma job, so every call shares the 20 threads with a 10-thread job. The README's cost
table (1.44 h a B384 call) is for one job alone.

## Before the run

| quantity | forecast | range | basis |
|---|---|---|---|
| stub test | ends "m384_test: every case judged as expected" | ends 01:35 (01:28 to 02:05) | kit tested on the Mac; here the machine is loaded |
| dry run | "M384 dry: every step printed, nothing run", "API yes" | | README, Mac static result for the worktree HEAD with the overlay |
| B384 start (gates R1-R4, controls exit 1) | pass | | README, the resample alone moved \|F1\| by at most 6e-14 |
| first Newton call starts | about 02:20 | 01:50 to 03:00 | job 4 DONE 01:25 to 02:00, then the resample, smoke call (about a minute) |

## B384, the walk's M error at W56 (D 3.00915625)

| quantity | forecast | range | basis |
|---|---|---|---|
| start max\|F\| | 4e-3 | 1e-3 to 1e-2 | README; rn384 starts doubling per 0.004 in D |
| call time beside a gamma job | 2.5 h | 1.8 to 4 h | README 1.44 h alone; my jobs run +30 to +100% when shared |
| calls | 6 | 4 to 8, P(8 or fewer) 0.9 | README, junk-24 runs 4, 6 and 5+ calls |
| end max\|F\| | 2.7e-11 | 1e-11 to 1e-10 | README, the junk-24 runs |
| end | stall or it_max, not the floor rule | P 0.7 | README table of earlier runs |
| last \|dDelta\| | 5e-12 | 1e-13 to 1e-9 | README |
| Delta(384) - Delta(320) | -2.1e-6 | -1.0e-6 to -4e-6 | README -1.9e-6 to -2.3e-6; the series at D 3.022 and 3.028 |
| B384 verdict | bars pass (B1, B2, B3) | P 0.75 | README |
| \|F1\| change M 320 to 384 | under 1e-3 relative | P 0.6 | no basis for a larger move; the resample alone moved it 6e-14 |
| beta/sqrt(D-3) change | under 1e-3 relative | P 0.5 | same; this is the question B384 answers |
| peak RSS | 3.5 GB | 3.3 to 4.5 GB | README, junk runs 3.4 to 3.5 GB |
| B384 solve and its checks end | about 17:40 on 17 Dec | 12:00 17 Dec to 04:00 18 Dec | 6 calls at 2.5 h from 02:20, then the point check and spectrum |
| 16 h cap (CAP_H) hit | P 0.15 | | 8 calls at 2.5 h is 20 h; a rerun resumes from the checkpoint |

First call end forecast: about 04:50 (03:50 to 06:30).

## Stub test and dry run (read 2026-12-17 01:28:18 UTC, before the start; t5 m422 orders the start)

Stub test with venv-main on dh610: 31 of 32 cases ok. Case 31 (real inputs, pinned) ended 'M384 yes VERDICT BETWEEN, M256 TRUNCATION' as expected, and its extra check 1 passed (start npz, 'R3: pass', 'pinned'). Its extra check 2 failed: it pins the Mac's exact text '|F1| 273.565298 -> 273.565298 (+0.000e+00)', and here B384's line reads '(-5.684e-14)' with beta/sqrt(D-3) '(+3.053e-16)', 1 ulp of 273.565 and the resample's rounding on x86 (the kit README gives at most 6e-14). t5 (m422): the defect is the test's pin, not the kit, t5 fixes the pin after the run, nothing edited here. Dry run: 'M384 dry: every step printed, nothing run', api_check.txt 'API yes', 50 GB available. Forecast: the real B384 start reads |F1| change within 6e-14 and beta/sqrt(D-3) within 1e-15 (P 0.9), to score at the start gates.

## Scored: the start of B384 and the smoke call (unit m384 started 2026-12-17 01:28:24 UTC, stopped 01:28:54, read 01:29 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| B384 start gates R1-R4 and both resample controls | pass, controls exit 1 | R1, R2 (kmax 80, band_tail 1.137e-16, truth_max_ulp 0.4995), R3 pass; numpy and parity controls rc 1 with 1 R3 FAIL line each; start in 24 s | hit |
| first Newton call starts | about 02:20 (01:50 to 03:00) | none: the run stopped at the smoke call | MISSED, see below |
| smoke call (pilot.py --it_max 0) | passes in about a minute | rc 2 in seconds: "pilot.py: error: --chord_from is not for --junk or --damping nleq" (pilot.py line 869 of the worktree 25414a4a) | MISSED. m384.sh line 49 FLAGS holds "--chord_from 1e-5 --chord_max 30", and EXTRA holds "--junk 24 ...". The stub test runs a fake pilot.py, and api_check.py checks Solver and driver names, not the argument combinations |

m384_stop.txt written, driver exit 1, no Newton call ran, no kit file edited. Reported to t5; the unit is not restarted until t5 answers.

## Scored: t5's fix (m423, raw ac1ee865), stub test, dry run, restart (unit m384 started 2026-12-17 01:36:59 UTC, read 01:39 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| stub test on ac1ee865 | ends "every case judged as expected" | 33 ok lines, "m384_test: every case judged as expected", exit 0, 01:30 to 01:36:43 (case 31, real inputs, 219 s) | hit; case 31 now accepts the resample's rounding |
| dry run | "M384 dry: every step printed, nothing run", API yes | both, 01:36:53 | hit |
| B384 start | skipped, already passed | "already passed, skipped" (the start npz of 01:28) | hit |
| smoke call (pilot.py --it_max 0) | passes in about a minute | "smoke: ok start |F| 7.954e-03 wall 129.2 s" (2839 tilted steps, Delta 2.0509607420347060) | passes; 129 s is twice the forecast, with W44's checks beside it |
| B384 start max abs F | 4e-3 (1e-3 to 1e-2) | 7.954e-03 | in range, 2.0 times the point |
| first Newton call starts | about 02:20 (01:50 to 03:00) | 01:39:10 | MISSED early by 41 min: the first start stopped at the smoke call and the restart found the machine idle |

The solve (10 threads, cap 16 h, EXTRA --junk 24 --junk_edge 8 --junk_sigma_floor 1e-12, no chord flags) began 01:39:10 beside W44's main run (10 threads, factor not yet started). Revised first call end: 04:10 (03:10 to 05:30); the end of the solve about 16:30 on 17 Dec (11:00 to 03:00 on 18 Dec); the other rows stand.

## Scored: B384 call 1 (read 2026-12-17 05:59 UTC; log "05:59:02 state 1: |F| 9.76e-05 Delta 2.0509619380963131 (-7.89e-18) ... (105 s)", jsonl it 1)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call time beside a gamma job | 2.5 h (1.8 to 4 h) | t 15,339.5 s = 4.26 h (call 1 began 01:41:38, state 1 at 05:59:02), beside W44's Newton steps (976% cpu) | MISSED above the range, 1.7 times the point; the README's 1.44 h is one job alone |
| first call end | about 04:50 (03:50 to 06:30) as first written, 04:10 revised | 05:59:02 | in the first range, 1.2 h after its point; the 04:10 revision missed |
| \|F\| after call 1 | no forecast | 7.954e-03 -> 9.76e-05 (cut 81), lam 1.0 (full step), max abs dz 29.9, dDelta +1.196e-06, 0 directions removed, 24 weak ones solved | |
| peak RSS | 3.5 GB (3.3 to 4.5) | rss 2,093.9 MB at the end of call 1, 0.68 GB at state 0 | reading so far: under the range; the peak is read at the end |

Consequence for the cap: calls at 4.3 h end at 10:16 (2), 14:35 (3), 18:53 (4); CAP_H (16 h from 01:39:10, so 17:39) lands in call 4. The kit resumes a capped solve from its checkpoint (t5 m422), and call 4's partial work is lost. W44's factor (from about 06:10, 11 h) runs beside until about 17:40, and the calls after that run alone (1.44 h each), so the cap is the only thing that makes this slow. Reported to t5; nothing is edited.

## Cap raised to 30 h (t5 m440), written 2026-12-17 06:02:47 UTC before the restart

Reason: a call takes 4.26 h beside W44 (call 1: t 15,340 s, of which the Jacobian t_jac is 15,082 s, so the call time follows the cores it gets). At that rate 16 h from 01:39:10 (cap 17:39) falls 2.9 h into call 4 and loses that work, W44's factor ending about 17:40. New cap: CAP_H=30, every other flag and the unit's environment unchanged.

Checkpoint check (read-only, run still going, 2026-12-17 06:02:47 UTC): B384/k384bw56_D3.009156_M384_ckpt.npz, written 05:59:02 UTC, loads with it 1, Fs [7.95371179736298e-03, 9.757681831970792e-05], equal to rows 0 and 1 of the jsonl, start fingerprint cee22286343ea41a. The fingerprint holds pilot.py's flags, not CAP_H, so the resume accepts it. pilot.py's it_max counts the calls done: the loop runs while len(Fs) - 1 < it_max with Fs read from the checkpoint, so --it_max 8 stays 8 calls in all, call 1 included, and the resume starts call 2. Call 2 has run since 05:59:02, so its first minutes are lost (about 8 min at the stop).

Stop: SIGTERM to the process group of the timeout wrapper (pgid 3175793: the wrapper and the pilot python 3175794), not the m384.sh shell (pgid 3175164). m384.sh then writes its own m384_stop.txt ("no record, pilot rc 143"); it is moved aside to B384/m384_stop_m440.txt, and the unit is started again.

| quantity | forecast | range |
|---|---|---|
| resume line | "resuming from the checkpoint after 1 steps", then "Newton call 2 of at most 8" | P 0.95 |
| call 2 starts | 06:12 UTC | 06:08 to 06:20 |
| call beside W44's factor | 4.3 h | 3.3 to 6 h (the factor may slow it more than W44's Newton steps did) |
| call alone, after W44 ends | 2.0 h | 1.4 to 3.0 h (README 1.44 h; dh610 alone not measured, 10 threads on 8 P cores) |
| call 2 ends | 10:30 | 09:20 to 12:30 |
| call 3 ends | 14:50 | 12:40 to 18:30 |
| call 4 ends (the last 0.6 h alone) | 18:25 | 16:30 to 22:00 |
| calls in all | 6 | 4 to 8, P(8 or fewer) 0.9 |
| end of the solve | 22:25 17 Dec | 18:25 17 Dec to 02:30 18 Dec |
| point check and spectrum end | 23:30 17 Dec | 19:30 17 Dec to 04:00 18 Dec |
| \|F\| after call 2 | 3e-6 | 3e-7 to 3e-5 (call 1 cut 81) |
| peak RSS | 2.6 GB | 2.1 to 3.5 GB (2.09 GB at the end of call 1) |
| cap hit (30 h from the restart, about 12:10 on 18 Dec) | P 0.03 | |
| W44 ends | about 17:40 17 Dec | t5; my forecast 17:50 |

The unit goes on to K384, N384 and Z384 after B384 with the same CAP_H, since m384.sh holds it for every case. B384's result is posted when it lands; the later cases are not forecast here.

## Scored: the cap change (stopped 06:02:54, restarted 06:03:01, read 06:03:13 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| checkpoint loads as state 1 | it 1, Fs [7.954e-03, 9.7577e-05] | it 1, Fs [0.00795371179736298, 9.757681831970792e-05], equal to the jsonl rows 0 and 1 | hit |
| stop | SIGTERM to the timeout wrapper's group (pgid 3175793) ends the pilot, m384.sh writes its stop | pilot gone in 1 s; m384.sh wrote "STOP: solve k384bw56: no record (pilot rc 143 ...)" at 06:02:54 and exited 1; the unit went failed; the file is kept as B384/m384_stop_m440.txt, the old m384.out as B384/m384_out_before_m440.txt | hit; W44's units were not touched |
| work lost from call 2 | about 8 min | 3 min 52 s (05:59:02 to 06:02:54) | smaller than forecast |
| restart | unit m384 again, same environment, plus CAP_H=30 | `systemctl --user reset-failed m384`, then systemd-run with the six variables of the old unit and CAP_H=30, 06:03:01; m384.log "cap 30 h" | hit |
| resume line | "resuming from the checkpoint after 1 steps", then "Newton call 2 of at most 8" | both: 06:03:03 and 06:03:13 | hit |
| call 2 starts | 06:12 (06:08 to 06:20) | 06:03:13 | MISSED early by 9 min: the stop and the start took 19 s, not minutes |
| it_max | stays 8 calls in all | "Newton call 2 of at most 8" | hit |

The pilot of the new run: timeout 30h wrapper pid 3206187 (pgid 3206187), python 3206188. The forecast rows above for the calls, the end of the solve and the peak RSS stand, shifted 9 min earlier at the start of call 2.

## Scored: B384 call 2 (read 2026-12-17 09:35 UTC; log "09:35:44 state 2: |F| 3.64e-07 Delta 2.0509531382446498 (+2.02e-16) ... (92 s)", jsonl it 2)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| call 2 time beside W44 (factor since 06:18:50) | 4.3 h (3.3 to 6 h) | t 12,658 s = 3.52 h, t_jac 12,424 s (call 1: 15,082 s, beside W44's Newton steps) | hit, 0.82 of the point |
| call 2 ends | 10:30 (09:20 to 12:30) | 09:35:44 | hit, 54 min early |
| \|F\| after call 2 | 3e-6 (3e-7 to 3e-5) | 3.644e-07 (9.757e-05 -> 3.644e-07, cut 268), lam 1.0, max abs dz 0.585 (call 1: 29.9), junk 0 | in range, at its low end |
| peak RSS | 2.6 GB (2.1 to 3.5) | rss 2,100 MB at the end of call 2, 2,094 MB at call 1 | in range at its low end; the peak is read at the end |
| dDelta | not forecast per call | call 1 +1.196e-06, call 2 -8.800e-06; Delta 2.0509531382446498 against the M 320 value 2.0509607420347060 (state 0, -2.2e-16): -7.60e-06 so far | the forecast for Delta(384) - Delta(320), -2.1e-6 (-1e-6 to -4e-6), is likely a MISS: the call-2 step alone is 8.8e-06 |

Revised after call 2 (written 09:37 UTC): call 3 beside W44 at 3.5 h (3.0 to 4.5): ends 13:05 (11:50 to 15:00); call 4 ends 16:35 (14:30 to 19:30); call 5 starts 16:35, runs 1.2 h beside the factor (W44 ends about 17:55) and then alone: ends 19:05 (16:35 to 23:00); call 6 ends 21:05. Calls in all 6 (4 to 8, the cut of 268 against 81 says the quadratic regime starts about call 4). End of the solve 21:05 17 Dec (16:35 17 Dec to 01:00 18 Dec); point check and spectrum 22:10 (17:40 17 Dec to 03:00 18 Dec). End |F| 2.7e-11 and last |dDelta| 5e-12 stand. Cap: 30 h from 06:03 is 12:03 on 18 Dec, P(hit) 0.03.

## Scored: B384 call 3 (read 2026-12-17 13:05 UTC; log "13:05:16 state 3: |F| 5.06e-08 Delta 2.0509531383693940 (-1.81e-16) ... (93 s)", jsonl it 3)

| quantity | forecast (revised 09:37) | actual | verdict |
|---|---|---|---|
| call 3 time beside W44's factor | 3.5 h (3.0 to 4.5) | t 12,478.6 s = 3.47 h, t_jac 12,263 s | hit |
| call 3 ends | 13:05 (11:50 to 15:00) | 13:05:16 | hit, on the point |
| \|F\| after call 3 | "quadratic regime starts about call 4" | 3.644e-07 -> 5.060e-08, cut 7.2, lam 1.0, max abs dz 0.0688 (call 2: 0.585), junk 0; pilot.py: "a cut of 7.2 with max|dz| 6.88e-02 above 1e-12 is not a floor; the run goes on" | MISSED: the cut fell from 268 to 7.2; no quadratic gain yet |
| dDelta | | +1.247e-10 (call 2 -8.800e-06) | Delta settled: 2.0509531383693940 |
| Delta(384) - Delta(320) | -2.1e-6 (-1e-6 to -4e-6) | -7.604e-06 (Delta 2.0509531383693940 against the M 320 value 2.0509607420347060), moving 1.2e-10 in the last call | MISSED, 3.6 times the point and 1.9 times the top of the range; the row is read from a state at |F| 5e-8, final value at the end |
| peak RSS | 2.6 GB (2.1 to 3.5) | rss 3,237 MB at the end of call 3 (2,100 MB at call 2) | in range, near the top; the peak is read at the end |

Revised after call 3 (written 13:07 UTC): the cut of 7.2 per call does not reach the floor rule soon, so the run probably ends at it_max (8 calls in all, P 0.6; fewer P 0.4). Call 4 beside W44 (3.47 h): ends 16:35 (15:30 to 18:30). W44's factor line about 17:45. Call 5 starts 16:35, 1.2 h beside, then alone: ends 19:00 (17:30 to 22:00). Calls 6, 7, 8 alone at 2.0 h (1.4 to 3.0): 21:00, 23:00, 01:00 18 Dec. End of the solve at it_max 01:00 18 Dec (19:00 17 Dec to 05:00 18 Dec). Point check and spectrum 02:10 18 Dec (20:00 17 Dec to 06:30). End |F| 5e-10 (1e-11 to 2e-8), last |dDelta| 1e-12 (1e-14 to 1e-9). Cap, 30 h from 06:03 (12:03 on 18 Dec), P(hit) 0.08.

## Scored: B384 call 4 (read 2026-12-17 16:38 UTC; log "16:38:47 state 4: |F| 2.22e-12 Delta 2.0509531383259771 (+1.96e-16) ... (91 s)", jsonl it 4)

| quantity | forecast (revised 13:07) | actual | verdict |
|---|---|---|---|
| call 4 time beside W44's factor | 3.5 h (3.0 to 4.5 as call 3) | t 12,720 s = 3.53 h, t_jac 12,394 s | hit |
| call 4 ends | 16:35 (15:30 to 18:30) | 16:38:47 | hit, 4 min late |
| \|F\| after call 4 | end 5e-10 (1e-11 to 2e-8) at it_max | 5.060e-08 -> 2.225e-12, cut 22,700, lam 1.0, max abs dz 3.77e-06 (dz_full 9.04e-06), 10 junk directions removed (sigma 2.0e-07 to 2.6e-06) | MISSED below the range: the junk step took out 10 directions this call (none in calls 1 to 3) and the cut jumped from 7.2 to 22,700 |
| dDelta | last 1e-12 (1e-14 to 1e-9) | -4.342e-11 | not the last call yet |
| Delta(384) - Delta(320) | -2.1e-6 (-1e-6 to -4e-6) | -7.6037e-06 (Delta 2.0509531383259773), unchanged to 4e-11 since call 3 | MISSED, as at call 3 |
| peak RSS | 2.6 GB (2.1 to 3.5) | rss 3,336 MB at the end of call 4 | in range, near the top |

Revised after call 4 (written 16:41 UTC): max abs dz 3.8e-06 is above 1e-12, so the pilot goes on to call 5 (it started 16:38:47). Call 5 beside W44 until its end about 17:55 (1.2 h, a third of a call), then alone at 2.0 h (1.4 to 3.0): ends 19:10 (17:50 to 22:00). |F| after call 5 1e-13 (1e-15 to 2e-12); the run ends there if the cut is under 10 (floor) or max abs dz is under 1e-12 (P 0.4). Otherwise call 6 ends 21:10. Calls in all 5 (P 0.4), 6 (P 0.4), 7 or more (P 0.2). End of the solve 21:10 17 Dec (19:10 17 Dec to 01:00 18 Dec); point check and spectrum 22:15 (20:15 17 Dec to 03:00 18 Dec). End |F| 1e-13 (1e-15 to 2e-12), last |dDelta| 1e-12 (1e-14 to 1e-10). Cap (12:03 on 18 Dec) P(hit) 0.02.

## Note: the junk step of call 4 (t5 m473, 2026-12-17 16:42 UTC; not a scoring)

Per t5 m473 the calls are scored only at convergence by the registered rule. The call 4 section above was written before m473 and stays as pushed (33868a796); no per-call scoring from here on.

- Filter: `junk_call` with `--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12` and `--junk_delta_max` at its default 1e-9, the kit's EXTRA, on in every call from call 1 (same flags in the call 1 start, the m440 restart and the fingerprint). `driver.junk_subspace` takes the 24 weakest right singular directions of the call's LU (Rayleigh-Ritz) and removes from the step those with |Delta component| < 1e-9, or sigma < 1e-12.
- Call 4 removed 10 of the 24, sigma 1.99e-07, 2.01e-07, 4.02e-07, 9.85e-07, 1.14e-06, 1.90e-06, 2.41e-06, 2.43e-06, 2.57e-06, 2.59e-06. All are far above the 1e-12 floor, so the Delta-content test (|Delta component| < 1e-9) removed them, not the floor. The record does not hold the Delta components themselves (junk_subspace returns sigmas only); the test is known only by exclusion.
- Calls 1 to 3 removed none: all 24 had Delta content at or above 1e-9. The window is the same in all four calls (weakest 1.98e-07 to 1.99e-07, 24th 2.93e-06 to 2.94e-06; edge window of 32 to 3.8e-06, no gap). Why 10 directions lost their Delta content at call 4 is not read from the logs; a guess is that the Ritz vectors rotate inside this gapless cluster as the state converges.
- Step: dz_full 9.04e-06, dz after removal 3.77e-06. Call 4 lam 1.0.
- Delta across call 4: 2.05095313836939379 -> 2.05095313832597734, -4.3416e-11 (relative -2.1e-11), 5.7e-06 of the M 320 to 384 shift of -7.60e-06. The removed directions have Delta content below 1e-9 each and the step is at most 9.04e-06, so the removal changes Delta by at most about 10 x 1e-9 x 9e-6 = 1e-13 (a bound, not measured), 500 times below the -4.3e-11. The dDelta is the retained step's.

### Correction to the bound above (t5 m474, 2026-12-17 16:43 UTC)

`dd_norm` (multidouble) is max |h + l|, so `dz_full` 9.04e-06 and `dz` 3.77e-06 are max-norms of the step (junk_call's `full = dd_norm(dh, dl)`), not 2-norms. A removed direction's coefficient is at most the step's 2-norm, at most sqrt(N) x 9.04e-06 with N = 35,329 unknowns (sqrt N = 188). The bound on the removal's effect on Delta is then 10 x 1e-9 x 188 x 9.04e-06 = 1.7e-11, not 1e-13: 2.6 times below call 4's -4.3416e-11, not 500 times. The record keeps no Delta component of dz_full - dz (only dDelta of the retained step), so the bound stays a bound. The 2-norm of the step is probably well under sqrt(N) x max, so the true effect is smaller, not measured. The sentence "500 times less" in the note above and in the hc to t5 is wrong.

## Revised at the end of W44 (written 2026-12-17 19:24 UTC; not a scoring)

W44's chain ended 19:21:08, so B384 runs alone from here. Call 5 began 16:38:47 and is 2.7 h in (961% cpu, rss 2.34 GB at 19:22). Calls 2 to 4 took 3.5 h beside W44's factor; alone a call was forecast at 2.0 h (1.4 to 3.0). The 2.7 h are about 0.77 of a call beside W44 (2.7 / 3.5), so the rest is about 0.23 of a call alone, 0.5 h: call 5 ends 19:50 UTC (19:30 to 20:40). Later calls, if call 5 does not end the run, take 2.0 h alone: call 6 ends 21:50 (21:30 to 23:30). The calls in all (5 at P 0.4, 6 at P 0.4, 7 or more at P 0.2), the end |F|, last |dDelta| and cap forecasts of the 16:41 revision stand; the solve ends 19:50 if call 5 is the last, else 21:50, with the point check and spectrum about 1 h after (the 16:41 estimate of 22:15 for the latest case moves to 22:50).

## Scored: B384 by the registered rule (read 2026-12-17 19:34 UTC; m384_stop.txt, B384/*.json, *.log; the clock read 2026-12-17 19:33:54 when this section was written)

The solve ended without a converged state: call 5 began 16:38:47 and at 19:32:52 its line search found no step ("no step: line search", all halvings), after the junk-frozen step again removed 10 directions (sigma as in call 4) with max|dz| 6.454e-06 before removal. m384.sh stopped itself at 19:32:53 (unit m384 failed, exit status of the stop): "B1 FAIL reason line search, |F| 2.225e-12 (bar 1e-10), last step 4.34e-11 (bar 1e-09; |dDelta| of Newton call 4); Delta 2.0509531383259773394734, calls 4, chord rows 0, wall 48589.5 s". The failed row is in the pilot's json (reason line search, converged False), not in the jsonl; the trial |F| of the halvings are not recorded. The kit's B1 takes tol, floor, floor_cut, it_max and stall as lawful stops (m384_summary.py STOP_OK); line search is not one, so B1 fails although both numeric bars hold. Nothing after B1 ran: no point check, no spectrum, no B2/B3, no K384, N384 or Z384. No kit file edited, nothing rerun.

| quantity | forecast (revised 16:41, 19:24) | actual | verdict |
|---|---|---|---|
| call 5 end | 19:50 UTC (19:30 to 20:40) | 19:32:52 (2 h 54 min, 10,445 s) | hit, 17 min before the point, inside the range; no slowdown from W44 ending or t5's A/B: 2.90 h against call 4's 3.53 h |
| calls in all | 5 at P 0.4, 6 at P 0.4, 7 or more at P 0.2 | 4 states, call 5 failed in its line search | MISSED: no row 5 |
| end \|F\| | 1e-13 (1e-15 to 2e-12) | 2.225e-12 (state 4; call 5 gave no state) | above the range top by 1.1 times |
| last \|dDelta\| | 1e-12 (1e-14 to 1e-10) | -4.3416e-11 (call 4, the last step taken) | in range, 43 times the point |
| Delta(384) - Delta(320) | -2.1e-6 (-1e-6 to -4e-6) | -7.6037e-06 (Delta 2.0509531383259773) | MISSED, as at calls 3 and 4 |
| B1 | pass, P 0.75 | FAIL, reason line search | MISSED |
| peak RSS | 2.6 GB (2.1 to 3.5) | 3,335.6 MB | in range |
| cap (30 h from 06:03) | P(hit) 0.02 | not hit; wall 48,589.5 s = 13.5 h (this restart 13 h 30 min) | hit |
| spectrum, point check | | not run | |

The end |F| is 11 times below the lowest of the earlier 22-node M 384 runs with --junk that the kit README lists (D3.0145f, 2.446e-11; D3.0150 and D3.01475f, 2.75e-11 and 2.68e-11), at other D. The earlier ones ended at stall or it_max at about 2.7e-11 (kit README table); this one ended by a line search that found no decrease of |F|_2 below 2.225e-12 with its step.

## Forecast: c5_line, the t = 0 part (t5 m479; written 2026-12-17 19:38:16 UTC, before the run)

Looked for call 5's trial values and kept step in B384/*.json (no hist or trials key), *.jsonl (rows 0 to 4 only; trials sit in each taken step's row, call 5's failed record was never appended), *.log (prints no trial) and run.out: absent. junk_call keeps them in memory only (pilot.py hist), and the kept step (sh, sl) is never saved. Regenerating the kept step needs the exact Jacobian, t_jac 12,394 s at call 4 (3.4 h), 4.6 times the 45 min cap, so the t = 2^-k part of item 3 is not run; the cheap part is: |F|_2 and max|F| at state 4 twice (probe_t0.py: pilot.py's own resume and plan, junk_call replaced by a residual probe), plus a control with Delta nudged by 1e-12.

| quantity | forecast |
|---|---|
| state 4 equals B384's checkpoint (the probe's own check) | yes, P 0.97 (a resume from a fingerprint mismatch would start at state 0 and the probe stops) |
| t = 0 repeat identical to the last bit | yes, P 0.85 |
| t = 0 equals call 4's recorded values (max\|F\| 2.2249508322830444e-12, \|F\|_2 2.2577139022208957e-11) | yes to the last bit, P 0.75; otherwise within 1e-3 relative |
| control (Delta + 1e-12) changes \|F\|_2 | yes, P 0.95 |
| machine time to the end | 8 min (4 to 15), 10 threads on CPUs 10-19, nice 10 |

## Scored: c5_line, the t = 0 part (t5 m479; scored 2026-12-17 19:40:30 UTC; B384/c5_line/probe_t0.json)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 4 equals B384's checkpoint | yes, P 0.97 | yes (pilot logged "resuming from the checkpoint after 4 steps", and the probe's bit comparison with B384's _ckpt.npz holds) | hit |
| t = 0 repeat identical | yes, P 0.85 | yes: \|F\|_2 2.2577139022208957e-11 and max\|F\| 2.2249508322830444e-12 both times | hit |
| t = 0 equals call 4's record | to the last bit, P 0.75 | to the last bit, relative difference 0.0 in both | hit |
| control (Delta + 1e-12) changes \|F\|_2 | yes, P 0.95 | \|F\|_2 6.531217022680813e-11 (2.9 times), max\|F\| 1.233867220996051e-11 (5.5 times) | hit |
| machine time | 8 min (4 to 15) | 81 s wall for the probe (4 min 30 s CPU, 687 MB peak); the unit ran 19:38:16 to 19:39:37 | below the range |

The residual evaluation is deterministic here, so call 5's line search failed on real values: the trials are not noise
of the evaluation. The t = 2^-k part of item 3 was not run: it needs the kept step, which was not saved, and its
regeneration costs the exact Jacobian, 12,394 s of call 4's 12,456 s (t_jac, t_call in B384's jsonl row 4).

## Forecast: c5_line, the full-step run (t5 m482 option A; written 2026-12-17 21:06:20 UTC, before the run)

Rebuilds call 5's step from state 4 (about 2.9 h of Jacobian, as call 5's 10,445 s) and records what the pilot kept in
memory. Reasoning: calls 1 to 4 ran the same filter, so the 10 removed directions' part of F was never reduced. Call 4
cut |F|_2 by 5,500 (1.25e-7 to 2.26e-11) while the full step stayed at 9.0e-6 then 6.5e-6, so the full step is mostly
the removed directions and F at state 4 is mostly their image. Along the kept step the first-order slope is then
-2 |F_kept|^2, small, and the t^2 term of the residual wins at every t down to 2^-12. t5's two readings of the result are
the f64 floor (model far below |F|, |F(t)| flat) and the filter (model near |F|).

| quantity | forecast |
|---|---|
| the rebuilt step prints call 5's log line (10 removed, sigmas, max\|dz\| 6.454e-06, edge window) | yes, P 0.85 |
| max\|dz_kept\| | 2.8e-6 (1.5e-6 to 6.4e-6) |
| \|dDelta\| of dz_kept | 5e-11 (1e-12 to 1e-9); below 1e-9 P 0.9 |
| Delta part of the 10 removed directions together | below 1e-9, P 0.8 |
| \|F + J dz_full\|_2 / \|F\|_2 (exact product) | below 0.01, P 0.75 |
| \|F + J dz_kept\|_2 / \|F\|_2 | at least 0.9 P 0.6; 0.1 to 0.9 P 0.25; below 0.1 P 0.15 |
| share of F in the span of the removed directions' images | at least 0.9, P 0.6 |
| all 13 trials along dz_kept fail the Armijo test | P 0.9; some of k = 11, 12 pass P 0.2 |
| \|F(t)\|_2 along dz_kept for t <= 2^-4 | within 1% of \|F\|_2, P 0.75 |
| \|F(1)\|_2 along dz_kept | above \|F\|_2: ratio 1.2 (1.0 to 4), P 0.85 |
| \|F(t)\|_2 along dz_full for some t in 2^-12 .. 2^-1 | below \|F\|_2, P 0.75 |
| \|F(1)\|_2 along dz_full | above \|F\|_2, P 0.8 |
| jvp against the residual's own difference at t = 2^-12 | own product fits better than the other step's (control), P 0.9 |
| cause | filter's settings (removed descent) P 0.6; f64 floor P 0.2; neither P 0.2 |
| machine time to the end | 3.4 h (3.0 to 4.0); the 4 h cap is hit at P 0.12 |
| peak RSS | 3.3 GB (2.8 to 4.0) |

## Scored: c5_line, the full-step run (t5 m482 option A; scored 2026-12-17 23:27:58 UTC; B384/c5_line/c5_full.jsonl, c5_summary.md)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| rebuilt step prints call 5's log line | yes, P 0.85 | yes, character for character | hit |
| max\|dz_kept\| | 2.8e-6 (1.5e-6 to 6.4e-6) | 6.95e-10 (\|dz_kept\|_2 2.29e-9; max\|dz_full\| 6.454e-06 is all in the removed directions) | MISSED, 4,000 times below |
| \|dDelta\| of dz_kept | 5e-11 (1e-12 to 1e-9), below 1e-9 P 0.9 | 1.0e-16 | below 1e-9 hit, range missed |
| Delta part of the 10 removed together | below 1e-9, P 0.8 | -1.52e-14 | hit |
| \|F + J dz_full\|_2 / \|F\|_2 | below 0.01, P 0.75 | 2.7e-9 | hit |
| \|F + J dz_kept\|_2 / \|F\|_2 | at least 0.9, P 0.6 | 0.9999977 | hit |
| share of F in the removed directions' images | at least 0.9, P 0.6 | 0.9999977 | hit |
| 13 trials along dz_kept fail Armijo | P 0.9; k = 11, 12 pass P 0.2 | all 13 fail, none passes | hit |
| \|F\|_2 along dz_kept for t <= 2^-4 within 1% | P 0.75 | within 3e-7 | hit |
| \|F(1)\|_2 along dz_kept above \|F\|_2 (ratio 1.2) | P 0.85 | 0.9999977, below | MISSED |
| \|F(t)\|_2 along dz_full below \|F\|_2 for some t | P 0.75 | for every t | hit |
| \|F(1)\|_2 along dz_full above \|F\|_2 | P 0.8 | 4.56e-17, 2.0e-6 of \|F\|_2 | MISSED |
| jvp against the difference, control | own product fits better, P 0.9 | 1e-10 and 5e-10 against 1.0 and 468 | hit |
| cause | filter's settings P 0.6; f64 floor 0.2; neither 0.2 | filter's settings (kept-space slope 4.6e-6 below Armijo's 1e-4) | hit |
| machine time | 3.4 h (3.0 to 4.0), cap hit P 0.12 | 2 h 13 min (step built after 1.91 h); the cap not hit | below the range |
| peak RSS | 3.3 GB (2.8 to 4.0) | 2,091.5 MB (cgroup 2 G) | below the range |

The two missed signs share one cause. I took the quadratic term of F at the full step to be as large as the kept step
of call 4 implied (F'' of order 1). It is 4.6e-17 at |dz_full| 6.5e-6, so the full step is an accurate Newton step.

t5's m479 forecast: |F| along the kept step within a factor 3 of 2.2e-12 for small t, hit (within 3e-5 of it at every t);
rises for t near 1, missed (it falls to 0.99997 of it); the kept |dDelta| below 1e-9, hit (1.0e-16). Its conclusion, the
floor of the f64-Jacobian step, does not hold: the f64 step is accurate here (model residual 2.7e-9 of |F|); the floor
is the filter's, in the kept space.

## Forecast: state 5 (t5 m483; written 2026-12-17 23:30:19 UTC, before the run)

State 5 is the t = 1 point of the full-step sweep (trial full k = 0 of c5_full.jsonl: |F|_2 4.5628144985e-17, max|F|
2.1807048068e-17), formed again from c5_steps.npz.

| quantity | forecast |
|---|---|
| \|F\|_2 and max\|F\| of state 5 equal c5_full.jsonl's t = 1 values to the last bit | yes, P 0.9 (the same dd_add and residual on the same plan; the t = 0 repeat and call 4's record were bit-equal) |
| max\|F\| <= 1e-15 | yes, P 0.97 (2.18e-17) |
| \|Delta(5) - Delta(4)\| <= 1e-12 | yes, P 0.97 (-1.51e-14) |
| Delta(5) - Delta(4) | -1.5105e-14 (the Delta component of dz_full in dd) |
| Delta(384) - Delta(320) | -7.60370874356e-06 (state 4: -7.603708728458e-06) |
| selftest of the bars on planted numbers | state 4's own numbers (F 2.22e-12, dDelta 0): F bar FAILS, Delta bar passes; planted (F 1e-17, dDelta 2e-12): Delta bar FAILS; (F 2.18e-17, dDelta -1.51e-14): both pass; a nudged state fails the formation check |
| machine time | 2 min (1 to 5), 10 threads on CPUs 10-19, nice 10 |

### Scored: state 5 (t5 m483, run 2026-12-17 23:31:36 to 23:32:01 UTC)

| row | forecast | result | |
|---|---|---|---|
| \|F\|_2 and max\|F\| equal c5_full.jsonl's t = 1 values | yes, P 0.9 | both equal to the last bit | hit |
| max\|F\| <= 1e-15 | yes, P 0.97 (2.18e-17) | 2.180704806764014e-17 | hit |
| \|Delta(5) - Delta(4)\| <= 1e-12 | yes, P 0.97 (1.51e-14) | 1.5105389699589e-14 | hit |
| Delta(5) - Delta(4) | -1.5105e-14 | -1.51053896995889855804811991510355265e-14 | hit |
| Delta(384) - Delta(320) | -7.60370874356e-06 | -7.6037087435634764e-06 | hit |
| selftest of the bars on planted numbers | the four cases as listed | all four ok | hit |
| machine time | 2 min (1 to 5) | 25 s wall (residual 19.0 s, solver build 5 s), 62.5 s CPU | missed |
| memory | none given | peak 687 MB | no forecast |

6 hit, 1 missed, 1 without a forecast (8 rows). Both of t5's bars are met, so state 4 had converged and only the filter stopped it.
