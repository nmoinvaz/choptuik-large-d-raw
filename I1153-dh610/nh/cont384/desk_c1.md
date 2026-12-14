# #1153 cont384: continuation in D at M 384 on the nh chart, from the converged D 3.022 (desk, 2026-12-11 21:12 UTC, before any M 384 call)
Order (t5, 11 Dec): start at D 3.022 (not 3.028), node_half it, re-solve once, then steps of -0.0025 with halving, the parabola or
secant predictor through 3.022/3.024/3.026 after their node_half. Stops: more than 3 halvings, or a converged top band (p1, .95-1 of
384) above 0.05. Cap 8 h from the first M 384 call. Log per converged step: D, |F|, calls, p1 max by band, time, measured against the
forecast of the top band (x1.4 per 0.002 in D).

## Why 3.021 and 3.020 failed (their logs), and what differs now
- 3.020 (macm3, rn384_D3.0200 log): seeded from the M 320 state resampled to 384 (zero p1 above k 320), start |F| 5.41e-4; call 1 cut |F|
  by 1.23 (4.41e-4) and the floor_cut rule ended it (3847 s).
- 3.021 (dh170, m384_D3.0210 log, 10 Dec): parabola from the rn states 3.022/3.024/3.026, plain (no hold), chart redesigned (2260 steps),
  start |F| 1.65e-2; call 1 of 38184 s found no decrease along the f64 step or the dd4 retry (line search).
- Now: (1) the start is a converged M 384 state with its own tail, unlike 3.020's seed; (2) every state gets the node at x0/2 (node_half), which
  turned the M 320 failures below 3.020 into 3-call solves (old chart 3.0155: 7 calls and a floor stall, 3.0150 failed; nh: 3.0155-3.0150 converged) and
  was never tried at M 384; (3) the build is the M 320 nh recipe (parabola with a_h and m_h harmonics k >= 60 held at Z1, march_rn --hold_k 60), which
  3.021 did not have; (4) a start |F| gate before any call (below). Not different: the predictor family (parabola on rn-derived states) and the
  Jacobian solver. So a 3.021-like failure is possible; the gate is the guard.

## Rules written before the builds
- Gate: a built start with |F| above 1e-2 is not run (M 320 nh runs converged from starts up to 7.4e-3 and failed from 9.8e-3; 3.021 failed from 1.65e-2).
  The step is then halved (a halving counts) and rebuilt: 3.0195, 3.0207, 3.0214, 3.0217 (1 to 3 halvings). If 3.0217 (3 halvings) is still above the gate: stop and report.
- Pilot per D: pilot.py recipe of run_nh12_pilot.sh with --tol 1e-12 on feeder steps, floor_cut 10, gate 1e-3 after 3 calls, hold k 60.
- A converged top band above 0.05 stops the march and is reported.

