# Forecasts, I1326-fourth-macm3 (times UTC)

## F1 2026-12-25 04:13 stage 0, hp build (LTO off, 16 codegen units, 3 jobs, nice 15, beside other jobs)
Forecast: 15 to 30 min, cargo target under 2.5 GB, peak memory under 9 GB. The stored state at D 46 gives Delta 1.8784994391 to 1e-10.

## F2 2026-12-25 04:15 the fourth's curve and grid (before any solve of mine)
Inputs: Delta 1.8916690978 (D 45), 1.8784994391 (46), 1.86591142646 (47) from the task; harmonic ratios from
I1326-ladder/fourth_walk2/*.jsonl; the second's slope in 1/(D - 2) falls from 14.6 at D 40 to 12.9 near D 12.
| D | Delta of the fourth | p1's tail ratio r(k+2)/r(k) | points M needed |
|---|---|---|---|
| 40 | 1.967 +- 0.003 | 0.38 | 48 |
| 30 | 2.19 +- 0.02 | 0.43 | 64 |
| 20 | 2.65 +- 0.06 | 0.52 | 80 to 96 |
| 12 | 3.6 +- 0.2 | 0.66 | 96 to 128 |
The +- are my guesses of the forecast's error, not bounds. Against the curves: the fourth is above the second and the
third below D 45 and climbs about 1.7 times as fast (slope 24.9 at D 45, the second's 14.6 near D 40). No fold above D 12.

## F1 scored 2026-12-25 04:51
Build 36.9 min (forecast 15-30: missed). Target 465 MB (under 2.5 GB). Largest process 13.0 GiB resident (forecast under
9 GB: missed, and above the task's 8 GB load limit for that step). The module imports. Target deleted, 7 GB free.

## F3 2026-12-25 04:51 D 46 at M 32, kf 13, kc 330, ks 504, qq/od, 5 threads
From the stored kc 220 state: Delta 1.8784994391 to 1e-10, |F| below 1e-40, at most 4 Newton steps, under 15 min, memory
under 2 GB.

## F3 scored 2026-12-25 05:01
Converged in 281 s (4 steps), |F| 4.2e-43, 1.1 GB. Delta 1.878499749493584, not 1.8784994391: missed by 3.1e-7. The
stored state differs from it by 9e-9 (kc 220). The task's value is the own-tail one (ECHO_LADDER.md section 3); this
solve holds the harmonics above 13 at zero.

## F4 2026-12-25 05:01 D 46 at M 48, kf 23, kc 330, ks 504, qq/od, 5 threads, start: F3 resampled, tail by rho
Delta 1.87849944 +- 2e-8 (within 2e-8 of the task's 1.8784994391 and of ladder_solutions.csv's kf 21 row
1.8784994413). 3 to 5 Newton steps, 15 to 40 min, under 4 GB, gain 1e29 to 1e32.

## F5 (written before the run): D 46, 48 points, 6 nodes (0.2 ... 0.7), kf 23, double-double Jacobian
Time 6 to 20 min, under 4 GB. Newton converges (|F| below 1e-30) in 4 to 8 steps; Delta 1.87849944 +- 2e-8 (guess). If the
double-double Jacobian is too coarse for the gain, steps will stop cutting |F| and the run goes to qq.

F4 score (05:0x UTC): no result. The 48-point start on nodes 0.3..0.7 gave |F| 1.3e6 and LU panics: the centre series
diverges at x = 0.3 on 48 points (block 0 residual 2e2 at kc 250, 3e5 at kc 420; res_harm.py). Fixed by a node at 0.2
(form_s.py regrid --x 0.2: PASS at 4.1e-25).
F5 first run: void, its start was built from the 5-node file by mistake (pilot/T46n6dd_wrongstart.log). Forecast F5 stands
for the rerun.
F5 score: missed. Double-double J step |dz| 17, every halving refused, exit 1 after 222 s (pilot/T46n6dd.log).

## F6 (written before the run): the F5 solve with --jac qq --res qd, stop at gain|F| <= 1e-12
One Jacobian 4 to 8 min; 15 to 40 min in all; under 5 GB; Delta 1.87849944 +- 2e-8; gain 1e29 to 1e32.

## F7 (t5's test, written while the F6 solve runs, before reading it): D 46, M 48, kf 23
If the 3.1e-7 miss is truncation, the F6 solve gives 1.8784994391 within 1e-9. A miss means stop and report to t5.
F6 score (05:38 UTC): missed. Not converged in 1450 s: |dz| 24, all 8 halvings refused, J 130 s, gain 2.4e15
(pilot/T46n6qq.log). F7 is still open: no new Delta came out.

## F8 (before the run): D 46, M 48, harmonics freed one at a time (stages.sh): kf 13, 15, ..., 23
Each stage converges, 4 to 10 min; 30 to 60 min in all. kf 13 gives 1.87849975 (+-2e-8 of the M 32 value); the
change per stage falls about 4x (3e-7 at kf 15); kf 23 meets F7.

## F9 (before the run, 2026-12-25 06:19 UTC): D 46, M 32, nodes 0.2..0.7, kc 330, ks 504, kf 13, 15, ..., 23 (stages.sh)
F8 failed at its first stage (kf 13 on M 48 did not converge). This tests t5's truncation hypothesis on M 32.
Forecast: each stage converges, 2-6 min; kf 13 repeats 1.878499749493584 to 1e-12; the changes per stage fall about
3x (about -2e-7 at kf 15) and kf 23 is 1.8784994391 within 1e-9. Miss if kf 23 is farther than 1e-9 from it.

## F8, F9 scored 06:26 UTC
F8 (M 48 staged release): wrong. kf 13 did not converge (|F| 6.8e-9 -> 1.5e-4, step 0.55 in p1 h13).
F9 (M 32 staged release with plain Newton): not scored; stopped in its first stage on t5's instruction.

## F10, written 06:26 UTC: ladder_reduce.py at M 32, D 46, kf 13..23, ks 500, tail tied by the state's quotients
Delta goes from 1.878499749 to 1.878499439 (t5's 1.87849943911 within 1e-8 by kf 15, within 1e-9 by kf 23).
Time: 20 min for the six stages (guess, no timing of this tool here yet).

## F10 scored 07:01 UTC
Delta by last free harmonic (13..23) minus t5's 1.87849943911: -1.57e-07 +1.07e-08 -1.12e-09 +5.98e-10 -1.38e-09 -3.96e-08.
Partly right: 17, 19, 21 are within 1.4e-9; 15 is 1.1e-8; 23 is -4.0e-8 (not as forecast). Time 34 min, not 20.

## F11, written 07:01 UTC: the same at M 48 (one stage per call, 60 min cap each), from the M 32 state with 21 free, same quotients
Delta at each of 13..19 is within 1e-9 of M 32's at the same stage; 23 stays within 1e-9 of 21. Time: 15 to 40 min per stage.
Controls at M 32, kf 17: --shift=0.01 comes back within 1e-9 (exit 0); --mutate=left fails (exit 1).

## F12, written 08:09 UTC: one stage at M 64, kf 17, kc 330, first node 0.2, ks 500, D 46
Same tie as M 48 kf 17 (from m48_h15.npz, --tail=15). Delta within 2e-9 of 1.878499468742. Time 40 min (cap 60).

## F13, written 08:09 UTC: at M 48 kf 21 and 23 stay within 1e-9 of kf 19 (the M 32 drop of -3.8e-8 at 23 is gone)

## F12 not run
t5 cancelled the M 64 stage before it started (dh610's M 48 solve gives 1.878499468592963 at D 46, 1.5e-10 from M 48 kf 17).

## F14, written 08:23 UTC: walk from D 46 to 40 at M 48, kf 17, kc 330, first node 0.2, ks 500, 4 threads
Every D solves; Delta(40) = 1.9635 +- 0.004 (guess from slopes of -0.0129 to -0.0150 per unit D). Time: 20 min per point,
step growing from 0.25 to 2 gives 7 to 9 points, so 3 h.

## F15, written 08:30 UTC: the shift control's miss (1.73e-9) comes from the tie, not the shift
The control rebuilds the tie from the M 32 kf 17 state, the reference's from the kf 15 state. The same command with
--shift=0 gives the shifted run's 1.8784994397227 within 1e-12. If it gives 1.8784994379895 the shift does not return.

## F13, F15 scored 08:39 UTC
F13 right: kf 19, 21, 23 at M 48 are within 2.7e-11.
F15 right: the unshifted run gives the shifted run's Delta within 0e+00. The 1.73e-9 was the tie.
F14's first try failed: plain Newton from the D 46 state at D 45.75 diverged. Restarted with --approach=held.

## Corrections, 08:41 UTC
F15: the 1e-5 shift run and the unshifted run differ by 3.2e-18 in Delta (not 0e+00).
The 0.01 shift: STOP after 3740 s at Delta 1.8768, no other solution found and no return (pilot/lr46/ctl.log). So the
restart is tested to 1e-5 only.
Delta(46) = 1.8784994688; spread 2.8e-10 over M 48 kf 15..23 and t5's kf 5 value, 2.0e-10 from kf 17 up.

## F14 scored
Wrong: the walk stopped at its first point. D 45.75 (h 0.25) and D 45.875 (h 0.125) failed at held iteration 0.

## F16, written 08:42 UTC: M 32, kf 13, held, D 45.75 from the D 46 state (kc 330, node 0.2, ks 500, own quotients)
Stored 32-point rows interpolated in 1/(D-2): 1.8817357581 (D 45, 46, 47, 50), 1.8817357766 (D 45, 46, 47).
Forecast: solved in under 10 held and Newton steps, under 10 min, Delta within 1e-6 of 1.881735758.

## Why the M 48 kf 17 walk failed (diag/lin.py, D 45.875)
Along the held step d the residual is not linear at any length: |F(z + 1e-5 d)| = 7.8e4 against |F(z)| = 4.4e-4, in the
horizon block's rows. The horizon series of 500 terms blows up under a small change along d.

## F16 scored 08:55 UTC
Wrong: D 45.75 and D 45.875 both failed at M 32, kf 13 (kc 330, node 0.2, ks 500). The held approach worked (2 steps);
the zero of s was not found. Leftover (diag/where.log, D 45.75): one direction (gain 1e13), s = 4.5e-15, unmoved by t;
|F| 8.0e-16 in p and 7.9e-16 in m at the 0.6 to 0.7 and 0.7 to horizon blocks, 1e-19 and less inward.

## F17, written 08:56 UTC: leave D 46 out (third_low_walk's point solver, M 32, kf 13, kc 330, ks 500, node 0.15)
Guess from D 45, 47, 50 in 1/(D-2): Delta 1.878499723865. The stored D 46 state has 1.8784994391072, so
the guess's miss should be -2.8e-7. Forecast: the solve gives 1.8784994391 within 1e-9, in under 10 Newton
steps and under 10 min on 4 threads.

F17 scored 09:09 UTC: WRONG. Not converged in 14 steps (729 s on 4 threads); Delta 1.878500973432542 at |F| 1.4e-7, miss 1.25e-6.

## F18, written 09:10 UTC: F17 again with one change, --kfreeze 23
Cause of F17: jump's kfreeze 13 zeroes p1's harmonics above 13 (diag/root.log: the stored D 46 state is a root to 1e-32 at
kfreeze 23 and none; at 13 its horizon p residual at harmonics 15..23 is its own p1 harmonics). From the stored state at
kf 13 the first step goes to Delta 1.878499749906 (pilot/self46). Forecast at kf 23: converges, Delta 1.8784994391 within
2e-8 (the held harmonics 25..31 are zero in the states; kf 23 on 32 points is less than 1e-7 from the 48-point value
1.878499468742), under 15 Newton steps and 20 min.
Added 09:11 UTC, on t5's order (pass within 1e-8, also kf none): the offset. The stored D 46 state has p1's
harmonics above 23 at exactly zero and is a root to 1e-32 at kf 23, so kf 23 should return its own Delta
1.878499439107150790, offset below 1e-12 (kc 330 against its 260 included). kf none frees 25..31, which the stored state
also satisfies (|F| 1e-32): the same Delta within 1e-9 of kf 23, with more steps or no convergence (weaker directions).

F18 scored 09:23 UTC: WRONG. kf 23 not converged in 14 steps (730 s on 4 threads); Delta 1.878499362079293, 7.7e-8 low, |F| 4.4e-7.

## F19, written 09:23 UTC: the same with --kfreeze none
Forecast: no convergence in 14 steps either (more weak directions than kf 23), about 15 min.

## F20, written 09:23 UTC: ladder_reduce at D 46 from the fitted guess (t5's fallback, run beside F19)
States D 45, 47, 50, deg 2, M 32, kf 9 then 13, tail 5, quotients of D 47 (ladder_start.py index), kc 260, ks 500, node
0.15, held approach, 1 thread. Forecast: both stages solve (s at its floor), Delta 1.8784994391 within 1e-8, under 20 min.

F19 scored 09:45 UTC: RIGHT (no convergence). kf none stopped by me after step 9 of 14: |F| 0.47 (37.8 at
step 5), Delta 1.878498639819, 8e-7 low (pilot/leave46_none).
F20 scored: RIGHT, but over time. Both stages solved (21 min on 1 thread, forecast under 20): kf 9 gives 1.878499439453,
kf 13 gives 1.878499438414, -6.9e-10 from the stored 1.878499439107 (pass within 1e-8).

## F21, written 09:45 UTC: the walk D 44.5 to 40 (fourth_low_walk.py, M 32, kf 9,13, kc 330, node 0.15, ks 500)
From the states D 45, 46 (stored), 47, 50. Forecast: every point solves; miss under 2e-8 at D 44.5 and under 5e-9 after;
about 6 min a point on 4 threads; D 40 reached with 5 to 7 points in under 50 min. Delta(40) = 1.962 +- 0.003.
F21 note 09:46 UTC: the walk's miss stop is shown to fire by --mutate=miss on the first point (expected: exit 2
there); the restart without it goes on from that point's state.
F21 control 09:49 UTC: --mutate=miss at D 44.5 gave exit 2 (walk32.log). Real miss -7.3e-9, 223 s, on 4 threads.
F22, written 10:05 UTC: D 42.75 on 48 points (kf 13, from the M32 own state, then its own quotients). Forecast: Delta within 1e-8 of 1.92365059934 + 3.0e-8 (the D46 M48-M32 difference was +3.0e-8), so 1.9236506294 +- 2e-8; about 25 min on 4 threads.

## F23, written 10:05 UTC: D 45 and 46 solved again as the walk's points are (own quotients, kf 13, kc 330), then 42.75
from 46, 45, 44.5, 43.75 (weights -1.5, +10.7, -14.7, +6.5). With my D 46 (-6.9e-10 from stored) the miss is
-2.0e-8 + 10.7 s, s = how far D 45 falls below the stored value; |miss| < 3e-9 needs s of 1.6 to 2.2e-9.
Forecast: s is near the D 46 figure, 7e-10, so the miss is about -1.3e-8 and the test FAILS.
F23 scored 10:24 UTC: RIGHT on the verdict at degree 3. D 45 fell 9.0e-10 (forecast 7e-10), D 46 7.1e-10; miss -1.07e-8.

## F24, written 10:24 UTC: degree 4, with D 47 solved the same way
Degree 2 misses by +3.9e-7 and degree 3 by -1.1e-8, so degree 3's own truncation error is about 1e-8 and degree 4's about
3e-10. Forecast: the miss at 42.75 from own 47, 46, 45, 44.5, 43.75 is under 1.5e-9 in size (D 47 taken 7 to 9e-10
under its stored value). About 10 min on 1 thread.
F24 scored 10:32 UTC: RIGHT. Degree 4 from own points misses by -1.28e-10 (D 47 fell 5.0e-10).

## F25, written 10:32 UTC: the walk again from own points only, degree 4, D 41.75, 40.75, 40
Forecast: every point solves, miss under 1e-9 each; the control --mutate=miss on the first exits 2.
Delta(40) = 1.96791 +- 0.0001.
F22 first pass 10:33 UTC: 1.92365063513 on 48 points, +3.58e-8 over 32: inside the forecast 1.9236506294 +- 2e-8.
F22 scored 10:40 UTC: RIGHT on the value (1.92365063513, +3.58e-8); the time was 34 min, forecast 25.

## F26, written 10:40 UTC: D 42.75 on 48 points with --top=33 (harmonics 25 to 33 tied too)
Zeroing all above 13 moved Delta by +3.1e-7 at D 46, where h15/h1 is 2.6e-4. Here h25/h1 is about 2.8e-6. Forecast:
Delta falls by 3e-9 (between 3e-10 and 1e-8), so below 3.6e-8 and the grid stays the larger term. About 30 min on 3 threads.

## F27, written 10:47 UTC: new-rule driver (degree 4, stop over 3e-9) from D 41.75 to 40
D 41.75 (old driver, same degree-4 guess): miss +9.9e-10, passes the new rule. Forecast: D 40.75 and 40 miss under 3e-9 each,
the --mutate=miss first run exits 2, about 8 min a point on 2 threads.
F27 control 10:57 UTC: D 40.75 miss +4.0e-10 (passes), --mutate=miss exit 2; 574 s on 2 threads beside the 3-thread solve.
F25, F27 scored 11:06 UTC: RIGHT. D 41.75, 40.75, 40 missed by +9.9e-10, +4.0e-10, +7.5e-10; Delta(40) 1.96786061707 (forecast 1.96791 +- 1e-4); both --mutate=miss runs exit 2; 570 s a point on 2 threads.
F26 scored 11:10 UTC: WRONG in size. Delta(42.75) fell by 7.8e-11, under the forecast's range 3e-10 to 1e-8;
sign right; 30 min, as forecast.

## F28, written 12:12 UTC, before any solve at D 32 or 30: Delta of the fourth solution there
The 32-point walk carried by polynomials in 1/(D-2) (diag/forecast30.log): D 32 2.1425796 +- 6e-7, D 30 2.201958 +- 2e-6
(the spread of four point sets). The 32-point grid error grows about 20 times per 5 units of D (-1.3e-8 at 40, -2.8e-7 at
35), so on 48 points: Delta(32) = 2.142579 +- 3e-6 and Delta(30) = 2.20195 +- 2e-5.
Cut at 23 moved to 33, 48 points: D 35 under 1e-9 (7.8e-11 at 42.75), D 30 about 1e-8. RT on 48 points against Gundlach on
48 at D 30: apart by the cut, about 1e-8, so over the 1e-10 bar unless p1's cut is raised.
F28 part, 12:25 UTC: the cut at D 35 moves Delta by +1.9e-10 (48 points, top33 - top23): under 1e-9, RIGHT.
F28 score, 13:15 UTC: the walk's 32-point D 32 2.1425797657 and D 30 2.2019588167 (forecast 2.1425796 +- 6e-7 and 2.201958 +- 2e-6): RIGHT.
F28 score, 13:21 UTC: 48 points: D 32 2.1425797118 (forecast 2.142579 +- 3e-6) and D 30 2.2019596316 (forecast 2.20195 +- 2e-5): RIGHT.
F28 score, 13:33 UTC: the cut at D 30 moves Delta by +1.3e-9 (forecast about 1e-8): WRONG, 8 times smaller.

## F29, written 13:35 UTC, before the first RT solve from RT's own states
Delta (diag/forecast_rt.log, spread of three point sets): D 29 2.234987 +- 3e-6, D 27 2.30909 +- 2e-5,
D 25 2.39634 +- 1e-4, D 22 2.5609 +- 5e-4, D 20 2.7023 +- 1.5e-3.
The smallest singular value rose from 4.8e-19 (D 35) to 6.2e-17 (D 30), a factor 130 per 5 units of D. So none is below
1e-14 near D 24, and the first D where nothing left out moves Delta above 1e-10 lies between D 25 and D 20 if the solve
converges with cuts that low (at D 35 the stage at 1e-8 did not). Time: 15 min a D on 3 threads.

## F30, written 13:50 UTC, after the first Newton step at D 28 only
RT seed predicted from RT's states at D 35, 32, 30: Delta 2.270470 (rt/D28.log, step 0). The Gundlach points give 2.270591 +- 2e-5
(diag/forecast_rt.py 28). If the RT equations fix Delta, the solve moves it by +1.2e-4 to the Gundlach value. If the left-out
directions fix it, it stays near the seed.

## F31, written 13:58 UTC, before D 29.75 from the RT states at 35, 32, 30
D 29 and D 28 did not converge (rt/D29_cut1e-2.log, rt/D28_step2.log: |F| 0.78 and 0.26, line search to 1e-4). A quadratic
predictor's error falls about 6x from a step of 1 to 0.25. Forecast: |F| at step 0 near 0.1, converged in 10 steps or fewer
(odds 50%). Gundlach polynomial: Delta(29.75) from diag/forecast_rt.py.
F31 scored 14:12 UTC: |F| at step 0 4.1e-2 (forecast near 0.1, RIGHT); converged to the noise, |F| 1.0e-9, in 17 steps
(forecast 10 or fewer, WRONG). Its Delta 2.2099799119 is 1.06e-5 below the Gundlach polynomial.
F30 scored: D 28 did not converge, so no test. F29 so far: no D with fewer left out (93 to 96 at D 30 to 35), WRONG to D 29.75.

## F32, written 14:13 UTC, before the quad-double cut table at D 30, 48 points (t5's step 1)
Cuts 1e-4 down to 1e-40 by 1e4, from rt/D30_s.rts. A step takes about 6 min (double-double: 45 s on 3 threads).
Delta starts at 2.2019596316 (the 23-harmonic seed) and, if the low directions are fixed by the equations, moves toward the
33-harmonic value 2.2019596329 (+1.3e-9) as the cut falls (odds 40%).
F32 scored 15:27 UTC: a step is 196 s (forecast 6 min). Cut 1e-4 converged (81 left out, Delta 2.201959631565557);
cut 1e-8 diverged (|F| 9e-4, Delta down 2.3e-7 at step 11), so Delta did not move to the 33-harmonic value: WRONG so far.

## F33, written 15:27 UTC, before cuts 1e-5, 1e-6, 1e-7 from rt/D30_q_1e-4.rts (quad, 48 points)
1e-5 and 1e-6 converge with Delta within 1e-10 of 2.2019596315656 (odds 60%). 1e-7 drifts as 1e-8 did (odds 50%).

## F34, written 15:33 UTC, before t5's deeper cut table with main's rtshoot (7634b66b0) at D 30, 48 points
From rt/D30_q_1e-4.rts, cuts 1e-4,1e-6,1e-8,1e-10,1e-14,1e-18, quad, plan_tol 1e-42, 5 threads. A step takes about
3 min; through 1e-10 (or failed) in 60 min. Cut 1e-4 stays at |F| near 1e-12, not below 1e-20, because the left-out
directions keep the seed's residual. 1e-6 converges (odds 60%); 1e-8 or 1e-10 fails (odds 60%).

F33 score (15:34 UTC): not scored. The run was stopped before any result, when t5 gave the method of F34.

F34 score (16:00 UTC): the time held (1e-6 failed 14 min in). Cut 1e-4 stayed at |F| 2.6e-12, as forecast.
1e-6 did not converge (forecast: it would, 60%). So the failure came one cut earlier than I expected.

## F35, written 16:01 UTC, before t5's solve at D 30, 48 points, nodes to 0.8, --ks=220, quad
From rt/D30_m_s.rts, cuts 1e-4,1e-6,1e-8,1e-10,1e-14,1e-18, no lowering unless |F| < 1e-20, 30 min cap. Cut 1e-4
ends "done" with |F| between 1e-13 and 1e-11, not below 1e-20, so the run stops there (odds 85%): the residual is in
the top harmonics of d4(0), which is M truncation. About 6 min.

## F36, written 16:19 UTC, before one quad Jacobian at D 30, 64 points, nodes to 0.8, --ks=220
rt/D30_64.rts (the 48-point state padded), --iter=0 --cut=1e-30, 5 threads. Step 0 prints after 9 to 14 min
(5 min at 48 points, times (64/48)^2 to ^3), peak memory under 2 GB.

F36 score (16:30 UTC): held. Step 0 at 609 s, peak memory 1.77 GB.

F35 score (16:30 UTC): held. The 1e-4 stage ended done at |F| 2.6e-12, so the run stopped there.

## F37, written 16:46 UTC, before the 64-point form-S solve at D 30 with the center and Delta columns in quad
m64b.sh 30: from top33/D30.npz, --M=64 --kf=13 --top=33 --ks=500 --kc=330, 5 threads. Solved in 30 to 75 min.
|F| below 1e-25, the largest weak gain above 1e20. Delta within 3e-9 of 2.2019596328809 (the 48-point error at D 30).

F37 score (17:17): missed. Gains held (8e+20), but D 30 at 64 points stopped: the step-cutting rule gave up at |F| 2.5e-18.
F38 (17:17 UTC): noise/full.py (14 Newton steps, no cut) on D 30, M 64: |F| below 1e-28 within 10 steps (p 0.6);
about 25 min.

F38 (17:18 UTC), written for t5 before any new step, from noise/stall_64.log (the same Newton, full steps): after one full
step |F| 4.5e-17 (horizon row 99), Delta 2.2019595479 to 1e-10 (the 14 weak components stay held). Steps 2 and 3 give
2.2e-17 and 3e-18: falls of 2.1 and 7, under t5's rule of 10 per step. full.py stopped before its first step; no rerun.

F39 (17:27 UTC): m80.sh 30 xl80 500 run80 (64 points, last node 0.8, one change from m64b: the node). Before the run: the first
held step takes |F| from about 1e-6 to about 1e-12; after the 14 weak directions are held, |F| falls 10 times or more per full
step to below 1e-25 within 4 steps; Delta 2.20195963 +- 5e-9 at the end (48 points: 2.2019596328809). About 20 min.
Stop if |F| does not fall 10 times per step over 3 steps.
F39 score (17:55 UTC, run80/D30.log): converged, no stall: |F| 3.0e-33, quadratic steps. Held it 0 left |F| 2.0e-5, not 1e-12.
Delta 2.2019596422055, outside the forecast band by 7e-9. 26 min against 20. run80/D30.log.

F40 (18:27 UTC): m48x.sh 30 xl48 500 run48x (48 points, last node 0.8; one solve, asked by t5). Forecast: Delta within 1e-9 of the
node-0.7 value 2.2019596328809, so 64 - 48 is the grid and not the node. |F| below 1e-28. About 15 min.

F40 score (18:37 UTC, run48x/D30.log): missed. Delta 2.2019596422023987553, 9.3e-9 from the node-0.7 value and 3.1e-12 below the
64-point one. |F| 2.6e-33, 9 min against 15. On 48 points the horizon rows do not move from ks 500 to 1200 at node 0.7 (4e-32)
or at node 0.8 (0), so the node-0.7 row's 9.3e-9 is a grid error that depends on the last node.

F41 (18:38 UTC): walk64.sh 24 (64 points, last node 0.8, D 28, 26, 24; --floor=3e-4 --up=1 --down=1, so h stays 2). Forecast:
Delta 2.27060 +- 5e-5 at D 28, 2.35089 +- 3e-4 at D 26, 2.4462 +- 1e-3 at D 24 (cubic in 1/(D-2) through D 30, 32, 35, 40);
tail below 1e-6 at D 24; ks check exit 0 at each D; 30-45 min a D, at most 2.5 h in all.

F42 (19:49): sixth_grid.py (TOP 47) at D 28 on 48 points, from the guess through D 30, 32, 35, 40 (miss about 6e-6). 10 to 25 min on
3 threads. Delta within 2e-11 of the 64-point 2.270590708031247. --mutate=ties (2 threads, beside it) moves Delta by over 1e-12.

F42 score (20:12): missed. top47s ended NOT SOLVED after 200 outer steps, 1397 s: |s| stayed at 1.3e-20, Delta 2.270647669921
(5.7e-5 from the 64-point value). The ties control stalled the same way.
F43 (20:12): sixth_grid.py with its own --top=23 at D 28, 48 points (the one more try t5 asked for). Fails the same way (p 0.85):
|s| floors above 1e-25 and Delta stays over 1e-6 from 2.2705907080. About 25 min on 3 threads.

F44 (20:13): walk48.sh top47w 26 2 2 (48 points, last node 0.8, p1 to 47, held solver), D 28 to 26 on 2 threads.
Delta 2.35086 +- 1e-4 (cubic through D 28, 30, 32, 35: 2.3508634), tail 1e-6 to 1e-5, horizon check exit 0, 20 to 50 min.

F43 score (20:21): held. --top=23 stalled the same way: |s| 1.3e-20 over 44 outer steps, Delta 2.2706476785
(5.7e-5 off). Ended by hand at 493 s.
F44 ran on 2 threads for 8 min (top47w_2threads, held it 0: 209 s), then restarted on 5 threads: 15 to 35 min.

F44 score (20:53): held. D 26: Delta 2.3508575526 (forecast 2.35086), tail 7.7e-7, horizon check 0.0, 32 min on 5 threads.
F45 (20:55): walk48.sh top47w 20 2 5, D 24, 22, 20 from 26. Delta(24) 2.44605 +- 1e-4, Delta(22) 2.5609 +- 5e-4,
Delta(20) 2.702 +- 2e-3 (cubics in 1/(D-2)). Tail 2e-6, 6e-6, 2e-5. 30 to 45 min each, all three solved.

F45 score (23:10): missed. D 22 passed the walk but its center series had not converged (4.2e-7 from 330 to 420 terms);
D 20 and D 21 broke for the same reason (|F| 1e7 and 13 at the start). D 24 and 22 were inside 1e-4 and 5e-4.
F46: D 24 again with the first node at 0.1 (./check64.sh 24 n10 5 top47n 330 48). Delta moves from 2.4460494387921 by
under 1e-9 (the old node's series was off by 1e-18). 10 to 25 min.

F46 score (23:27): missed. Delta(24) 2.4460493676071 with the first node at 0.1, 7.1e-8 under the old value (forecast
under 1e-9). 1011 s. Delta's error by the gain fell from 2.9e-12 to 4.1e-19.
F47 (23:31): ./walk48n.sh 20 2 5 (48 points, first node 0.1): D 22 and 20 from 24. Delta(22) 2.5608353 +- 2e-6,
Delta(20) 2.7021 +- 5e-4. Miss of the D 22 guess under 3e-5. Center check passes at both. 15 to 30 min each.
F48 (23:32): check64.sh 24 top47n 5 top63n 330 64 (D 24 on 64 points, first node 0.1), after the walk to D 20:
|Delta64 - Delta48| under 1e-9 (D 30: 3e-12; tail 2.0e-7 there, 1.7e-6 at D 24). 30 to 60 min.
F49 (23:32): check64.sh 28 n10 5 top63n 330 64 (D 28 on 64 points, first node 0.1): Delta moves by 1e-8 to 1e-6 from
2.270590708031 (center rows moved 9.2e-18 there; D 24 moved 7e-8 for 1.2e-18). 20 to 40 min.
F47 score at D 22 (23:56): Delta 2.5608355166222, inside the forecast; miss -1.4e-5 (under 3e-5); 1559 s.
F48 score (01:29): missed by far. Delta64 - Delta48 = -8.4e-8 at D 24. 3630 s.
F50 (01:36): the two solves did not share the held law: top47n/D24 took its quotients from the node-0.15 state (r11/r9 over
r9/r7 1.03678), the 64-point solve from top47n/D24 (1.03939). D 24 on 48 points on its own quotients
(./check64.sh 24 top47n 5 own48 330 48): Delta moves by -8e-8 +- 4e-8, to within 2e-8 of the 64-point value. 17 min.
F50 score (01:52): right. D 24 on 48 points on its own quotients is 2.4460492834875, -8.41e-8 (forecast -8e-8 +- 4e-8),
3.8e-12 from the 64-point value. 1315 s. It is 1.5e-7 below the series value t5 gave: own quotients do not reach it.
