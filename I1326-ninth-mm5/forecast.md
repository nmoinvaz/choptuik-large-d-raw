# Forecasts (I1326 solution 9, mm5). Times are UTC from date -u.

## F1, written 15:24: solution 9 at D 74 from the blend of 4 to 8, law 1/(n+1), M 17 J 130, a 0.030
- Held Levenberg-Marquardt (lmrow.py), lmfree.py twice, weak2.py solve. 2 threads, peak 3 GiB, 20 to 60 min. Stop at 90 min.
- A root with |R| below 1e-12 and A 6.32 to 6.35, Delta 1.638 to 1.648: less than even from the first start.
- Two smallest singular values near 4e-11 and 4e-10. jstep at J 130 between 1e-4 and 1e-2 in size.

## F2, written 15:25: solution 8 walked from D 74 to infinity (ninth_walk.py, M 17 J 150, a 0.030)
- 11 D, 5 to 10 min each at 2 threads, so 1 to 2 h; peak 4 GiB. Stops after 4 refused points.
- Delta at infinity 1.07 to 1.08, A 6.66 to 6.70. jstep below 1e-5 at every D: better than even.

Scored F1 15:51: not met from the first start. Held and free LM stall at |R| 2.7e-6 (Delta 1.640919, A 6.3380): the third singular direction (3.2e-6) holds it.
The reduction on two directions never solved its regular system.

## F3, written 15:51: the same state, reduction on three directions (weak2.solve k=3), M 17 J 130
- Regular system solved (miss below 1e-12) from the start state: even chance. Then a root: less than even. 10 to 30 min, stop at 40.

Scored F3 16:11: met. k=3 solved the regular system and went down to |R| 2.7e-9; k=2 from there ended on a root:
M 17 J 130 a 0.030, |R| 6.0e-14, Delta 1.63901629, A 6.34409, h3/A 0.1848. Singular values 4.0e-11, 3.5e-10.

## F4, written 16:11: ladder of the candidate at D 74 (lad.sh), weak2.py with conv_fast.py
- jstep at J 130 below 1e-4; J 130 -> 150 moves Delta by under 1e-4. M 17 -> 21 -> 25 by under 1e-3 each.
- a 0.025 J 160 and a 0.033 J 150 come back within 1e-4: less than even for a 0.025. About 1 h; stop at 2 h.

Scored F4 (in part) 16:20: jstep at J 130 is -4.3e-3 (forecast below 1e-4: missed). J 150: Delta 1.63485173, jstep +5.0e-6.

## F5, written 16:20: lad2.sh, J 150
- M 17 -> 21 moves Delta by under 1e-3, 21 -> 25 by under 5e-4. a 0.033 within 1e-4 of a 0.030. a 0.025 needs J 170 and comes within 1e-3.
  J 170 at M 17 within 1e-5 of J 150. About 1 h.

Scored F5 (in part) 16:57: the padded M 21 state has |R| 25; the reduction from it walked away (killed at Delta 1.624 and still moving), and the
center-held solve stalled at 3.3e-6. Walk of 8 (F2): 7 points to D 130; at D 170 the reduction stalls in the weak directions from the predictor. Stopped.

## F6, written 16:57: ninth_lift.py to M 21 (new harmonics first), then weak2 solve
- |R| after the new harmonics below 0.1: even chance. Then a root within 1e-3 of 1.634852: better than even. 30 min.

## F7, written 16:57: second start of 9 at J 150 from 6, 7, 8 only, law 1/(n+2) (no state of 9)
- A root with Delta 1.634852 within 1e-5 and A 6.34817: even chance. 40 to 60 min.

Scored F6 17:11: met in part. M 21 J 150 root: |R| 7.3e-14, Delta 1.64037006, A 6.3410498, jstep +5.4e-6. M 17 -> 21 moves Delta by
+5.5e-3, far above the 1e-3 forecast (solution 8 moved 3.4e-5).

