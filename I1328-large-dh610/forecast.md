# Forecasts of #1328 (written before the runs)

## (b) singular values, 2026-12-24 23:21 UTC, copied from reading.md at 23:45, before any run
log10 of the smallest singular value, M 32, all harmonics: D 20 -15, D 30 -19, D 40 -21, D 60 -23, D 100 -20, D 200 -8,
each +-3. Falsified if it still falls by 1.1 digits per unit of D past D 40. Harmonics to 10 of M 32: no worse than
1e-15 at any D, 1e-7 or better at D 100. The weak direction is a harmonic among the top ones kept, at the centre, in s4/d4.
Time: 2 min per state in quad-double at M 32 (2017 unknowns), 40 min for the table.

### Score of (b), 2026-12-25 00:20 UTC (log/sig1.log)
Shape right, size wrong. M 32: D 20 1.6e-22, D 30 5.6e-25, D 40 4.5e-27, D 100 4.8e-25; forecast -15, -19, -21, -20 (+-3), so
the curve levels off after D 40 and does not fall at 1.1 digits per unit of D (it would give 1e-77 at D 100), but it lies 4 to 7
digits below twice the flat factor. The weak direction is as forecast: d4 at the centre, harmonics 13.5 to 14.5.

## (c) the cure: Newton in the harmonics up to H only, products on all M points. 2026-12-25 00:21 UTC, before any run
Pilot at D 30.07, double-double, M 32, from the mapped state d30n_M32 (last node 0.9) that all harmonics refuse.
- H 5 and 8: Newton reaches |F| 1e-27 or less in at most 6 steps. H 10: the same, probability 0.6. H 12: 0.4.
- Delta against delta_all.csv, the error the square of the first harmonic left out: 1e-8 at H 5, 1e-12 at H 8, 1e-15 at H 10.
- The constraint falls about tenfold per harmonic: 1e-5 at H 5, 1e-8 at H 8, 1e-10 at H 10.
- D 100.12 (last node 0.9): the same, one digit better.
- Time: 1 min per Newton step at H 10, 2 threads.
Falsified if H 8 is refused at D 30, or if its Delta is off by more than 1e-10.

### Score of (b) and of (c) cure 1 (2026-12-25 00:34 UTC)

(b) log/sig1.log, dd inverse iteration, M 32, last node 0.9: 1.6e-22 (D 20), 5.6e-25 (D 30), 4.5e-27 (D 40), 4.8e-25 (D 100).
It levels off after D 40, as forecast, 4 to 7 digits lower than forecast. Miss in size, hit in shape.
At D 100 the reading is at the noise of dd (1e-32 times norm1 2.5e7), so it is an upper bound there until a qd run.
(c) cure 1 (harmonics up to H only): FAILED at D 30.07. H 5: start |F| 4.6e-7, H 8: 1.3e-10, both refused at the first step.
Cause, from the numbers: the residual of the truncated state (the products' harmonics that feed back from above H) divided
by sigma(H) is 1.3e-10 / 4.5e-19 = 3e8 at H 8 and 1e6 at H 5. The projected system has no root near the solution.
The same ratio at H = 16 is (4e-11 mapped start) / 5.6e-25. So cutting harmonics cannot cure it: the waves lose more than the
harmonics gain (at D 30 the solution loses 1.3 digits per harmonic, sigma about 1.5 or more).

## (c) cure 2, forecast written 2026-12-25 00:34 UTC, before the code ran: Newton without the weak directions (t5's idea 3)

Each step solves min |J dz + F| over dz orthogonal to the right singular vectors with sigma < cut, in dd. The parts of F along
their left vectors stay as a residual. The weak directions are fixed by a rule instead: the least centre tail (weights 10^h).
Reason: a direction with sigma 1e-20 changes no equation by more than 1e-20, so the solution does not need it to 1e-12.
Forecast at D 30.07, M 32, cut 1e-8: 30 to 60 weak directions; the strong residual falls below 1e-20 in at most 8 steps;
the weak residual stays below 1e-10; Delta within 1e-12, also from a start perturbed by 1e-6. At D 100, same with Delta to 1e-12.
Lowering the cut to 1e-14 lowers the weak residual, and at some cut the steps blow up (no discrete root).
Falsified if the strong residual stalls above 1e-15, or Delta is off by more than 1e-10 at D 30.

Added 2026-12-25 00:35 UTC, still before any run, the three checks t5 asks for:
1. Cuts 1e-6, 1e-8, 1e-10, 1e-12 at D 30.07, M 32: Delta's spread over the cuts at most 1e-12, beside its difference from
   delta_all.csv, also at most 1e-12.
2. The constraint falls with the cut (by 10 or more from cut 1e-6 to 1e-12) and with M (by 100 or more from M 16 to 24, by 10 or
   more from 24 to 32), and is below 1e-8 at M 32. A constraint above 1e-4 means a false root.
3. Planted, D 10 and D 20.04, M 32, starts perturbed by 1e-6 in every unknown: the cut solve returns the full solve's Delta to
   1e-15 at D 10 and 1e-12 at D 20. The control (mu, a strong direction, left out as well) must miss it by more than 1e-8.

2026-12-25 00:37 UTC, rules changed by t5 (Nathan): cap 2026-12-25 19:15 UTC; the stop after two failures is lifted; each cure needs a reason, a
forecast and a pilot at D 30, then one line to t5 and a commit. t5's list after cure 2: constraint rows; LM in qd; fewer
harmonics at the centre; ingoing data where strong; better start (qd map or continuation); global collocation.

Evidence found after that forecast, before any run (00:38 UTC): our form S has the same ladder of weak directions (notes/LARGE_D_WALL.md,
"The weak directions": sigma ~ e^(-0.7k) in the odd harmonic k, 1e-24 at D 35, waves leaving the center). hp cured it from D 35
on by holding the center's harmonics above k 13 (h 6 of RT's omega_4) at zero and dropping as many matching rows; Delta moved by 5e-15.
So "form S has no such loss" is wrong, and cure 2 is the same cure with the directions taken from J instead of by hand.

### Cure 2, first runs at D 10 (00:45 UTC): the cut must start high and come down

Planted D 10 at cut 1e-8 from the start: from a change of 1e-12 (flat in the harmonics, |F| 7e-10) the least-tail rule moves the
weak part by 1e-4 and stalls the solve; from 1e-9 and 1e-7 the strong steps themselves are too long (|dz| 1e-2, 1e1). Two causes:
the rule is wrong (the weak directions carry true values of size 1e-4), and the basin of the directions kept shrinks like sigma^2.
Change, with that reason: the weak part keeps the start's values (--tail=0), and the cut comes down in stages from 1e-2, each stage
starting from a state whose strong residual is zero. Forecast: D 10 returns from 1e-9 changes to all of its digits.

### Cure 2, second form, score at D 10 and forecast for the pilot at D 30.07 (01:01 UTC)

D 10 from changes of 1e-9 (log/cut_s1e-9.log, 7 stages, 440 s): Delta 2.52107891956194448317050566, every digit of the full solve; the
stages' Delta differ from it by 1.4e-10 (cut 1e-3), 1.5e-12 (1e-6), 1.8e-16 (1e-8). Forecast met.
D 30.07, M 32, from the mapped state, dd, cuts 1e-2 to 1e-16, one per decade: each stage ends in at most 4 steps; Delta comes within 1e-12
of delta_all.csv by cut 1e-12; 60 weak directions at cut 1e-8. Time 1 to 1.5 h at 4 threads. Failure: a stage's strong residual
does not fall, or Delta keeps moving by more than 1e-12 between the last three cuts.

### Cure 2, pilot at D 30.07: score (01:14 UTC)