## Forecasts (before the builds)
| quantity | forecast (range) |
|---|---|
| node_half 3.022, 3.024, 3.026: N1-N3 pass | pass (P 0.95) |
| start |F| after node_half at 3.022 (re-solve) | 3e-11 (1e-13 to 1e-9) |
| re-solve calls to |F| < 1e-12 | 0 or 1 (1: P 0.6; the rn state had 1.8e-13) |
| D 3.0195 parabola+hold start |F| (K3 1.2e6 x 7.3e-8) | 8e-2 (2e-2 to 3e-1); P(<1e-2) 0.10 |
| D 3.0207 start |F| (K3 x 2.3e-8) | 2.8e-2 (7e-3 to 1e-1); P(<1e-2) 0.2 |
| D 3.0214 start |F| | 1.2e-2 (3e-3 to 5e-2); P(<1e-2) 0.4 |
| D 3.0217 start |F| (3 halvings) | 8e-3 (2e-3 to 3e-2); P(<1e-2) 0.55 |
| top band .95-1 at 3.0195 / 3.0207 / 3.0214 / 3.0217 (x1.41 per 0.002 from 3.022's 7.43e-3) | 1.3e-2 / 9.5e-3 / 8.4e-3 / 7.9e-3 (each x/ 1.5) |
| M 384 call wall time at 8 threads | 4200 s (3600 to 5400) |
| a converged D within the 8 h cap | 3.0217 or lower: P 0.5; 3.0195: P 0.1 |

## Predictor test (t5's order, 21:32 UTC, builds and one residual each, no Newton call; forecasts before the runs)
Starts at 3.0195 and 3.0207: (A) parabola+hold k 60 with Delta0 of the parabola (built, 3.0195: 8.634e-2 = forecast 8e-2 hit); (B) the same state with
Delta0 from the M 512 series (march_rn --delta0 series); (C) cubic through 3.022/3.024/3.026/3.028 (--z4, all four after node_half) with the series' Delta0;
(D) the cubic with its own Delta0. Per start |F| by block: blockF.py (selftest passes; --mutate=blocks and phase fail), which also reports the phase row
(the last row; Delta is a column, not a row, so "the Delta row" is read as this row).
| quantity | forecast |
|---|---|
| (B) start |F| at 3.0195 against (A) 8.63e-2 | within 10% of (A): P 0.75 (Delta is a small part: |Delta0 error| 9.5e-5 against a start that moves F by ~1e-3 at most) |
| which block carries (A) at 3.0195 | block 0 or the horizon block: P 0.6; a node block of the valley (6 or 7): P 0.3 |
| (C) start |F| at 3.0195 (error ~ 4th difference, product 6.2e-10 against 7.3e-8) | 3e-2 (5e-3 to 2e-1); P(<1e-2) 0.3 |
| (C) start |F| at 3.0207 | 8e-3 (1.5e-3 to 6e-2); P(<1e-2) 0.55 |
| (D) against (C) | within 10%: P 0.7 |
Rule: run the first D whose best start |F| is at or below 1e-2, largest step first, with the predictor that gave it. If the largest such step is
3e-4 in D or less (about 37 steps to 3.0109), stop after the first converged step and report the step size and cost per step.

## Predictor test, results and the next builds (22:04 UTC)
Scores. Start |F| (max): 3.0195 parabola+hold, quad Delta0 8.634e-2; series 8.664e-2 (forecast within 10%: hit). 3.0207: 2.544e-2 quad, 2.546e-2 series (forecast 2.8e-2: hit).
Cubic z4 (3.022/24/26/28), 3.0195: 6.709e-2 series, 6.696e-2 quad (forecast 3e-2, range 5e-3..2e-1: inside, off by 2x; P(<1e-2) 0.3: none). 3.0207: 1.728e-2 series, 1.715e-2 quad
(forecast 8e-3, range 1.5e-3..6e-2: inside, 2x high; P(<1e-2) 0.55: no). (D) cubic quad against (C) series: within 1% (forecast 10%: hit).
Block carrying the start (blockF.py, parabola, 3.0195): block 6 max 8.6e-2 (26% of |F|_2^2) and block 7 (63%); block 6 is the node segment x 0.0025..0.005, block 7 x 0.005..0.02.
Forecast "block 0 or horizon block P 0.6": missed; "a valley node block (6 or 7) P 0.3": hit. The cubic leaves block 6 at 6.7e-2 (54%) and cuts block 7 from 3.9e-2 to 1.35e-2 (39%).
Cubic against parabola: 3.0195 -22%, 3.0207 -32%. The phase row and the Delta0 choice are not among the four largest blocks.
Fit of the cubic's start: |F| = c delta^p with delta = 3.022 - D gives p 1.9 (two points, 3.0195 and 3.0207), c 1.0e4. It reaches 1e-2 at delta 9.9e-4 (D 3.0210).
Next builds, cubic with quad Delta0 and hold k 60, 4 threads each in parallel:
| D | forecast start max|F| |
|---|---|
| 3.0211 | 8e-3 (5e-3 .. 1.5e-2); P(<=1e-2) 0.65 |
| 3.0210 | 1.0e-2 (6e-3 .. 1.7e-2); P(<=1e-2) 0.5 |
Rule: run the lowest D whose build is at or below 1e-2 (first 3.0210, else 3.0211), pilot.py from there, one converged step, then the cost report if the step is 1e-3 or less
(about 11 steps to 3.0109 then, with equal-spaced anchors from the second step on, which should let the step grow).

## Shift in ln x, stored states only (shift_diag.py, 3.022/3.024/3.026/3.028)
Per node i (x_i), delta of z(D_b) - z(D_a) = delta dw/dln x over p/x, m/x, a, c on all theta points; w differentiated by the 3-point formula across the nodes.
Result (shift_3.022-3.028.md): the share of the step explained is 0.03-0.07 at nodes 1-6 (x 1.6e-4..5e-3), 0.33-0.35 at node 7 (x 0.02), 0.45-0.52 at node 8 (x 0.05), below 0.1 beyond.
Delta is regular at nodes 7-8 (-0.0161, -0.0168, -0.0177 and -0.0101, -0.0098, -0.0096 per 0.002 in D) but its sign changes with x (+ below x 6e-4, - from 2.5e-3 to 0.1, + above 0.3), so not one translation.
The parabola's leave-one-out error at 3.022 is explained at most 0.10 (node 4), 0.012-0.014 at nodes 5-6. A shifting predictor would not cut block 6.
Controls: selftest plants a known shift and recovers it to 1%; --mutate=lin (g from x, not ln x) fails with exit 1.

## First step: D 3.0211 (cubic, quad Delta0, hold k 60), forecasts before the call
Builds: 3.0210 start 1.071e-2 (forecast 1.0e-2; block 6 carries 0.58 of |F|_2^2, block 7 0.35), 3.0211 start 8.956e-3 (forecast 8e-3; inside range 5e-3..1.5e-2). 3.0211 is under the 1e-2 gate, step 9e-4 from 3.022.
Forecasts, written before the first M 384 call (8 threads, nice 10):
| quantity | forecast | range |
|---|---|---|
| calls to converge (|F| < 1e-12 or floor cut) | 3 | 2..4 |
| |F| after call 1 | 2e-4 | 3e-5..2e-3 |
| time per call | 75 min | 65..95 min |
| total, converged step | 3.8 h | 2.2..5.5 h |
| top band p1 .95-1 at 3.0211 | 0.0075*1.4^(0.0009/0.002)=8.7e-3 | 7.5e-3..1.1e-2 |
Stop rules: |F| after call 1 above 5e-3, or a 4th call needed, or the top band above 0.05: stop and report. 8 h cap starts at the first call.

## Timing note (00:22 UTC)
3.0211 call 1 runs far beyond the 65-95 min forecast (128 min at 00:20 UTC, Jacobian still forming) with the 10-thread D 3.15 M 512 lift beside it (load 18 on 20 threads). t5 (00:2x UTC): no change; next forecasts from tonight's call times with both jobs running.

## 3.0211 call 1 (00:24 UTC), scored; forecasts for calls 2 and 3 made before they end
Call 1: |F| 8.956e-3 -> 6.99e-6 (cut 1281x), time 7842 s (131 min, lam 1, |dz| 0.492, dDelta -5.72e-6), Delta 2.2165316519233396. Forecast |F| 2e-4 (3e-5..2e-3): better than the range. Forecast time 75 min (65..95): miss, 131 min with the 10-thread lift beside it.
Quadratic constant c = |F_1| / |F_0|^2 = 87.
| quantity | forecast | range |
|---|---|---|
| |F| after call 2 | 4e-9 (c 87 held) | 1e-9..2e-8 |
| |F| after call 3 | 1e-16 | 1e-18..1e-13 |
| converged (|F| < 1e-12 or floor cut) | after call 3 | call 3 or 4 |
| call 2 and 3 time each | 130 min | 100..140 |
| end of call 3 | 04:45 UTC | 04:15..05:00 |
A fourth call would end near 06:55 UTC, past the 8 h cap at 06:10 (22:10:31 + 8 h): the cap is not enough for four calls at 131 min.

## 3.0211 call 2 (02:27 UTC), scored; forecasts for call 3 and 4 made before they end
Call 2: |F| 6.99e-6 -> 1.81e-7 (cut 38.6x), time 7291 s (122 min), lam 1, |dz| 0.494 (call 1: 0.492), dDelta +2.71e-6, Delta 2.2165343600930192. Forecast 4e-9 (1e-9..2e-8): miss, 45x high.
c = |F_2| / |F_1|^2 = 3.7e3 (call 1: 87): the quadratic constant grows with the call as in the M 320 march (2.7, 98, 1790).
| quantity | forecast | range |
|---|---|---|
| |F| after call 3 | 5e-9 (c 1e5) | 1e-9..1e-7 |
| |F| after call 4 | 3e-11 (c 1e6) | 1e-13..1e-8 |
| converged (< 1e-12) by call 4 (it_max 4) | P 0.2 | |
| calls to converge | 5 | 4..6 |
| call time | 125 min | 110..135 |
If it_max stops the run after call 4 (about 06:40 UTC), resume with --it_max raised (the checkpoint holds the last accepted step); call 5 would end past the 08:10 cap.

## t5 orders (02:30 UTC): cap 11:10:31 UTC (unit i1153c1cap2 replaced i1153c1cap), keep the step
Stop rules, fixed before call 3 ends: after call 3, stop and post the per-call table if the cut is below 10x (|F3| > 1.81e-8) or c = |F3|/|F2|^2 exceeds 1e5 (|F3| > 3.3e-9); then a smaller step from the last converged state. Otherwise run call 4, then resume past it_max 4 from the checkpoint to convergence or the cap.
Note: my call-3 median forecast 5e-9 (c 1e5) is above the 3.3e-9 line, so P(stop) is about 0.5 on the forecast.

## t5 amendment (02:35 UTC): the c rule is dropped
The only stop after call 3 is a cut under 10x (|F3| > 1.81e-8). The c > 1e5 line (|F3| > 3.3e-9) no longer stops the run: growth in c alone does not end the quadratic regime while c|F| stays below 0.1, and a cut under about 3x, which leaves it, is caught by the 10x rule. At the median forecast c|F3| = 1.5e5 x 5e-9 = 7.5e-4. P(stop) on my forecast is now below 0.1 (a cut under 10x needs |F3| above 1.81e-8, the forecast range tops at 1e-7).

## 3.0211 call 3 (04:32 UTC), scored; call 4 forecast written before it ends
Call 3: |F| 1.81e-7 -> 4.49e-11 (cut 4030x), time 7457 s (124 min), lam 1, |dz| 0.034, dDelta +1.23e-9, Delta 2.2165343613270938 (+3.08e-17). Forecast 5e-9 (1e-9..1e-7): MISS, 110x low (below the range). c = |F3|/|F2|^2 = 1.37e3 (call 2: 3.7e3, call 1: 87). The 10x stop rule did not fire; call 4 runs.
| quantity | forecast | range |
|---|---|---|
| |F| after call 4 | 3e-18 (c 1.4e3) | 1e-21..1e-14 |
| |F| after call 4 below 1e-12 (step converged) | P 0.93 | |
| call 4 time | 125 min (end ~06:37 UTC) | 110..135 |
| Delta change in call 4 | +1e-16 (|dz| ~ 1e-6) | 1e-18..1e-14 |
Call 4 is the last of it_max 4. If |F4| is below 1e-12 the step is converged and no resume is needed; else resume past it_max 4 from the checkpoint.

## 3.0211 call 4 and the step (06:29 UTC), scored
Call 4: |F| 4.49e-11 -> 1.27e-16 (cut 3.5e5x), 6954 s, lam 1, |dz| 2.33e-5, dDelta +4.21e-12, Delta 2.2165343613312998 (-2.07e-16). Forecast |F| 3e-18 (1e-21..1e-14): inside range, 40x high. Time 125 min (110..135): hit (116 min). dDelta forecast +1e-16: miss (+4.2e-12; |dz| 2.3e-5, not 1e-6). c4 = 6.3e4 (c1..c4: 87, 3.7e3, 1.4e3, 6.3e4).
The pilot ended at it_max 4 with |F| below tol 1e-12: reason it_max, converged False. A resume at --it_max 5 (run_c1_resume5.sh, 102 s) logged "|F| 1.27e-16 < 1e-12: no Newton call" and wrote nh_D3.0211_M384.npz, converged True (tol). The step's run.out line "end rc 124" is the 8 h timeout released late (the pilot had ended; 29911 s > 28800 s).
Step: D 3.0211, 4 calls, 29911 s (8.31 h), all beside a 10-thread lift. Start |F| 8.96e-3 (forecast cubic 8.956e-3).
p1 bands (p1_bands.py, selftest passes, --mutate=band fails): top band .95-1 8.76e-3 at 3.0211 against 7.43e-3 at 3.022 (x1.18 per 0.0009 in D); forecast 8.7e-3 (7.5e-3..1.1e-2): hit. Band .9-.95 1.91e-2 (1.61e-2 at 3.022).
Projection of the top band to 3.010875 at x1.18 per 0.0009: 0.057; at the x1.4 per 0.002 forecast rate: 0.049. Both sit at the 0.05 stop line.

## t5 orders 12 Dec 06:38 UTC: push 3.0211 and 3.022 M 384 states (done, f0d2aa62d); walk on, one step at a time, the same recipe, next D 3.0202, 10 threads
Stop at p1's top band .95-1 above 0.05 without asking; post the band each step. Keep 10 threads and about 30 GB free (a #1274 kernel branch comes within ~2 h).
## Step 2: D 3.0202 (cubic through nh 3.0211, nh 3.0220, nhs 3.024, nhs 3.026; quad Delta0, hold k 60), forecasts before the build
Build: run_c2_build.sh (controls sign and zero first, each must exit 1; then the build; then blockF). Step: run_c2_step.sh, pilot --it_max 6, tol 1e-12, floor_cut 10, 10 threads, timeout 14 h.
- Start |F|: 5e-3 (range 1e-3..2e-2). Basis: the cubic's error scales with the product of distances to its four nodes, 3.6e-11 here against 8.8e-11 at 3.0211 (ratio 0.41), times 1.5 for the higher derivative nearer D*, on 8.96e-3.
- P(start |F| < 1e-2) 0.7. Build 5 min (range 4..10).
- Calls to |F| < 1e-12: 4 (range 3..5), P(3) 0.25, P(4) 0.5, P(5) 0.2. Time per call 80 min (range 65..115) with the lift gone; step 5.5 h (range 3.5..8.5 h).
- Call 1 |F| after: 2e-6 (range 1e-7..1e-4).
- p1 top band .95-1 at 3.0202: 1.05e-2 (range 9.5e-3..1.25e-2), from 8.76e-3 at 3.0211 and 7.43e-3 at 3.022 (x1.18 each 0.0009; P(growth rate above 1.18) 0.5). P(above 0.05) < 0.001. Stop line 0.05.
- Delta(3.0202) - Delta(3.0211): Delta is falling about 1.18e-2 per 0.0009 (2.2271229 at 3.022, 2.2165344 at 3.0211: -1.059e-2 per 0.0009); forecast -1.04e-2 (range -1.0e-2..-1.1e-2).
Scored (06:41 UTC): start |F| 5.273e-3 (forecast 5e-3, range 1e-3..2e-2): hit; P(<1e-2) held. Both controls exit 1 (sign 06:39:38, zero 06:39:54). Build 94 s for the three runs, the real one 62 s (forecast 5 min, range 4..10: miss, low; the step-1 build's 317 s had 4 threads beside a lift). Delta0 2.20573567010802 (quad). Margin 5.5966e-4, 2156 tilted steps. Block 6 holds 61% of |F|_2^2, block 7 31%.
Step 2 started 06:41 UTC as unit i1153c2s1 (run_c2_step.sh, it_max 6, 10 threads, cap 14 h).
Call 1 (07:22 UTC): |F| 5.27e-3 -> 2.28e-6 (cut 2.3e3x, lam 1, |dz| 0.879), Delta 2.2057333449530638 (-1.73e-16), dDelta -2.33e-6. Forecast 2e-6 (1e-7..1e-4): hit. Time 2424 s = 40.4 min (forecast 80, range 65..115): miss, low, 2x; the 3.0211 calls ran 116-131 min beside a 10-thread lift. c1 = 82 (3.0211: 87).
Call 2 forecast: |F| after 5e-9 (range 1e-10..1e-7; c 1e3, range 40..4e3), time 40 min (range 35..60), dDelta -1e-9 (range -1e-8..-1e-11). Remaining calls to tol 1e-12: 2 more (P 0.6), 3 more (P 0.3). Step total 2.7 h (range 2.3..4).
Call 2 (08:09 UTC): |F| 2.28e-6 -> 1.58e-7 (cut 14.4x, lam 1, |dz| 0.883, min pivot 2.4e-6), Delta 2.2057342331272682 (-1.82e-16), dDelta +8.88e-7. Forecast |F| 5e-9 (1e-10..1e-7): miss, 32x above the top of the range. dDelta forecast -1e-9 (-1e-8..-1e-11): miss (sign and size). Time 2757 s = 46 min (forecast 40, range 35..60): hit. c2 = 3.0e4 (c1 82). The cut is 1/(c|F|) = 14.6x, above the 10x floor rule but close.
Call 3 forecast: |F| after 7.5e-10 (c 3e4; range 1e-11..1e-8, c 1e3..3e5), P(cut under 10x, which stops the step) 0.1 (it needs c|F| above 0.1, i.e. c above 6e5). Time 46 min (40..60). Call 4 then puts |F| near 1e-14 (c|F|^2); P(tol 1e-12 met after call 4) 0.65, after call 5 0.3. Step total 3.2 h (2.7..4.5).
Call 3 (09:15 UTC): |F| 1.58e-7 -> 1.43e-10 (cut 1.1e3x, lam 1, |dz| 1.52e-2), Delta 2.2057342387574415 (-1.74e-16), dDelta +5.63e-9. Forecast |F| 7.5e-10 (1e-11..1e-8): inside, 5x high-side miss (actual lower). Time 3909 s = 65 min (forecast 46, range 40..60): miss, high: load 18 with the #1274 job (~8 threads) on the other threads since ~08:48. c3 = 5.7e3 (c1..c3: 82, 3.0e4, 5.7e3).
Call 4 forecast: |F| after 1.2e-13 (c 5.7e3; range 2e-14..2e-12), P(<1e-12) 0.9, P(<1e-14) 0.1. Time 65 min (45..75) while #1274 runs. The pilot checks tol before call 5, so no resume is needed with it_max 6; ends ~10:25 UTC. Step total 3.7 h (3.4..4.2). dDelta +1e-12 (range -1e-11..1e-11).
Call 4 (10:46 UTC): |F| 1.43e-10 -> 3.33e-16 (cut 4.3e5x, lam 1, |dz| 7.29e-5), Delta 2.2057342387588115 (+9.43e-17), dDelta +1.37e-12. Forecast |F| 1.2e-13 (2e-14..2e-12): miss, 360x low. dDelta forecast +1e-12 (-1e-11..1e-11): hit. Time 5473 s = 91 min (forecast 65, range 45..75): miss, high: #1274's rii.py on the other threads from 08:48 to ~10:50. c4 = 1.6e4. The pilot stopped on tol (|F| 3.33e-16 < 1e-12, no call 5), converged True, no resume needed with it_max 6.
## Step 2 result: D 3.0202, 4 calls, 14726 s (4.09 h), start |F| 5.27e-3
|F| after: 2.28e-6, 1.58e-7, 1.43e-10, 3.33e-16; call times 40.4 (unloaded), 46.3 (unloaded), 65.2 (loaded), 91.2 (loaded) min. c: 82, 3.0e4, 5.7e3, 1.6e4. Delta(3.0202) 2.2057342387588115661436901641149171650662313545542; Delta(3.0202) - Delta(3.0211) = -1.0800e-2 (forecast -1.04e-2, range -1.0e-2..-1.1e-2: hit).
p1 top band .95-1 (p1_bands.py; selftest passes, --mutate=band exits 1): 1.04e-2 at 3.0202 (forecast 1.05e-2, 9.5e-3..1.25e-2: hit); 8.76e-3 at 3.0211, 7.43e-3 at 3.022; ratio 1.187 per 0.0009 (1.179 the step before). Projection at x1.187 per step: 0.05 is reached after 9.2 steps (D 3.0119), 10.3 steps reach 3.0109: 0.061. Band .9-.95 2.27e-2, .8-.9 8.64e-2.
## Step 3: D 3.0193 (cubic through nh 3.0202, nh 3.0211, nh 3.0220, nhs 3.024; quad Delta0, hold k 60), forecasts before the build, machine unloaded
- Start |F| 4e-3 (range 1e-3..1.5e-2): node-distance product 2.06e-11 against 3.57e-11 (x0.58), times 1.3 for the derivative growth, on 5.27e-3 and 8.96e-3 before it. P(<1e-2) 0.8. Build 70 s (range 50..120).
- Calls to tol 1e-12: 4 (P 0.7), 3 (0.1), 5 (0.2). Call 1 |F| after 1.5e-6 (1e-7..1e-4). Time per call, alone on the machine, 44 min (38..55); step 3.0 h (2.5..4).
- p1 top band .95-1 at 3.0193: 1.24e-2 (range 1.1e-2..1.45e-2). Stop line 0.05: P(above) < 0.001.
- Delta(3.0193) - Delta(3.0202): -1.101e-2 (range -1.06e-2..-1.14e-2; the last differences -1.0589e-2, -1.0800e-2).
Scored (10:50 UTC): start |F| 4.183e-3 (forecast 4e-3, 1e-3..1.5e-2): hit; both controls exit 1; build 61 s (forecast 70, 50..120): hit; Delta0 2.1947133235832766 (quad); margin 5.6448e-4; blocks 6 and 7 hold 58% and 32% of |F|_2^2.
Step 3 started 10:50 UTC as unit i1153c3s1 (run_c2_step.sh 3.0193; 10 threads alone on the machine; t5: #1274 stopped).