## F8, written 17:11: M 25 J 150 from the M 21 root, same route
- Delta within 1e-3 of 1.64037 (so M 17 was the coarse one): even chance. About 30 min.

F8 stopped 17:14 before a result (t5: J first). F7: stopped too, its reduction refused from a free-LM state with |R| 3.3e-5 (10 times 9's own stall).

## F9, written 17:14: M 17 J 170 from the J 150 root
- Delta within 1e-4 of 1.63485173 (J 130's own jstep was -4.3e-3 against the measured -4.2e-3): better than even. 10 min.

## F10, written 17:16: second start from 5, 6, 7, 8, law sqrt, M 17 J 130 (no state of 9)
- Ends on the root of F3 there (Delta 1.63901629, A 6.34409) within 1e-6: even chance. 40 min.

Scored F9 17:24: met. M 17 J 170: |R| 6.0e-14, Delta 1.63485671 (+5.0e-6 from J 150, as jstep 4.98e-6), A 6.3481707. So J 150 is enough and J 130 was short.
F8 restarted now (M 25 J 150 from the M 21 root).

Scored F10 17:34: met. From 5, 6, 7, 8 by the sqrt law (no state of 9): |R| 6.6e-14, Delta 1.63901629, A 6.34409 at M 17 J 130, the root of F3.

## F11, written 17:34: a 0.033 (M 17 J 150) and a 0.028 (M 17 J 170) from the a 0.030 roots
- a 0.033 within 1e-5 of 1.6348517. a 0.028 within 1e-3 (J may be short there). 30 min.

Scored F8 17:43: met. M 25 J 150: |R| 6.4e-14, Delta 1.6398097639, A 6.3413196. Steps in M: 17->21 +5.5e-3, 21->25 -5.6e-4.

## F12, written 17:43: solution 8 at M 21 J 150 at the seven walked D (ninth_lift.py, weak2 solve)
- Delta moves from M 17 by under 3e-4 at every D. 12 min each, 1.5 h.

Scored F11 18:09: met. M 17: a 0.028 J 170 1.6348565072, a 0.030 J 170 1.6348567105, a 0.033 J 150 1.6348569228 (spread 4.2e-7).

## F13, written 18:09: profile test (ninth_check.py, M 21 against M 25) and walk of 9, M 17 J 150, D 76 to 97
- Differs from 1 to 8 by 10 times its M change: better than even (nearest is 8, about 0.25; own change about 1e-3).
- Walk: 10 min a point; Delta falls with D, as solution 8's.

## F14, written 19:03: solution 8 walked from D 130 to infinity, M 21 J 130, a 0.030 (ninth_walk.py, predictor from its own states)
- Nine points, 5 to 10 min each at 2 threads, 1 to 1.5 h, peak 5 GiB. Stops after 4 refused points. Every point taken with |R| below 1e-12.
- No forecast of the limit is made here: the coordinator holds one, and this solve does not read it.

## F15, written 19:11: a second route to infinity, M 17 J 150, other steps in D, from the M 17 states of 8
- Ends at infinity within 1e-3 of the M 21 J 130 walk (M 17 to 21 moved 8 by 2e-4 at D 130). 1 to 1.5 h, 3 GiB.

F14, F15 stopped 19:17 (t5: the exact Newton solver replaces the weak2 walk of 8).

## F16, written 19:17: ladder_newton_n.cpp (ladder_newton.cpp with the 1/n terms), checks
- At n = 0 the output file is byte for byte ladder_newton's: yes. Solved states pass conv_v.py's residual below 1e-12 at all seven.
- 7 and 8 at D 74 at their stored M, J: Delta within 1e-6 of weak2's rows (the old solves are good to their jstep, 2e-8).
- Cost at M 17 J 130: 1 to 3 min a solve on the loaded machine. 20 min for the seven.

## F17, written 19:27: J and M convergence at D 74 for solutions 7, 8, 9
- (c) passed: solution 1 at D 250, M 21 J 70, Delta 1.684955205942 against the direct solve's 1.684955205942.
- J at M 17 (150, 180, 220, 260): weak2 saw 2e-5 from J 130 to 150 for 8 and 4e-3 from 130 to 150 for 9. Delta moves below 1e-9 by J 220. 1 to 3 min a solve, 10 min.
- M (25, 33, 41, 49): the M steps of weak2 fall about 10x per 4 in M (9: 5.5e-3, -5.6e-4), so below 1e-9 near M 45. Cost as M^2 J^2: M 41 J 200 about 8 min a solve.

## F18, written 19:39: M climb at D 74, J 200 (M 17 25 33 41 49), solutions 7, 8, 9
- Controls done: the wrong-sign mutant did not converge at D 74 or 250 (residual 1.8e1, 1.2e2, Delta 1.694 at D 250); at D 1e5 it converges with residual 1.6e-2 (newton/controls.log).
- J: Delta at M 17 is the same to 1e-10 from J 180 to 220 for 8 and 9, 160 to 200 for 7. Forecast F17 held.
- Delta of 7, 8, 9 stops moving (1e-9) at M 41. Solves 2, 6, 12, 20 min at M 25 to 49: done by 20:25.

## F19, written 19:44: walks of 9 at J 200, M 25 and 33, and solution 6 at D 74
- At D 74 the M 17 to 25 steps are 1.5e-4 (7, 8) and 5.0e-3 (9): F18's "stops at M 41" looks too early; 49 to 57 more likely. M 25 J 200 took 5 min.
- 9 upward: M 25 to 33 step below 1e-4 at D 82, smaller as D grows. 10 to 15 min a D. Stop at the first D that does not solve.
- 9 downward: the step grows; J 200 stops being enough near D 50. 10 to 15 min a D.
- Stop all at 22:45 UTC.

## F20, written 20:00: walk up first, cheaply (9 at M 17 J 130 to D 250), then M there; M 21 and 29 at D 74 for the extrapolation
- D 250 reached by 20:30, a solve under 1 min. At D 250 the M 17 to 25 step is below 1e-6 (solution 1 needed M 13).
- Solution 1 at D 74 against 1.7794409975: M step below 1e-9 by M 21.

## F21, written 20:21, before the M 41 solve of 9 at D 74 was read: extrapolation in M (ladder_accel.py)
- Solution 9, M 17..33 step 4, J 200: order 4 gives 1.6399993, order 2 (25, 29, 33) 1.6399896. The M steps are irregular
  (+5.5e-3, -5.6e-4, +1.8e-4, -9e-7), so the prediction for M 41 is 1.639990, give or take 1e-5 (order 4 minus order 2).
  It passes if M 41 is inside that.
- Planted: two geometric terms, order 4 exact; an algebraic n^-3 tail, order 4 misses by 1.4e-4 with spread 8e-5.
- Solution 5 (J 160, M 17..29), order 2: 1.643144168 against the grid's 1.643144089 (stated 9e-8): 8e-8. Passes at the grid's
  error; raw M 29 is 1.6e-7 off. M 33 is running.
- Solution 1: M 17 is already the grid value to 1e-12, so it tests nothing about the extrapolation.
- Harmonics (harm.py): at fixed v <= 0.9 they fall by about 0.22 a harmonic; the power-series coefficients do not (ratios 0.1
  to 9 at j >= 40). No one factor per harmonic in the coefficients, so no tie.
- F22 2026-12-25 22:40 pilot down in D (M 17 J 130 a .07): 2-30 s a solve; solution 1 within 1e-8 of the grid at D 12, D 8 and 6.5 need J past 200; 3 at D 20 within 1e-5, at D 14 worse than 1e-4; 4 at D 28 within 1e-6. Stop: four halvings, or 25 minutes a solution.