SOLVED in dd (log/cut_d30.log, 8 min): |F| 8.0e-29 where plain Newton refuses its first step; constraint 1.3e-16; Delta 1.964267876259437528,
2.3e-13 from delta_all.csv's 1.964267876259667620. From cut 1e-8 to 1e-16 Delta does not move in 27 digits. 65 weak directions at cut
1e-2, 33 at 1e-8, then a gap to 32 (M of them: the center's omega_4, every harmonic) at 3e-12 and below. Those 32 still carry
the mapped start's values. Forecast met on size and steps (2 to 3 per stage), 33 directions at 1e-8 against 60.
Next: the same from there in quad-double down to no direction left out. Forecast: every stage solves, Delta moves by less than 1e-12,
the last |F| below 1e-45; at some cut under 1e-20 the steps may grow (aliasing over sigma).

Quad-double continuation at D 30.07, first try (01:20 UTC): stopped at cut 1e-17. The step 3.0e-13 along a direction of sigma 1.2e-16 is
right, but its second-order part (about 1e-25) is larger than |F| = 8e-29, so the test "|F| falls" refuses it. Change, with that
reason: judge a step by the next step of the same Jacobian (Deuflhard's natural test, made for this case in multiple shooting).
Forecast: D 30.07 goes on to cut 1e-20 at least. D 10 comes back from changes of 1e-7 to all its digits; with mu left out it misses.

### Cure 2 at D 30.07 in quad-double: score (01:37 UTC, log/cut_d30q.log)

Cuts 1e-17 to 1e-27 each solved from one Jacobian (about 60 s), |F| 1.4e-36, Delta within 1e-17 of delta_all.csv from cut 1e-21 on. Forecast
met, and the tie to aliasing did not show down to 1e-27.
Forecast for the next: D 40.02 and D 100.12, M 32: the same course, Delta within 1e-14, constraint below 1e-14, 12 + 10 min each.
D 30 from a start changed by 1e-6 flat in the harmonics: the same Delta to 1e-14; the first stage is the risk (the top harmonics of
the change are multiplied by 1e3 in |F|). M 24: Delta within 1e-13, constraint 1e-13.

### D 30.07 full solve (01:40 UTC, log/cut_d30q.log): no direction left out

The cut went below the smallest singular value (1.3e-30 at the solution, 5.6e-25 at the mapped start): the whole system is solved, |F| 4.9e-49,
constraint 8.0e-19, top quarter of the harmonics 7.7e-14 (mapped start 3.6e-10), Delta 1.96426787625966762771795987.
Forecast for the smallest singular value at the solution: D 40.02: 1e-33 (between 1e-35 and 1e-31); D 100.12: 1e-29 (1e-32 to 1e-26), M 32.
Control, asked by t5: the same Newton with nothing left out (--cut=1e-40) from the same starts must fail.

### Planted D 20.04 from changes of 1e-7: score of the double-double half (01:47 UTC, log/cut_p20.log)

All stages done, 260 s. 14 directions below 1e-16 keep the changes put on them, and Delta is 1.3e-10 low, constraint 1.2e-9 (true: 3.9e-16).
So the values of the weak directions matter at first order times about 1e-3, and the constraint shows it. Forecast for the quad-double half down to
1e-25 (nothing left out): Delta 2.11114029261447952597607533 of the unchanged state to 24 digits or more.

### D 40.02 from the mapped start: score, double-double half (02:01 UTC, log/cut_d40_dd.log)

Solved in 84 s, one Jacobian a stage: Delta 1.888451664490615, delta_all.csv 1.888451664490614 (its err 2e-15), constraint 7.0e-16 (mapped 1.5e-15).
Quad-double stages 1e-15 to 1e-29 move Delta by less than 1.1e-15. The smallest singular value reads 3.6e-38 (my forecast 1e-33 was too high).

### Walking without a mapped start: forecast

A start at another D from solved states: Lagrange's polynomial in 1/D for sqrt(D) x fields and mu. On states in hand (scratch/pred.py) D 20.04
and 30.07 predict D 40.02 to 1.7e-3 and D 20, 30, 40 predict D 100 to 2.3e-3, against 0.04 and 0.6 in D.
Pilot: D 36 from D 20.04 and 30.07, double-double. The first stages must damp (a start 1e-3 off); Delta within 1e-8 of the interpolated
value of delta_all.csv after double-double, since the weak directions keep the start's errors (1e-3 x 1e-3 and less); constraint about 1e-7.
Then quad-double stages determine them. Fails if stage 1e-2 or 1e-3 does not end.

### t5's three checks at D 40.02 (forecast, 02:18 UTC)

1. Residual on the left-out directions (dirs_d40.csv, columns residual, missing_step, missing_Delta; cut 1e-31): the residual is the aliasing
   left at M 32, 1e-33 to 1e-37; the step it asks for, residual / sigma, up to 1; times dDelta (1e-13 to 1e-15 for these harmonics): below 1e-13.
2. --mutate=coef (T_3's coefficient off by 1e-3) at the same cuts: Delta off by 1e-4 to 1e-2 and constraint 1e-4 to 1e-2. If the constraint
   stays below 1e-12 the cut hides an error.
3. M 48 from its mapped start: sigma_min falls (harmonics to 24, more focusing), and MORE directions lie below 1e-31, not fewer; what falls is the
   residual along them. Delta within 1e-15 of M 32's, constraint below 1e-17. About 3.4 times the time per Jacobian (80 s dd, 200 s qd).

### D 36 from D 20.04 and 30.07: score (02:24 UTC, log/cut_w36_dd.log): failed at stage 1e-9

Stages 1e-2 to 1e-8 ended, Delta 1.8947 (off by 4e-4), constraint 1.4e-5; at 1e-9 the damping took over. Cause (reading): the start is 6e-3
off, a direction left out keeps an error e, and its products (e^2) stand in |F|; a direction of singular value s can take that up only while
e^2 < s. With e 1e-3 to 1e-4 that ends near 1e-7 to 1e-8, as seen. So the start must be better than about 1e-5, which asks for more and
closer states, not another cut.

### The walk with RT's own states only (job 12, forecast 02:32 UTC)

From D 4, 6, 10 (RT's own, no mapped state) to 12, 14, 16.78, 20.04, 23.83, 28.06, 33.09, 40.02: cubic in 1/D from the last four, each solved down to
1e-29. Expected start errors: 1e-2 at D 12 (the risk), 1e-3 at 14, then falling below 1e-4. 8 min a point, 1.1 h. Delta within 1e-13 of delta_all.csv,
constraint below 1e-14. It fails if a stage does not end; then closer points.

### M 48 at D 40.02, double-double from the mapped start hs/d40_M48 (03:03 UTC, log/cut_d40M48_dd.log): poor

|F| of that start is 1.6e-8 (its map is an older one; the M 32 map has 5e-14). It ends at Delta 1.888451664489, 1.7e-12 low, constraint 1.2e-13.
Next (job 12): start M 48 from the solved M 32 state with zeros in harmonics 17 to 24. Forecast: Delta within 1e-14, constraint below 1e-17.

### The walk from D 4, 6, 10: first jump failed (03:04 UTC, log/cut_own_12_dd.log)

D 12 from a parabola in 1/D through D 4, 6, 10 starts 5e-2 off (Delta 0.03 high), 5 times my forecast, and stops at stage 1e-8: same cause as D 36 (e^2 > s).
Next (job 13): up to D 14 RT's plain Newton with everything in, which works there (singular values 1e-7 at D 6, 1e-10 at 10), in steps of D
from 0.06 with the last four states; then the cut method from those. Forecast: 15 steps, 10 min, Delta within 1e-13 of the table at D 12 and 14.

### D 100 from the mapped start, double-double: score (03:08 UTC, log/cut_d100_dd.log)

Solved, 214 s: Delta 1.74502648443282311963, delta_all.csv ...8231125426: 7.1e-18 (forecast 1e-14). Constraint 5.9e-20. The smallest singular value
is 4e-46 (forecast 1e-29, wrong): 32 directions lie below 1e-30, all of d4 at the center, then none up to 8e-16. d4(0) of harmonic 0.5 is about 1 there
and moves Delta by 4 per unit, so in double-double it is the start's own value. The double-double residual (1e-33) over 1e-46 says nothing, so
the estimate needs quad-double (job 15, stages 1e-31, 1e-34, 1e-38). Forecast: Delta unchanged to 1e-16, estimate below 1e-12.

## 2026-12-25 03:49 walk2 from 17.63 to 40.02
D 20.04 from the last five states failed: its stage 1e-12 ended on a false root (constraint 1.5e-7 after 5e-13, top harmonics 1e-5).
Leave-one-out at 15.5 and 17.63 (scratch/pred2.py): predictor off by 1e-5 with 5 states over a step of 2.1; step errors go as the step.
Forecast: 18.44 (step 0.8, 6 states) solved, start off by about 1e-6; then every table D to 40.02 with at most three middle points; 8 min a point,
about 2 h. Constraint below 1e-14 at each. Fails if the middle points do not help.

## 2026-12-25 04:05 the last node before the light cone, against the weak directions
Smallest singular value, qd, M 32 (log/job_17.log), last node .9 / .8 / .7 / .6 / .5: D 30 7e-30 / 1e-24 / 1e-21 / 8e-19 / 1e-15; D 40 9e-37 / 2e-29 /
2e-25 / 2e-22 / 2e-17; D 100 (.96: 4e-46) 9e-40 / 2e-31 / 8e-24 / 5e-19 / 6e-15 (light-cone series not resolved at .5: 0.2, at .6: 4e-9, orders 80).
The 1-norm of J grows as sigma does (D 100: 2e7, 2e13, 3e19, 2e26, 2e33): what sigma gains, the cone data's columns lose.
Test (job 18): the start at D 20.04 that ended on the false root, on nodes to .7, .6, .5. Forecast: solved at .7 and .6 with fewer stages,
constraint 1e-16; no better than before at .5, where the cone's columns are 1e8 and more.
Scored 2026-12-25 04:28: refuted. On nodes to .7 the start's |F| is 9e-2 (8.8e-5 on nodes to .9), its stages go to the false root as early as
cut 1e-2 (constraint 3.3e-7, top harmonics 1e-5) and stop at 1e-12 (log/cut_L7_20_dd.log). The cone's data grow by the same factor over the
longer panel, so an error of the start does too. The smallest singular value alone does not measure how good a start must be. .6 and .5 not run.

## 2026-12-25 05:22 the walk in D^-1/2 instead of 1/D
D 25.83 from six states failed at stage 1e-17: its start was 4.2e-6 off in Delta (the weak directions carry the predictor's error), and eight steps
of 1e-6 along them did not end; constraint 1e-13. On the solved states (scratch/pred3.py) the predictor in D^-1/2 for sqrt(D) x fields misses D 23.83
by 5.7e-8 from six states and 3.4e-9 from eight, against 6.9e-7 and 1.3e-7 in 1/D. The variable is chosen on RT's own states only.
Forecast: with eight states every table D to 49.4 (ratio 1.08) solved without a middle point, two dd stages and one step a qd stage, 6 min a point.
Scored for D 25.83 and 28.06 (05:43 UTC): solved, Delta 2.4e-19 and 3e-18 off, 9 to 10 min each (forecast 6: a stage takes two Jacobians, not one).
## 2026-12-25 05:45 the walk from 49.4 to 100 (job 23)
Same settings, the light cone's last node at .9 as in the walk's own states. Smallest singular value at D 100: 1e-39 (sig, mapped start). Every
point solved, at most one middle point; Delta within 1e-14, constraint below 1e-15; at D 100 nothing left out by cut 1e-44. 10 to 12 min a point, 1.8 h.
Fails if qd's floor (1e-62) x 1e39 = 1e-23 is not what stops it.
Scored 2026-12-25 06:27 UTC: 30.46 and 33.09 solved without a middle point, 35.83 failed at stage 1e-22 (start 5e-9 off, steps 1e-9 that do not shrink).
From the states in hand (scratch/pred4.py) the predictor's miss at 33.09 falls on with more states: 8 1.0e-9, 10 6.8e-11, 12 1.2e-11, 14 2.0e-12.
Job 23 changed before it ran: 16 states (from D 10 on), ratio of steps 1.03 to 1.09, stages three to six decades apart. Forecast: every point to 100
solved with at most two middle points, 8 min a point, 2.2 h; the start's miss below 1e-11 throughout.
## 2026-12-25 07:35 what stops the walk at M 32 above D 36
The predictor's miss in d4(0), harmonics 4.5 to 9.5, grows 15 times a point from D 35.8 on (scratch/loo2.py: 2e-14, 3e-14, 5e-13 at 35.8, 37.3, 38.9),
though its orders agree to 1e-14. A tighter end of Newton (--last=1e-26) does not change it. Reason proposed: the products' aliases at M 32, times the
focusing factor (1e36 here), so the M 32 solution itself leaves the true one. Test: M 48 at D 38.855379 from the M 32 state. If true, d4(0) at M 48
agrees with the predictor from D <= 37.3 to about 1e-13 and differs from M 32's by 5e-13. If M 48 agrees with M 32's to 1e-14, the proposal is wrong.
Scored 07:50: WRONG. M 48 (14 left out below 1e-38) gives M 32's Delta to all 27 digits and constraint 3.9e-27 after 1.4e-17; aliases are not it.
Cause found with `resid` on the solved state: the Taylor steps are planned for a truncation of 1e-30 (--plan_tol's default) on the start of each solve, so
the solved states carry a residual of 6e-30 (another plan gives another), and the center's d4 has 6e-30 / sigma(harmonic). M 48 started from the M 32 state
and shares its plan, so it could not see this. Cure: plan_tol 1e-50 with --kt=58 (cheapest order for it, 2.7 times the work) in quad-double.
Forecast: the states from D 28 on solved again on that plan move by 1e-19 at D 28 to 5e-13 at D 38.9, in d4(0), harmonics 5 to 9; after that
starts from 14 and 16 states at D 40.02 differ by less than 1e-14 (1.6e-13 now), and their miss there is as small.
Scored 08:12 UTC: the plan's noise is there (|F| 6e-34 to 3e-33 on the finer plan; the states move by 4.5e-20 at D 33.1, 1.7e-18, 5e-18, 4e-16 at 37.3,
about 1.5e-14 at 38.9), but it does NOT explain the predictor's miss: with the finer states it is still 2e-14 at 37.3 and 5e-13 at 38.9 for 10 to 16 states.
So d4(0) has a part of its own that grows 20 to 25 times per 4 per cent of D, in harmonics 4.5 to 8.5, the same at M 32 and M 48. Reading: the ingoing wave's
part of d4(0), its amplitude at the cone times the focusing factor. A polynomial in D^-1/2 does not follow an exponential unless a step multiplies it by
less than about 2. Forecast: at D 40.02 the miss in d4(0) is 4e-12 to 1e-11 (harmonics 5 to 8), at 45 above 1e-9.
## 2026-12-25 08:20 the walk to large D in double-double alone, from own states
Extrapolated from RT's own states of D 15.5 to 37.3 straight to D 100, d4(0) agrees with Gundlach's mapped one in harmonics 0.5 to 5.5 to one digit.
So the walk need not solve the weak directions at each D: leave them out (cut 1e-14), let them follow the predictor, and go in longer steps. The step's
error in them moves Delta by error x pull (1e-11 to 1e-15 at D 40 and 100). Steps of 5 to 25 per cent, list walk/big.txt.
Forecast: D 40 to 100 in 8 steps, 2 to 4 min each; Delta within 1e-14 of the table to D 100; constraint below 1e-14. Risk: the start's error in the
directions above the cut at 60 to 100, and a component left out that grows (the exponential part), seen in the constraint and in M 48.
Scored 08:27 UTC: stopped at D 53.7. The double-double walk drifts: Delta minus the table -1.8e-14 (D 42.2), -2.0e-13 (45.6), -1.1e-12 (49.4), -5.0e-12
(53.7); constraint 7e-17 to 2.6e-14. The table of directions says why: harmonics 0.5 and 1.5 of d4 have sigma 1e-24 and 3e-28 (left out by any cut of
double-double) and pull on Delta by 2.7 and 0.1. They must be solved, so the walk needs quad-double. Harmonics 7.5 and up (sigma below 1e-36) pull by 2e-6.
## 08:30 is the predictor's miss at D 38.9 an alias of M 32?
Miss 5e-13 at 38.9 and 2e-14 at 37.3 grows like 1/sigma: a fixed residual of 2e-51 / sigma. M 48's state kept M 32's values in its 14 directions left out,
so it did not test this. Test: solve M 48 with nothing left out. Forecast if it is the alias: d4(0) harmonics 4.5 to 6.5 move by 5e-13 onto the predictor's
start; if the solution itself has the part they stay to 1e-14. 10 to 15 min.
Scored 08:36 UTC: refuted. M 48 with nothing left out (sigma from 1.3e-41 up) moves by 3.9e-18 only, constraint 3.0e-28: it is not an alias. What is left:
two roots close together in the weak directions (one step of 1e-14 changes the smallest sigma 6 times), so 38.9 may sit on a neighbour of the walk's root.
## 08:40 walk w: quad-double, last cut 1e-36, harmonics 7.5 and up of d4 follow the start
D 38.86 again, then 40.02 to 100 in steps of 4 to 5 per cent. 10 min a point, 22 points, to 12:30 UTC. Forecast: Delta within 1e-14 of the table up to
100; constraint falls again above D 60. Risk: the start is off by more than a stage can take near D 50; then more stages or middle points.
Scored 08:50 UTC: D 38.86 solved again from the walk's list without its old state: the same root to 5e-22 in Delta, 654 s on the loaded machine (load 25).
So the start's miss of 1.9e-12 is the predictor's, in the directions of sigma 1e-26 to 1e-31. --chord=1 keeps one Jacobian over the stages. Forecast: the
quad-double part falls from 6 Jacobians to 2 or 3, 250 to 400 s a point, with the same Delta.

## 2026-12-25 09:20 UTC: constants of D were rounded to double-double inside the quad-double solves

Reason: multidouble's lanes read a parameter as a double-double (`mulp`), so 1/(n + D - 2) of the centre series, 1/(D - 3),
(D - 3)(D - 2) and k + D - 2 carry a rounding of 1e-32 that jumps with D. The weak directions multiply it by 1/sigma:
the start's miss grows with 1/sigma, not with the step, M 32 and M 48 share it, and orders 10 to 16 agree on the wrong value.
Forecast, if this is the cause: with the constants in octo-double (1) the states of D 38.86 and 40.02 move by about 1e-12 in
d4's harmonics 2.5 to 5.5, (2) the predicted start from corrected states agrees with the solution to 1e-14 or better at D 40.02,
(3) Delta(40.020065) moves by -5.7e-16 to 1.888451664490615395, hp's value without its pins (I610-mac), (4) a solve takes 1 or 2 steps.
False if d4 moves by less than 1e-14. Cost: 11 states x 4 min.
Scored 09:21 UTC (log/cut_n_40.020065_qd.log): (1) moved 1.8e-12, yes; (3) Delta(40.020065) = 1.88845166449061539504005873 against hp's
1.88845166449061539504027635 without pins, 2.2e-22 apart, yes: the constants were the cause. (4) from the old state 2 Jacobians; (2) open.

## 2026-12-25 09:22 UTC: the walk n, all states from D 15.5 solved again, then to 100 (jobs/34.sh)
Start straight into quad-double. Forecast: 33 points at 3 to 5 min, done by 11:45 UTC; starts good to 1e-13 at steps of 5%;
Delta within the reference's error at every D of delta_all.csv, or 1.6e-15 where hp's pins enter; no middle points below D 60.

## Job 34 stopped, 2026-12-25 10:05 UTC: the first predicted start was too far for quad-double alone
D 23.83 from 12 states that end at 21.91 started at |F| 2.4e-9 and constraint 6e-11 and went down by 2x a Jacobian. The old walk had
solved it in double-double first. Its states exist, made from RT's own low D, so job 35 solves them again with the new constants
(9 points, 23.8 to 38.9, 2-4 min each on the loaded machine) and starts predicting at 42.18, where the list has 21 states.
Forecast: re-solves done by 10:35; 20 predicted points at 4-8 min: D 60 near 11:45, D 100 near 13:00 UTC.

Scored 2026-12-25 10:50 UTC, D 42.18 (the first predicted point with the new constants): solved, 11 left out below 1e-36, Delta 4.7e-16 from
delta_all.csv (its err 2e-15; the first-order estimate of what is left out 6e-20), constraint 6.2e-16, 8.5 min on the loaded machine (forecast 4-8). The start was
6e-12 off in d4 at the center, not 1e-14: the forecast of (2) is wrong, d4 has a part the polynomial does not follow, as found at 08:12.
New times: D 60 near 11:55, D 100 near 13:30 UTC.
Corrected 10:52 UTC: the sentence above on the start is wrong. scratch/d4cmp.py of the start and the solution at D 42.18: d4 at the center differs by 6e-19
or less in harmonics 0.5 to 8.5, 1e-15 or less in 9.5 to 13.5, 7e-15 and 1e-13 in 14.5 and 15.5. So forecast (2) holds but for the last harmonic, and there is no part
the polynomial does not follow: what grew 20 times a point (07:35, 08:12, 08:36) was the rounding of the constants. The steps of 6e-12 at cut 1e-36 go out and come
back; the first of them uses the Jacobian of the start.

## 2026-12-25 11:02 UTC: D 45.63 stopped; the last harmonics at the center carry noise from point to point
Its start had |F| 2.2e-12 and went to a state with constraint 5.8e-12 (D 42.18: 6.2e-16). scratch/h.py: d4's harmonics at the center fall by 13 each down to
the last in every state to D 38.86 (5e-18 to 8e-18 there), but at D 40.02, solved with nothing left out, the last holds 4e-15: the floor of quad-double (6e-53, dirs) over
sigma (3e-40). The 8 and 11 directions left out keep the start's values, and a prediction multiplies noise by sum|w| (scratch/noise.py: 1e3 at 5%, 1e4 at 8%), so it
grew 60 times a point: 4e-15, 2e-13, 6e-12.
Cure (hp's, notes/LARGE_D_WALL.md): d4's harmonics above 12 at the center start at zero (--center_top=12); their own size there is 5e-15 and below, times a
pull on Delta of 1e-8. Again from D 40.02 on states to 38.86 (jobs/37.sh, binary t), 43.9 put in to halve the 8% step.
Forecast: |F| of the starts below 1e-14, one or two Jacobians a stage, 5 to 8 min a point, no growth of the last harmonics (below 1e-14 at all D); D 60 near 13:00,
D 100 near 14:30 UTC. False if the last harmonics grow again.

## 2026-12-25 11:28 UTC: --center_top scored: worse. Next, a taper in the predictor
Forecast "|F| of the starts below 1e-14" wrong: 5.2e-14 at D 40.02, and the solve ended with constraint 1.4e-14 (5.5e-17 without the option), the low
harmonics moved by 2e-12 on the way. Reason: 6e-15 set to zero at the center alone is a step off the solution; its square, 1e-28, is far above the cut 1e-36 and
the pseudo-inverse multiplies it. The start without it is right to 5e-19 in d4's harmonics 0.5 to 8.5 (scratch/d4cmp.py) and has clean last ones (3e-17, 1e-17).
So the start must stay on the solution to about sqrt(cut) = 1e-18. Option removed.
New reason: the noise is multiplied by the predictor's weights, and scratch/order.py shows the last harmonics do not need 14 states: at D 38.86 harmonic 12.5
is right to 5e-19 from 5 states (sum|w| 24), 14.5 to 2e-18 from 3 (7), while 14 (178) give no more. --taper=7: harmonic k > 7 from 14 - 1.5 (k - 7) states, 3 at least.
D 40.02 stays at cut 1e-36, so its last harmonics keep the clean predicted values. jobs/39.sh, binary u.
Forecast: starts with |F| below 1e-17, constraint 1e-16 to 1e-15, last harmonics falling by 13 each at every D; 5 min a point; D 60 near 13:00, D 100 near 14:15 UTC.
False if a last harmonic at the center rises above the one before it.

## 2026-12-25 11:43 UTC: taper scored; the first cut is too low for the first step
The taper does what it should (start right to 1e-18 in the last harmonics but 13.5 to 15.5, where s_40 carries the noise), yet the solve again ended at constraint 2.2e-14.
scratch/alld.py: the start is within 1e-16 of the solution at every node and |F| 5.2e-14 comes from the outer fields, so the step of 7.9e-12 at cut 1e-20 is wrong:
the square of the start's error, about 1e-32, over the smallest sigma kept, 1.5e-20. It puts 1e-12 into d4's low harmonics at the center; the later cuts take that back and
leave 1e-12 in the last ones. So the first cut must be near 1e-12 and each next one come in after the strong part has converged.
Test: D 40.02, cuts 1e-10, 1e-14, 1e-18, ..., 1e-34, 1e-36, --weak=90. Forecast: first step below 1e-15, no step above 1e-14 in any stage, one or two Jacobians in all,
constraint 1e-16 or less, last harmonics clean. False if a stage's first step exceeds 1e-12.
Scored 11:45: as forecast. First step 4.5e-16, no stage's first step above 6.7e-15, two Jacobians, 207 s, constraint 1.2e-17, Delta 1.88845166449061539504030888: 3.3e-23 from
hp's value without pins (1.88845166449061539504027635). The walk goes on with these cuts (jobs/40.sh). Forecast: 4 min a point, 20 points, D 60 at 12:35, D 100 at 13:30 UTC; constraints 1e-17 to 1e-15.

## 2026-12-25 12:22 UTC: a kept Jacobian that hid the small singular values
D 58.53 and 60.93 were called solved with nothing left out: false. Their one Jacobian was formed at the start, whose error e lifts every small singular value to about
e^2 (6e-29 there; 2e-41 a point before, where a second Jacobian was formed by luck). Now --chord=1e-20 forms one again at the first cut below 1e-20. Both points again
(jobs/42.sh, binary w). t5's last cut 1e-20 ends each solve (|F| to the floor); the count of directions left out is that of the lowest cut.
Forecast: 58.53: 26 left out, |F| below 1e-50 after the last cut, Delta unchanged to 1e-18, 3.5 min a point.

## 2026-12-25 12:40 UTC: checks at D 100 (jobs/43.sh), then the walk to 250 (jobs/44.sh)
43: from the start changed by 1e-6 and at M 24 and 48 the same Delta(100): p to 1e-18, 24 to 1e-13 (its last harmonics are 1e-9), 48 to 1e-16 with a constraint below 1e-20;
the control with nothing left out fails; D 20.04 from a start changed by 1e-6 returns rt_values.csv's Delta to 1e-19 with all directions in, and misses it by more than
1e-12 with a strong direction out; from the mapped state the walk's Delta(100) to 1e-17. 60 min.
44: 18 points at 4 min: 75 min. Delta(250) within 1e-12 of delta_all.csv. The smallest singular value stops falling: the count left out peaks near D 60 to 100 and falls after
(point 3 of the reading: the waves' turning point leaves the harmonics kept). False if more than 30 are left out at D 250.

## 2026-12-25 12:58 UTC: the cuts must go lower with D
At D 82 the harmonic 1.5 of d4 at the center has sigma 3.6e-38 and pulls on Delta by 0.04: it is left out below the cut 1e-36. Harmonic 0.5 (pull 1) is at 5.7e-35 and
would be left out at D 100. The residual along a direction of sigma 1e-47 is 1e-63 and above, quad-double's floor 1e-66, so the cut can go to 1e-48. Stages 1e-40, 1e-44,
1e-48 from D 86 on (jobs/43.sh, binary x). Forecast: 2 s a stage, steps below 1e-15, 24 left out at D 100, Delta(100) within 2e-15 of delta_all.csv.
False if a stage's step exceeds 1e-13 or the constraint rises.
Scored 13:00: false. The stage 1e-40 left |F| 7e-32 along the strong directions (the square of its step's error), which over 5e-43 made the next step 3e-10.
So the cut 1e-20 goes between the low ones: it takes that residual out before the next stage. D 86 again (jobs/44.sh). Forecast: no step above 1e-13, one Jacobian after
the first, 25 left out at D 86, 215 s.

## 2026-12-25 13:10 UTC: --inner=1e-20 (binary y)
Scored: jobs/44 false. D 86 failed at the cut 1e-44: the trial step's own square (5e-32) is a residual along strong directions, which over 5e-43 makes the
next step longer than this one, so the monotone test refuses every length. --inner=s solves the directions above s again after every trial step, before
the test. D 86 with cuts to 1e-48 (jobs/45.sh). Forecast: every step below 1e-13, all stages done, at most 26 left out, 260 s, Delta(86) moves below 1e-17.
False if a stage fails or the constraint rises above 1e-13.
Scored 13:18: right. D 86 and 90 solved in 245 and 243 s, 24 directions left out, steps at most 2.2e-16, Delta(86) 6.5e-18 and Delta(90) -1.1e-18 from
delta_all.csv, constraint 1.1e-16 and 1.2e-16.

## 2026-12-25 13:20 UTC: the checks at D 100 (jobs/46.sh, binary z), about 70 min
Every solve ends within 1e-15 of delta_all.csv except: 24 points (1e-12, constraint about 1e-13) and the controls. d100 from the mapped state: as the walk to
1e-17, though its left-out directions come from another start. p (start changed by 1e-6): to 1e-17. M 48: constraint below 1e-20, Delta to 1e-16.
0 (nothing left out) fails. D 20 p: to 1e-20; with mu's direction left out it misses by 1e-9 or more. D 4, 6, 10: 25 digits of rt_values.csv.

## 2026-12-25 13:28 UTC: do the weak directions break the constraint? (jobs/47.sh, before the checks)
Reason: at D 100 the harmonic 1.5 of d4(0) has sigma 2.9e-44 and moves Delta by 0.04, and falls 0.34 digits per unit of D, so quad-double loses it near D 135
and the walk cannot reach 1000 that way. In Gundlach's form the harmonic-1 and -3 pairs keep sigma near 1e-15 at D 240. The solver does not impose the constraint, so a
direction may be a solution that breaks it. If a unit change along the low directions (0.5 to 4.5) breaks it by 0.01 or more, rows for the constraint would
determine them. Forecast: a guess, 50:50. For the directions of 9.5 and up I expect the same answer as for the low ones.
Scored 13:36: no. A unit change along the directions of harmonics 0.5 to 7.5 breaks the constraint by 1e-7 or less (its floor in this test is 1e-10), against the bar of
0.01 (log/dirs_break_100.csv). They solve all the equations, so rows for the constraint would not determine them. This cure is refuted.

## 2026-12-25 13:38 UTC: what sets the 1e-16 at D 100, and t5's control (jobs/48.sh)
low: from the walk's solution, cuts to 1e-55. Harmonics 3.5 and 4.5 come in. Forecast: Delta moves by 5e-17 to 2e-16 towards the table, to within 5e-17 of it.
d: the prediction with mu moved so that Delta is off by 1e-6. mu's direction (3.4e-40) is left out until the cut 1e-44, then found. Forecast: the walk's Delta to 1e-17.
p: every coefficient of the solution changed by up to 1e-6. Harmonics 5.5 and up keep that change: 1e-6 times their pull 2e-6. Forecast: 2e-12 off, or less.
False for d or p if Delta stays 1e-10 or more away: then the agreement came from the prediction.
Scored 13:46: low right: cuts 1e-52 and 1e-55 move Delta by 6.4e-17 and 2.6e-17, to -1.9e-17 from the table. So the 1.1e-16 was the directions of 3.5 and 4.5, not M.
d as run is false, by my first cut: a start 1e-6 off needs a first cut near its error's square over 1e-10, that is 1e-2, as in the checks at D 20 and 40.
With 1e-10 the steps grew to 0.5. Again with the double-double stages 1e-2 to 1e-14 first (jobs/51.sh). Same forecast.
13:49 At D 100 all 110 directions followed are below 1e-2 (largest 7.9e-3), so jobs/51 did not start; first cut 1e-3 instead (jobs/53.sh, 54.sh).
14:03 --perturb=1e-6 of every coefficient ends in NaN on the walk's nodes at D 20 and D 100 (up to .9; the planted runs of last night had nodes to .8): the top
harmonics' noise grows across the panels. 1e-7 gives |F| 7e-3. So 1e-8 (jobs/54.sh). Forecast D 20: Delta back to 1e-20, all found. D 100: the directions of
5.5 and up keep 1e-8 times pulls of 2e-6, 1e-13 at most. Control "0" (cut 1e-90, nothing left out) must fail.
The d run after its double-double stages: Delta 1.3e-7 off, because mu's direction (3.4e-40) is still the start's. The cuts below 1e-40 must bring it back.
Scored 14:20: d refuted at 1e-6. After the double-double stages Delta is 1.3e-7 off and the step along mu's direction is 1.0e-8, of the right sign and size, but it is
accepted only at 1/32 of its length, and the next one not at all. Reason proposed: the strong directions are solved again with the old Jacobian, whose error, 1e-8, over
the smallest strong singular value, 3.4e-13, is no contraction. So the basin of the low cuts is a step of about 3e-10. Not a failure of the equations: the direction found is right.
New run e (jobs/55.sh): the prediction moved by 1e-8 in Delta. Forecast: step 1e-10, accepted whole, Delta to 1e-17 of the walk's. If it fails too, the walk only confirms its predictor.
14:12 --perturb=1e-8 ends in NaN too at D 20: on these nodes a random change of the top harmonics grows by 1e10 and more. That check is not usable on the walk's
states. Instead (jobs/56.sh): "zero", no cut, from the walk's own predictions at D 20 and 100, forecast: not solved; D 20 with Delta moved by 1e-6, forecast: back to 1e-20;
the same with mu's direction left out as well, forecast: off by 1e-9 or more.
Scored 14:22: e comes back. Delta minus delta_all.csv after the cuts 1e-36, 1e-40, 1e-44, 1e-48, 1e-52, 1e-55: 1.3e-9, 7.4e-11, 1.1e-14, 5.9e-16, 4.8e-17, 5.2e-17; 7e-17 from
the walk's own solution at the same cut (forecast 1e-17). The solve finds Delta, not the predictor. Its basin at D 100 is between 1e-8 and 1e-6 in Delta.

## The center series beyond the cone (t5's idea, 14:39)
At D 100 the cone is u = 1.2/98 = 0.01224, so u = 0.03 is xi = 1.565 and the series' radius 0.069 is xi = 2.37. Test: center series of the walk's solved
state (M 32) to order 100 in u, 400 bits, coefficients of d4 by harmonic times 0.03^j; the same with 1e-3 added to one harmonic (1.5, 2.5, 3.5) of d4(0).
Forecast: the solved state's fall as (0.03/0.069)^j = 0.435^j until the errors it carries show; a change of 1e-3 along harmonic h brings a part sigma_h * 1e-3 * 2.45^j,
which passes the falling part at j about 62 (1.5), 67 (2.5), 71 (3.5), so t5's order 60-100 is enough, and the size at j = 100 is about 1e-8 (1.5), 1e-12 (2.5), 1e-15 (3.5).
The top harmonics grow first: (m xi/2mu)^2j / (j! (nu+1)...(nu+j)) reaches about 1e40 at j 70 for harmonic 15.5, 1e7 at j 16 for 5.5. Then the second
step: the singular values of "orders J..J+k of d4 are zero" for the weak directions. Dropped if the moved states' tails do not grow, or if those singular values are
no better than the light cone's.
Scored 14:46: solved falls at 0.44-0.46 an order where the state is clean (D 20.04, 30.46): right. The moved ones grow far faster than sigma * 2.45^j (1e-12 in
harmonic 1.5 shows at j 12, not 1e-3 at j 62): wrong on the safe side; the singular part in xi has exponent i m/mu, whose coefficients carry e^(pi m / 2 mu) (reason proposed, not tested).
Not forecast: the D 100 M 32 state's own series grows from j 6 (harmonics above 10 are aliases, 1e-13).

## --tail=J in rtshoot (14:46)
After each solve of the strong directions, the amplitudes of the directions below the cut come from "order J in u of d4 is zero" (M conditions) by Newton with finite differences on the
center data only; the whole state moves along the directions, the strong solve then removes the square. Reason: planted returns above. Forecast at D 100, M 32, cut 1e-20 (32 left out):
J 8, 10, 12: Delta - table 1e-10, 1e-12, 1e-14 (10 to 100 times the error of harmonic 1.5: 3e-11, 2e-13, 3e-14), from a start moved by 1e-6 in Delta as well, which the cuts alone cannot do.
Control: --mutate=tail (the order-J coefficient set to 1e-3, not 0) must move Delta by more than 1e-8.
(14:53, before the first run; option is --centre=J.) In double-double, one cut in the gap (1e-14 to 1e-28): only the subspace of the weak directions matters, not their sizes, so
double-double is enough at D 100. M 48, J 12 and 20: Delta 2 to 5 e-13 and below 1e-16 off the table, two or three Jacobians of 60 s each. Control --mutate=centre from the planted start: 1e-7 to 1e-6 off.
--centre=J at D 100 M 32, J 8 and 12: refuted (15:17): Newton's step 4e0 and 9e-3, no solve. Cause measured (scratch/ldump.py): slope of the order-12 coefficient along the true weak direction (harmonic 1.5,
0.09 of d4) is 1e-4, along d4(0) alone 2e3. The test of 14:40 moved d4 alone, which breaks the strong equations.
Test of the true directions to order 100: forecast (first reasoning again): the change along harmonic 1.5 x 0.03^j falls like the solution's to about j 50 and grows after j ~ 60 = log(1/2.9e-44)/log(5.6); earlier by the
factor e^(pi m/mu) if the singular part has it (j ~ 40).
(15:18) t5's window test, D 100 M 32, all of d2, d3, d4, mu moved along the true singular directions (state st/n_100_qd.rts), order 60, 66, 72, moves 1e-10 and 1e-6 of the direction. Forecast:
change of the order-J coefficient (x (1.2/98)^J, so 1 at the cone) per unit = singular value x 5.66^J within a factor 10: harmonic 1.5 (2.9e-44) 4e1 at 60, 1e6 at 66, 4e10 at 72 (units of the cone's radius: these x the falling
factor 5.66^-J of the disc). One Newton step on the 5 lowest directions returns a planted 1e-10 to 1e-14 or better; a planted 1e-6 to about 1e-10. Control at order 12: no return.
Rounding: strong residual 1e-58 at best x 5.66^J, against 2.9e-44 x move: a move of 1e-10 is seen with 4 digits, of the third direction (7.5e-48) with 1.
Result of t5's window test (15:23, log/order_100.log): FAILS at order 60 to 72 as well. The change per unit, at the cone's radius, is 1e33 to 1e35 at order 60 for every direction alike, not 1e-44 to 1e-59: the directions of
harmonics 13.5 and 1.5 have the same size to a factor 30. The solution's own coefficient is 8e14 at order 60. Reading: on M 32 points the products fold harmonics above 16 back (1e-13 of the state, order one of a direction), so the
discrete solution's series has a smaller radius than the cone's; the growth is that of the fold, not of the light cone. A row at order J therefore measures aliasing. Line stopped.

### Job 58: M 48 at D 100, start moved 1e-8 in Delta (forecast 15:23, 3 threads, 35 min)
Delta - table: 7e-11 at the cut 1e-40, 1e-14 at 1e-44, 6e-16 at 1e-48, 5e-17 at 1e-52, as at M 32 to a factor 3 (the weak directions of low harmonics do not depend on M). Constraint 5e-26 (M 32: 1.2e-16).
### Job 59: the walk past 100, M 32 (forecast, 3 threads, 330 s and 430 MB a point)
Next singular values from the fits D 82-100 (mu 0.2 digits per unit of D, harmonic 1.5 0.34): mu 4e-41, 4e-42, 4e-44, 1e-45, 1e-47, 1e-49 at D 105, 110, 122, 130, 140, 150; harmonic 1.5 6e-46, 1e-47, 8e-52, 2e-54, 7e-58, 3e-61.
|Delta - table|: below 1e-15 to D 122, 1e-14 at 130, 1e-13 at 140, 1e-12 to 1e-11 at 150 (the predictor's own error there); the solve's own estimate passes 1e-8 at D 105 and 1e-6 at D 130.
### Global series in RT's variables (scratch/rtser.py), D 100 (15:26); stop 18:30 UTC if Delta is not within 1e-8 of the table
J 2 to 12 leave one direction with singular value 1e-6 to 1e-12 (mean of d2, d3, with harmonic 0.5 of d4 and mu): no root found. Expected: below the order where singular value x 5.66^J reaches 1 (53 to 58) the truncated system has the free
direction of the formal series in 1/D. Forecast: from J 60 on the smallest singular value rises to 1e-4 or more, Newton converges from the state's first orders, Delta within 1e-6 at H 8 and 1e-10 at H 16.
Job 58 stopped (15:37): its double-double part went from the moved start straight to the cut 1e-10 and ended 1.65e-4 off in Delta, so the start was spoiled before the quad-double cuts. My choice of cuts, not M 48. Rerun after the walk from st/n_100_48_dd.rts, not moved.
## Benchmark RT against Gundlach's form, D 100 and D 1000 (2026-12-25 15:43; t5, for Nathan; cap 17:15)
Set-up: M 32 in both, 4 threads pinned to P cores (taskset -c 0,2,4,6), one at a time. Gundlach's form: form_s.py jump, D 100's stored recipe (mob 8, ks 820, kc 146, kt 36), quad-double Jacobian and solve, octo-double residual, all harmonics free from the start (no pins).
Two starts, D 100 left out of both. A: each form's own neighbors (RT 14 walk states, Gundlach the integer D 94 to 106). B: the same five D in both forms, 82 86 90 95 105, degree 4. A's guess may be within 1e-12 before any step, so A alone would time the predictor.
| | RT | Gundlach |
|---|---|---|
| guess's Delta error, A / B | 3e-13 / 1e-9 | 1e-14 / 1e-9 |
| seconds to the first Delta within 1e-12, B | 200 | 60 |
| seconds to the end | 290 | 150 |
| Newton steps | 25 (3 Jacobians) | 5 (5 Jacobians) |
| seconds per Jacobian / per factorization | 60 / 60 | 12 / 3 |
| peak memory MB | 430 | 700 |
| final Delta minus the table | 1e-16 | 1e-16 (M 32's own cut) |
D 1000: Gundlach M 32 solves in 400 s to 1e-12, 900 s to the end, difference 1e-20 or less at the table's harmonics. RT: the mapped start holds Delta to 1e-8; the cut 1e-10 leaves 32 directions out, |F| falls to 1e-25, Delta stays the start's to 1e-9; the cut at 1e-40 fails or changes nothing.
Digits RT needs at D 1000 (item 3): 200 to 300, two shapes 100 apart.
## Last node nearer to the center, quad-double, good starts (2026-12-25 15:53; t5's (a))
Start: the solved states with the outer nodes dropped (scratch/drop_nodes.py; exact, no regrid). M 32, no cut, one full Jacobian a step.
Series order at the cone for last terms below 1e-60: .9 / .8 / .7 / .6: D 40 90 / 160 / 240 / 340; D 100 100 / 200 / 320 / 480.
Smallest singular value at D 100: 9e-40, 2e-31, 8e-24, 5e-19 (04:05's values). 1-norm 2e7, 2e13, 3e19, 2e26.
Newton's noise in the weak directions = 1e-65 x norm / sigma: D 100 2e-18, 1e-21, 4e-23, 4e-21. So .7 is the best, 4 to 5 digits over .9, not 16.
Predictions: D 40 solves uncut on all four (it does on .9). D 100 uncut: each of them keeps |F| at its floor from the solved state; from the predicted
start bench/rt100_B (|F| 1e-5) none converges without a cut, since the first step is |F| / sigma. At .7 the lowest cut can be 1e-24 with nothing left out.
### The walk 110 to 150, |F| and lost digits (2026-12-25 17:11; 110 started 17:08, its result not looked at)
Lost digits = -log10 of the smallest singular value among mu and harmonics 0.5, 1.5 (0.34 per unit of D): 47, 50.5, 54, 57.5, 61 at D 110, 120, 130, 140, 150. |F| of the last stage: 1e-58 to 1e-66 at every D (quad-double's rounding does not grow with D). Digits left in Delta by harmonic 1.5 (pull 0.04): |F| 1e-64 gives 1e-19, 1e-15, 1e-12, 1e-8, 1e-5. Measured Delta - table can be better, since the predictor carries what the residual cannot fix. The stage at 1e-52 must leave harmonic 1.5 out from D 125.
### Last node .7 past D 122 (2026-12-25 17:27, before any run at D 130 or more)
Correction first: the smallest singular values by harmonic of d4(0) (log/dirs_L0.7_100.csv against log/dirs_n_100.csv) show that at D 100 the last node .7 lifts harmonics 0.5 and 1.5 from 5.5e-41 and 2.9e-44 to 2.4e-13 and 1.5e-11, and mu from 3.4e-40 to 1.3e-12. The largest rises from 2.5e7 to 3.2e19. The gain is 16 digits relative to the residual's rounding. "No gain" was read from the top harmonics, which Delta barely needs, and from Delta at D 40 and 100, where .9 has digits enough.
Test: the walk's end state at D 130, 140 or 150 with the nodes past .7 dropped (drop_nodes.py), Newton in stages. Stated reason: at these D harmonic 1.5 is below quad-double's rounding at .9 and not at .7. Forecast: Delta - table falls from 1e-13..1e-11 (.9) to 1e-16..1e-15, limited by harmonics 5.5 and up; the solve needs ks 270 to 540 as the cone's radius shrinks to about .4, 10 to 25 min. It fails if the start's error times .7^-(D-2) (1e20 at D 130) is above about 1.
#### .9 against .7 at D 130, 140, 150 (17:32; D 130 at .9 is known, 2.5e-14 off; 140 and 150 not; nothing at .7 run past D 100)
Size in ulps = singular value / (largest one x 2^-212). d4(0)'s harmonics 0.5 and 1.5:
| D | .9: h0.5 | .9: h1.5 | .7: h0.5 | .7: h1.5 | .9: |F|, Delta - table | .7: |F|, Delta - table |
| 130 | 3e6 | 5e2 | 5e24 | 3e26 | 6e-56, 2.5e-14 (known) | 1e-40, 3e-16 |
| 140 | 1e3 | 1e-1 | 1e22 | 7e23 | 1e-55, 3e-13 | 1e-38, 1e-15 |
| 150 | 5e-1 | 2e-5 | 6e19 | 4e21 | 1e-55, 5e-12 | 1e-37, 1e-14 |
The decisive number is Delta - table. What 16 digits buy: at 0.33 to 0.35 digits per unit of D the limit moves by 45 to 50 in D, to about 180, not to 1000. (If the low harmonics' values stop falling at .7, as form S's do by the factor E(x_l), the limit is set by the largest value's growth, 0.155 digits per unit of D, and by harmonics 2.5 and up: further than 180. One point, D 100, cannot say.)
If .7 holds at 150 where .9 fails: one D near 170.
Scored 17:41: D 140 at .9 ends 7.2e-10 off the table (forecast 3e-13: wrong). All 32 weak directions, mu (2.1e-53) among them, lie below the lowest cut, so nothing fixes Delta: the prediction was 4.3e-13 off and the strong directions' solve moved it to 7.2e-10. The first forecast "ends near D 135" is right: D 130 gives 2.5e-14, D 140 fails 1e-12. D 150 at .9 now starts from this point and will be no better.
17:59: D 150 at .9 stopped by hand after 2 steps: |F| stays at 2.4e-3, step scale 2e-4 (start predicted from the wrong D 140). So .9 ends at D 130. The .7 test starts at D 140, where .9 gives 7.2e-10; forecast as above (1e-15, 1e-38). If it holds, D 150 is predicted from .7 states.
### Last node .8 at D 140 (2026-12-25 18:06)
D 140 at .7 from the .9 walk's state fails: at the cut 1e-6 the step scale is 1e-3 and |F| rises from 2.2e-17 to 3.6e-14 (log/cut_n_140_L0.7.log, stopped by hand). Reason: the start is 7e-10 off, so a Newton step's own second-order error is (7e-10)^2 = 5e-19, and the last panel multiplies it by .7^-138 = 2e21. That is above 1. At .8 the factor is .8^-138 = 2e13: 1e-5, so Newton converges.
Rule: relative to rounding, a last node x loses (1 - x^2)^((D-2)/2): .361, .222, .146 digits per unit of D at .9, .8, .7. At .9 the walk ended near D 135, so 49 digits are usable. Then .8 would end near D 220 and .7 near D 335, if the start is good enough and the high harmonics stay held.
Forecast at .8, D 140, ks 220: mu and harmonics 0.5, 1.5 between 1e-28 and 1e-23, solved at the cut 1e-30; |F| 1e-48; Delta - table 1e-15 or less (against 7.2e-10 at the start); 8 to 12 min on 3 threads.
Then D 150 at .8 predicted from .8 states or .9 states: the same or better than 1e-14.
Scored 18:15: .8 at D 140 from the .9 walk's state fails at the cut 1e-26, where mu enters (singular value 1.9e-26; forecast 1e-28 to 1e-23: right): the step asked for is 6.7e-11, 1/8192 of it is accepted. The state solves the strong equations to 1e-36, so a step along the curved set of their solutions raises |F| whatever its size above about 1e-15. So the start must be closer, not the cut lower.
### Last node .8 at D 130 (18:15)
Start: the .9 walk's D 130, 2.5e-14 off in Delta. A step's square is 6e-28, times .8^-128 = 3e12: 2e-15. Forecast: solves with all cuts to 1e-34; Delta - table below 1e-17 (from 2.5e-14); mu near 1e-24; 8 min. Fails if Delta stays at 2.5e-14.
Then D 122 the same way; with both put back on the .9 grid (regrid) as the last states of the history, D 140 is predicted again.
### A cure for the small basin past D 130: solve the weak step on .8, the strong ones on .9 (18:17)
Reason: with .8 the weak directions are far above rounding, but the last panel makes the strong equations 2e13 times more nonlinear, so only a start within about 1e-14 converges. With the node .9 between, that factor is 2e6. So: (1) one whole step at the cut 1e-26 on the .8 grid (new option --leap=1); (2) regrid to .9 and solve the strong directions (cut 1e-10; it holds the weak component); (3) drop .9 again and repeat.
Forecast from D 140's .9 state, 7.2e-10 off: 1e-15 or better after one round (second order: (7e-10)^2 = 5e-19 times about 1e3), 1e-18 after two; 6 to 7 min a round. Fails if the strong solve on .9 moves Delta back by more than the leap's gain.
#### Score of round 1 at D 140 (18:59)
Delta - table 7.2e-10 to -9.0e-11, not 1e-15: one round gains a factor 8. The strong solve on .9 converges in one Jacobian (|F| 6e-55) and moves Delta by 1e-15 only, as hoped. So the loop works; the second-order part is what is left. Round 2 forecast: the leap now starts from a state whose own Jacobian shows mu truly (sigma near 1e-27), 31 left out; -9e-11 to below 2e-12 if quadratic, about 1e-11 if it stays linear at 8 a round.
#### Round 2 (19:03): mu is solved (Delta moves by 2.5e-15), Delta still -9.0e-11 off
What is left sits in the directions held: harmonic 0.5 of d4(0) (sigma 3.6e-27, just under the cut) and 1.5 (about 1e-30). Next: the leap at the cut 1e-31, which takes both. Forecast: Delta - table below 1e-12 after one round, near 1e-14 after two (harmonic 2.5 held, as at D 130). Fails if the residual on .8, 1e-37 to 4e-36, over 1e-30 is noise above 1e-6: it is 1e-6 of a step whose pull on Delta is 0.04.
#### Score of leap 1 at the cut 1e-31, D 140 (19:07)
Delta - table -2.1e-12 (from -9.0e-11): forecast below 1e-12, missed by 2. |dz| 4.2e-10, |F| after it 6.5e-4. Round 2 forecast unchanged: near 1e-14.
#### D 150 by the same loop
Start: the prediction from the walk with D 140's new state (weights up to about 8e3 on errors up to 2.5e-14: 1e-10 to 1e-9 off). Cut 1e-32 on .8 (harmonic 1.5 near 1e-31). Forecast: Delta - table below 1e-11 after round 1, 1e-13 after round 2; constraint 1.5e-16. Fails if the first strong solve on .9 lands more than 1e-8 off.
#### Round 2 at the cut 1e-31, D 140: score (19:15)
Delta - table -2.15e-12 and the step is 1.3e-13: converged for mu, 0.5 and 1.5, so near 1e-14 was wrong. The rest is harmonic 2.5 (sigma 1.6e-34, held). Next: one round at the cut 1e-34. Forecast: below 1e-13; what then stays is harmonic 3.5 and up, whose values are at the residual's own level (1e-39 to 1e-37).
D 150 after it: strong solve from the prediction (10 states, weights up to 859), rounds at 1e-32, 1e-32, then 1e-35.
#### Score of D 140's round at the cut 1e-34, and D 150 (19:41)
D 140: Delta - table -2.6e-13 (forecast below 1e-13: missed by 2.6, inside the goal of 1e-12).
D 150: its strong solve from the prediction (|F| 7.3e-6 to 1.1e-5) stood 2.3e-7 off the table at step 4 of 5 (|F| 6.4e-7), past the 1e-8 the forecast calls a failure. Stopped by hand at 19:39.
### D 145 by the same loop (19:41)
Reason: the start is closer. Predicted from 14 states of the walk its |F| is 2.5e-7 (D 150: 7e-6) and its Delta 1.1e-12 off.
Forecast: the strong solve ends near 1e-8 off (between D 140's 7e-10 and D 150's 2e-7) in 5 to 8 min; one leap at 1e-28 brings it to about 1e-9. No more than that fits before 20:00. Fails if the strong solve ends more than 1e-7 off.
#### D 145's strong solve: score (19:46)
|F| 1.8e-54, constraint 1.4e-16, Delta 4.0e-9 off after 310 s: as forecast (near 1e-8). Round 1 at the cut 1e-28 runs; round 2, at 1e-33 (harmonic 1.5 too), only if it ends by 20:00. Forecast for round 2: about 1e-10 or better, since the start is 6 times farther than D 140's.
#### D 145: score (19:55)
Round 1 (cut 1e-28): Delta - table 4.0e-9 to -2.8e-10 (forecast about 1e-9: better). Round 2 (cut 1e-33): -6.6e-11 (forecast 1e-10 or better: right). Outside the goal of 1e-12; not converged. Stopped by the clock.
