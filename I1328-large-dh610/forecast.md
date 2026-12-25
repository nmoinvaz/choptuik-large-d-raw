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
