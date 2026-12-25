# Forecasts (times UTC, from date -u)

## 2026-12-24 01:04 solution 8, before the first run
By hand, from the differences of solutions 3 to 7 (task table and states.csv). The +- are guesses.

| D  | Delta         | A           |
|----|---------------|-------------|
| 68 | 1.671 +- 0.005 | 8.41 +- 0.03 |
| 46 | 2.000 +- 0.004 | 9.10 +- 0.03 |

Time: D 68 solved in 10 min, D 46 (kf 5) in 60 min, kf 13 at D 45 to 47 and checks in 90 min more.

## 2026-12-24 01:12 test: solution 6 at D 46 predicted from 1 to 5, kf 5 to 13
Start: Delta 1.928802 (3.2e-3 low). Forecast: converges to 1.932037167 within 1e-5 at kf 13, in 10 min.

## 2026-12-24 01:53 solution 7 at D 46 from 1 to 6 (corrected 6), --quot, kf 5 to 13, before the run
By hand from the differences of 1 to 6: Delta 1.967 +- 0.002, A 8.42 +- 0.03 (+- guesses). Time 25 min.
Score of the test of 6: the old forecast (1.932037 within 1e-5) was wrong: the stored value is biased; with --quot kf 13
reads 1.932188, still rising 7e-6 per stage.

## 2026-12-24 02:20 solution 8 at D 74 from t5's states of 3 to 7, before the first run
From the differences of 3 to 7 at D 74: Delta 1.6300 +- 0.0010, A 8.23 +- 0.01, h3/h1 0.214 +- 0.003 (+- guesses).
At D 46: Delta 2.00 +- 0.01, A 9.1 +- 0.05. Time: D 74 to kf 9 in 20 min; D 70 to 45 by steps about 2 h.
Score: 7 at D 46 by my two routes (kf 7 first, kf 3 first) did not converge.

## 2026-12-24 02:37 solution 8 at D 74, start from 3-6 and my 7 (kf 5), x = 1/(n + 12), --approach=newton
Forecast: Delta 1.6312 +- 0.0008, A 8.24 +- 0.01, h3/h1 0.214 +- 0.002 (the +- are my guess, from the differences of 3..7 and the
held approach's end point 1.63117, A 8.234). Time: kf 9 solved in 30 min on 3 threads.

## 2026-12-24 02:47 solution 8 at D 74 again, start from 3-6 and my 7 (kf 7), x = 1/(n + 2), --approach=newton
The c = 12 run walked (next step 5.7 to 22, A to 8.398): scored as a miss. Forecast: Delta 1.6312 +- 0.0004, A 8.234 +- 0.004,
h3/h1 0.214 +- 0.002, next step at the first point below 1. Time: kf 9 solved in 30 min on 3 threads.

## 2026-12-24 02:58 solution 7 at D 74 with the repaired table (3 re-solved), kf 5 to 13 from my kf 5 state
Forecast: Delta 1.63258 +- 3e-5 at every kf, kf 11 and 13 within 1e-5 of each other, A 7.663 +- 0.001. Time 20 min on 3 threads.
Score of the c = 2 run of 8: miss (plain Newton diverged, |F| 1e58; damped Newton stalled at 3.4e-5; c = 1 diverged too).

## 2026-12-24 03:10 solution 7 at D 74 on M 48, kf 5,7,9, held approach from the M 32 kf 5 state
Forecast: kf 5 within 1e-5 of the M 32 value 1.6326104685 (guess: 3e-6 off). Time: kf 5 in 8 min, kf 9 in 30 min, 2 threads.
Score of the repaired-table run so far: kf 5, 7, 9 as forecast within 3e-5 (1.6326105, 1.6326025, 1.6325802); not within 1e-5 of each other: miss.

## 2026-12-24 03:15 solution 7 at D 74, M 32, kf 11 then 13 from the kf 9 state, 40 min cap (t5), dt_max 0.2
Forecast: kf 11 converges, Delta 1.63253 +- 4e-5 (guess from the creep so far and from t5's kf 9 run). Time 30 min for kf 11.
Score of the M 48 run: miss, the resampled start has |F| 2.85 (cause not yet known); stopped.

## 2026-12-24 03:30 solutions 6 and 7 at D 74, each with its own solved q7 and q9 (q11 up from R7), kf 5 to 13 and 5 to 11
Forecast: 6's steps shrink (each below half the one before) and its Delta at kf 9 stays within 2e-5 of 1.6359687588. 7's
steps shrink too once q9 is its own: |kf 11 - kf 9| below 2e-5. Time: 6 in 30 min on 1 thread, 7 in 20 min on 1 thread.

## 2026-12-24 03:41 solution 7 at D 74, its own q7 q9 (first pass), kf 5 to 11 from the kf 5 state
Forecast: the steps fall to below 2e-6 (t5: below 1e-7 by the second pass); Delta at kf 9 between 1.63248 and 1.63254
(my kf 9 run with the rebuilt tail was at 1.632488 and falling). Time 25 min on 1 thread.

## 2026-12-24 04:27 null test from the kf 11 ks 500 state, --tail=5, kf 5 then 9, ks 500
A (t5's spec: own quotients 7 9 11, the table from 13 up): Delta about 1.63241 (as my second pass), not 1.632483, because
r13 and up are rebuilt from the solved r11 while the state holds them from the old one. B (own quotients 7 to 23):
Delta 1.6324830 to 1e-7 at kf 5 and 9. t5's forecast for A: 1.632483 to 1e-7. Time 10 min on 1 thread each.
Score: A missed t5's forecast (1.6324673961 at kf 5, -1.6e-5) and mine (1.63241: off 5e-5). B as forecast (1.6324830215).

## 2026-12-24 04:33 solution 7 at D 74, kf 13 from the kf 11 ks 500 state (tail 11: q13 up from the table), ks 500
Forecast: Delta within 2e-5 of 1.6324830215. Time 30 min on 2 threads.

## 2026-12-24 04:34 solution 8 at D 74 from 4-7 (index, c = 1), hmob 4, ks 500, held approach, 7's quotients, kf 5 first
Forecast: kf 5 solves, gains near 1e24 after the retake, Delta 1.6310 +- 0.001, A 8.23 +- 0.01, h3/h1 0.214 +- 0.003.
Time: kf 5 in 8 min on 3 threads.
Score: miss. Held kf 5 walked (next step 7-9, Delta 1.6321 to 1.6377), stopped. Now --approach=newton, same start: forecast
it converges with next step below 1 at the first point, or diverges within 10 iterations. 10 min on 3 threads.
Score: Newton kf 5 also walked (next step 7.8 to 9.3, A 8.2368 to 8.2435), stopped by the 3-times rule.

## 2026-12-24 04:44 8 at D 74: (1) q7 q9 extrapolated from 4-7, kf 5; (2) kf 7 free from the start
Forecast: (1) walks as before (the quotients moved by at most 1.1e-3). (2) even odds; if it converges, Delta 1.6310 +- 0.001,
A 8.23 +- 0.01. 10 min each or three next steps above 1.
Score: (1) walked as forecast; (2) walked too (stopped at three next steps above 1: 7.2, 10, 1.8). t5's (3) cannot be built:
no states of 6 or 7 at D 100, none of 7 at D 60. First step (diag_dir.py) as the measure of a start: 4-7 index c 1..7 7.6 to 11,
4-7 recurrence 8.3, 3-7 index c=1 0.35, c=2 1.1; control 7 from 3-6 c=1 0.088.

## 2026-12-24 04:56 8 at D 74 from the 3-7 start (c=1), first node 0.3, kf 5,7,9, ks 500, quotients R8q; newton and held
Forecast: kf 5 solves with next step below 1e-2 within 10 min. Delta 1.6308 to 1.6340 (the linear step says 1.6348, the
differences of Delta say 1.6308), A 8.22 to 8.25, h3/h1 0.214.

## 2026-12-24 05:03 pseudo-arclength (ladder_8up_arc.py) at D 74, kf 5
Control: 7 from the 4-6 start at c = 7 (first Newton step 13). Forecast: reaches lam 0 at Delta 1.63246 +- 1e-4, A 7.6626,
in under 10 min, after at least one fold. 8 from the 3-7 c=1 start (first step 0.35): even odds of a zero; if found, Delta
1.6308 to 1.637, A 8.15 to 8.25. 20 min.
Score arclength: control did not reach 0 in 25 steps (lam 0.79): FAIL. 8: fold at lam 0.473, lam back to 0.499 at step 24.

## 2026-12-24 05:29 control: newton kf 5 on 7 from starts with first step 0.088 (3-6) and 0.34 (4-6, c = 1)
Forecast: both solve (Delta 1.63246 +- 1e-4) within 10 min. If the 0.34 one walks, 8's start (0.35) is simply too far.

## 2026-12-24 05:31 t5's grid test of 6 (M 32 vs M 48)
Two things changed in t5's M 48 run, not one: M 32 -> 48 and hmob 8 -> 0 (resolve2.sh, grid()). Added test: M 32 with hmob 0.
Forecast: the M 32 grid is not the cause (its top harmonics of p1 below 1e-5 of harmonic 1 at D 50). M 32 hmob 8, kf 5, own 23
ties returns 1.8684353146 to 1e-9. M 32 hmob 0 moves towards 1.86755 (even odds). The M 48 state at M 32, hmob 0, stays
within 1e-6 of 1.86755 (even odds). 7 at D 74 moves below 1e-6. 1 h for D 50; 3 h more for D 59 and 7 at M 48.
Score controls: both solve 7 (1.6324589 from the 0.088 start, 1.6324738 from the 0.34 start): as forecast.
Grid, residual only: hmob is not the cause (M 32 |F| identical for hmob 0, 4, 8 and ks 500, 700). D 50: M 32 state leaves
3.3e-7 at M 48 and 2.9e-7 at M 64; t5's M 48 state leaves 6.1e-10 at M 64.

## 2026-12-24 05:33 grid solves, kf 5, own ratios 7..23 of the M 32 state
Forecast: M 32 null returns 1.8684353146 to 1e-8. The M 48 state at M 32 returns to 1.8684353 (the M 32 grid's own zero),
so (a). D 59 moves below 1e-4 at M 48; 7 at D 74 below 1e-5. 15 min for the M 32 runs, 1.5 h for each M 48 run.
- Grid D 50: M 32 null 1.8684353146265 and M 48 state back at M 32 1.8684353146239: (a). Null as forecast; the return as forecast.

## 2026-12-24 06:01 restarts with the fixed ladder_reduce.py (ef3fef6e), no shift, own ties, own kf
Expected bound: every |change of Delta| below 1e-6, most below 5e-8. The residue seen was s1 = 1.2e-30 for 1.7e-8 at D 74,
kf 5; the unexplained 4e-7 at kf 11 is the largest I have seen. The x500 state at kf 5 and 9 (nullB) moved below 5e-13.
Shift check on 7 at D 74: 1.6324830215427 to 1e-11.

## 2026-12-24 06:39 horizon terms at D 74, kf 11
Forecast: 7 at ks 600 stays at 1.6324828909534 to 1e-10. 6 at ks 500 (stored at 400: 1.6359689617494) moves below 1e-7.
Score horizon terms: 7 at ks 600 1.6324828909536 (stays, 1.4e-13); 6 at ks 500 moved +8.0e-9: as forecast.
Score grid: 6 at D 59 moved +2.58e-4 at M 48 (forecast below 1e-4): miss.

## 2026-12-24 08:04 6 at D 50, M 48 -> 64
Forecast: change below 1e-5 (the residual ratio 6.1e-10 / 2.9e-7 times the M 32 -> 48 change is 2e-6). 4 h on 2 threads.
Score: 5 at D 74 moved -9.0e-8 at M 48 (forecast below 1e-5): as forecast.

## 2026-12-24 08:55 7 at D 74 on M 48 with --inner=qd, and 6 at D 74 on M 48
The double-double run stalled at |F| 1.7e-20 (factor 4 per step), 3 h. Forecast: 7's points converge quadratically with qd;
7 moves 1e-5 to 1e-3; 6 moves below 1e-5. 3 h for 7, 2 h for 6.

## 2026-12-24 09:13 7 at D 74 M 48: the factor 4 phase, t5's test
Forecast: at the state after iteration 2, twice the Newton step cuts |F| by at least 100. The slow harmonics are above 31 (M 32 has
no such phase). 20 min on 2 threads.
Score: at the state after iteration 2, 2 x gave 1.4e-22 from 1.0e-12 (1 x: 2.5e-13): as forecast. The halving harmonics are above 40
(m at nodes 4 and 5, c0, c): as forecast. But the next full step goes back, so factor 2 alone cycles.

## 2026-12-24 09:26 the step from the vertex
Forecast: moving sqrt(F/F before) of the distance from the vertex, then Newton, reaches |F| 1e-28 in 4 more steps.
Score: 6 at D 50 M 48 -> 64 moved -2.0e-8 (forecast below 1e-5): as forecast.
Score: after the vertex step, Newton reached |F| 5.4e-31 at iteration 11, 12 iterations in all, not the forecast 8. Plain Newton took 25.

## 2026-12-24 09:48 ladder_8up_double.py on 5 and 7 at D 74 M 48
Forecast: 5 (control) reaches 1.6431440885483 within 1e-11, in 70 min against 120 min plain. 7 gets through its first t-step and
solves within 3 h; its Delta moves 1e-5 to 1e-3 from M 32.

## 2026-12-24 09:49 7 at D 74 on M 48 with the rule, before reading any result
Forecast: |Delta(M 48) - 1.632482890953| is 3e-5 (between 3e-6 and 3e-4), sign unknown; 2 h on 2 threads.
Note: the mutation 'random' is no control, a random direction holds part of the slow one and shows the factor 4 as well.

## 2026-12-24 10:52 6 at D 74 on M 48 with the rule, before the run
Forecast: |Delta(M 48) - 1.6359689697732| is 2e-5 (between 2e-6 and 2e-4); 3 h on 1 thread.

## 2026-12-24 12:54 8 at D 74 from the 3..7 c = 1 start, with the fixed ladder_reduce.py
Forecast: walks as before (next step over 1 and growing), no zero at kf 5 in 40 min: the fault left about 1e-30 in s, against
|s| of 5e-25 here.

## 2026-12-24 12:54 6 at D 59 on M 64 from its M 48 state, before the run
Forecast: |Delta(M 64) - 1.7576248133470| is 3e-8 (between 3e-9 and 3e-7); 2 h on 2 threads.

## 2026-12-24 13:24 full Newton for 6 at D 74 on M 48, no held direction
Forecast: converges to |F| 1e-31 in under 30 steps, |Delta - 1.6359689697732| below 1e-5. 1 h on 2 threads. Even odds: the
full system's condition number is about 1e25, which the walk exists to avoid.

## 2026-12-24 13:29 score of the full Newton for 6 at D 74, and the march in D
Full Newton: miss. First step 5.0e-2, damped by 256, still moves Delta by 8.0e-6: stopped by the rule (logs/w6.log).

## 2026-12-24 13:29 march of 6 on M 48 from D 59, one solve to time it
Forecast: not solved at D 59.25. The line through D 50 and 59 is off by about 1e-3 there, and full Newton's steps are not
small on this system. 10 min.

## 2026-12-24 13:41 march of 6 on M 48, one step of 0.01 from D 59
Step 0.25 missed the forecast's "off by 1e-3" the other way: two quadratic steps, |F| 1.2e-4 to 5.4e-15, then a step of 7e-3
in a weak direction that damping cannot take (NOT SOLVED, 692 s). Forecast for 0.01: solved in 3 to 6 steps, even odds.

## 2026-12-24 13:57 two controls for the march in D
A: full Newton at D 59 from the solved M 48 state of 6 there. Forecast: a floor at step 0 or 1, exit 0.
B: the same march of 6 on M 32 from D 50 and 59, step 0.25, two solves. Forecast: both solved in 3 to 5 steps.

## 2026-12-24 14:17 score of the march controls, and one that should pass
A: hit (step 0, exit 0). B: miss. The M 32 march of 6 stalls exactly as on M 48 (third step / |F| is 3e13, logs/dm.log).
C: the same march of solution 2 on M 32, from D 47 and 48 (kf 13). Forecast: solves D 48.25 in 3 to 6 steps.
C missed: the stored solution 2 states are "short: good for a start only" and Newton wanders from them (first step 1e-1).
D: one solved state of solution 3 (D 74, M 32, kf 15), constant predictor, step 0.05. Forecast: solved in 3 to 6 steps.
D missed (kf 15 is too ill-conditioned). E: the same with kf 5. Forecast: solved, first step under 0.1.
E missed. F: D 59.000001 from the solved M 32 state of 6, constant predictor. Forecast: solved, exit 0.

## 2026-12-24 14:23 control asked by t5: solution 1 on M 32, D 74 to 74.25, the same full Newton
Forecast: solved in 3 to 5 steps (the script is not at fault).

## 2026-12-24 14:31 solution 1, D step 1e-6, the same full Newton
Forecast: solved (then the script is sound and the failures are the radius of Newton).

## 2026-12-24 14:34 sign test again, with its roots solved below 1e-36 first (bar unchanged)
Forecast: both roots reach 1e-40 or below, and each planted start returns to its root: exit 0. Odds 0.6. 70 min.

## 2026-12-24 14:34 score of 8's rerun
Hit: walks as before, the next step 0.35 to 120, STOP after 5 min (logs/s8h.log).

## 2026-12-24 14:36 bootstrapped march, test on solution 1 at M 32 from D 74 to 74.25
Forecast: reaches 74.25 (exit 0) in under 12 solves, 10 min.

## 2026-12-24 14:39 bootstrapped march of 6 on M 48 from D 59 to 63
Forecast: passes D 59.001, step grows past 0.1, reaches 63 (exit 0) in 2 to 3 h. 4 to 8 min a solve. Odds 0.6.

## 2026-12-24 15:09 march of 6 restarted with up to 16 steps a D
Score so far: two points solved (413 s, 685 s), D 59.0015 not solved in 8 steps with a first step of 1.8e-12. Forecast:
the degree 3 starts after the next point converge in 5 steps or fewer and the D step grows. Odds 0.5.

## 2026-12-24 15:18 march of 6 on 4 threads
D 59.005 solved: 6 steps, first 5.8e-12, 499 s on 2 threads. The M 64 walk is stopped (t5). Forecast: degree 3 starts take
6 steps or fewer, about 5 min each on 4 threads.

## 2026-12-24 15:26 march of 6 without the D 59 seed
The D 59 state (|F| 1.7e-35) is 1.1e-15 off the quadratic through the three clean points; nodes 1e-8 apart multiply that by
9e7. Forecast: the degree 2 start at D 59.009 is solved in 6 steps or fewer.

## 2026-12-24 16:14 re-tie of 6 at D 61.78 to its own ratios, a trial before D 63
Forecast: round 1 moves Delta by 1e-7 to 1e-5, round 2 by under 1e-10. Each solve 10 min on 1 thread; 1 to 2 h.

## 2026-12-24 16:55 march of 6 from D 63 to 74, and the re-tie at D 63
Trial re-tie at D 61.78 (to x = 5e-3): Delta falls linearly, 6.83e-7 per unit of x. Forecast: at D 63 own-ratio Delta is
1.719283015389955 minus 5e-7 to 9e-7, 1 h. March: 30 to 40 points of 4 to 8 min, D 74 between 19:40 and 21:30 UTC, so the cap
at 21:00 UTC may cut it short.

2026-12-24 16:56 t5: cap moved to 22:30 UTC; at D 74 re-tie, then compare with M 32 value 1.6359689697732.

## 2026-12-24 17:32 march restarted faster
Newton ends at |F| 1e-31, degree 8, step at most 0.27. Forecast: 3 to 4 Newton steps and 140 to 220 s a point, D 74 between
19:20 and 20:10 UTC.

2026-12-24 18:14 score: own-ratio Delta at D 63, round 1, is 1.7192816478718 = first-ties value minus 1.37e-6: forecast (5e-7 to 9e-7) too small. Time 1 h 19 min against 1 h.

## 2026-12-24 18:44 first-order meeting point of the ties at D 63
Forecast: check passes; Delta moves from 1.7192816478718 by 3e-8 to 3e-7. 5 to 15 min.

## 2026-12-24 19:10 march of D 63 to the first-order ties
Predicted Delta 1.7192818724493 (moved +2.246e-7, error of that about 1e-9). Forecast: the solved value is within 1e-9 of
it, about 1 h on 1 thread.

## 2026-12-24 19:48 D 74: tie the marched state to its own ratios
Marched to 74 at 19:48 (forecast 19:20 to 20:10): Delta 1.635938949962196 with the D 59 ties. Forecast for the own-ratio value:
1.635938949962 minus 1e-6 to 2e-5 (the D 63 shift was -1.15e-6), done by 20:40 UTC. It will not equal the M 32 value
1.6359689697732: M 32 is off by 1e-4 order for this solution.

2026-12-24 19:49 t5: new part (solution 7 at M 48, then 8), cap 02:00 UTC 25 Dec.

## 2026-12-24 19:51 forecast of solution 7 at D 74 on M 48 (logs/forecast7.log)
Delta 1.6328 +- 6e-4, A 7.655 +- 0.015. The bar is the spread over fit choices: polynomials in 1/(n + c), c 0 to 3, on
solutions 3 to 6 and 1. Leave-one-out of 6 misses by -8e-4 to -2.1e-3 in Delta, -0.02 to -0.09 in A.

## 2026-12-24 19:57 walk of 7 on M 48 at D 66, 1 thread
Forecast: at least 1 h a few points at 1 thread; near double roots as for 6. Whether it reaches s = 0 is open: 50%.

## 2026-12-24 19:57 walk of 7 on M 48 at D 66, 1 thread
Forecast: at least 1 h a few points at 1 thread; near double roots as for 6. Whether it reaches s = 0 is open: 50%.

## 2026-12-24 20:32 D 74 re-tie, jumps past x = 0.095
Forecast: x = 0.2 solves (55 percent); if it fails twice, walk in D with the ratios moving along (t5).

## 2026-12-24 20:59 D walk of 6 from D 63 own to 74, ties moving
Forecast: like the march from 59, 2 to 2.5 h; passes D 74 with ties within 1e-3 of its own (60 percent).

2026-12-24 22:56 own-tied march at D 63.77 (degree 5, step 0.2). Forecast: D 74 between 23:50 and 00:40 UTC.

2026-12-24 23:37 UTC stopped walk w766 (halving, next step 0.45, gain 9e25); started the two direct starts for 7 at D 74 (s74, 1 thread). Forecast: first steps above 1e-6 from both, by 00:15.
2026-12-24 23:43 UTC started the walk of 7 at D 74 (w774, 1 thread). Forecast: not at zero by 01:30, its gains near 1e17 at the start.
2026-12-24 23:57 UTC started the walk of 7 at D 74 (w774, 1 thread). Forecast: not at zero by 01:30, its gains near 1e17 at the start.

2026-12-25 00:12 UTC note: the two w774 entries of 23:43 and 23:57 did not start (start74.py failed, then the name was taken). The walk runs as w774b since 00:06.
Score, direct starts for 7: index first step 0.227, padded took no step. As forecast.

2026-12-25 01:34 UTC scores. Own-tied march to D 74 by 00:40: missed; it stood at D 71.84 at 01:20 and was stopped at 01:27. Walk of 7 at D 74 not at zero by 01:30: as forecast (stopped 01:00). Solution 7 at D 74, Delta 1.6328 +- 6e-4: not scored, not solved.
