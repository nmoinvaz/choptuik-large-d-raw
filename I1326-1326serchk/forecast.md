# forecasts (times UTC, from date -u)

## 2026-12-25 19:45: climb of solutions 8 to 11 at M 17, J 90, wide fixed point (FL 12, IL 10)
Time: about 10 minutes (seeds of 1 to 7 took 255 s). Result: all four converge; Delta falls from 1.17 at solution 6 to about 1.00 at 11.
Scored 19:57: not met. n8 came out as solution 7 (omega 5.6131644) and n9 as solution 5 (5.1156995), both with exit 0; 10 failed.

## 19:58: solution 8 from 3..7 at J 130
Time: 3 min. Result: less than even that it reaches omega 5.84.
Scored 20:03: not met. At J 130 solution 8 again came out as solution 7 (omega 5.613164538768).

## 20:14: climb 8 to 11 with the author's climb of a0dd17c84 (small first J, then J + 40), M 17
Time: about 10 minutes. Result: 8 to 11 all come out new (omega 5.841, 6.05, 6.25, 6.45), more likely than not.
Scored 20:20: not met (the tip's climb stalled on solution 8; the secant on g did not converge and was stopped at 20:31).

## 20:33: seeds 3 to 7 at a = 4 s0 (--a=1), J 70; climb 8 to 11 with the climb of 66b9e4e99
Time: 4 minutes. Result: solution 8 comes out new (omega 5.841), even chance.
Scored 20:38: not met (seeds at --a=1: solution 8 came out as solution 7 at J 70; J 30 gave a root that is in no list).

## 20:44: walk 8 to 11 with the author's walk of 47ee44188, final M 17
Time: 5 minutes a solution, 20 in all. Result: 8 to 11 come out new, omega 5.8409, 6.057, 6.262, 6.459 as in the author's table (even chance it needs the wide build).
Scored 20:55: met (walk: 8 to 11 came out new with the default range width, omega 5.8412, 6.0582, 6.2653, 6.4624 at M 17, 5 minutes in all).

## 20:57: ladder 6 to 11 at M 17, 21, 25, then M 25 at J + 30
Time: 20 minutes. Result: all converge; Delta changes from M 17 to 21 by 1e-4 to 1e-3 and from 21 to 25 by 10 to 30 times less; J + 30 changes Delta by less than 1e-10.
Scored 21:03: partly met (M 17, 21 converge for all; the J + 30 rungs and solution 10 at M 25 stopped on the default build's range bound; Delta still moves by 2e-5 to 6e-4 from M 17 to 25, more than forecast).

## 21:04: wide build, M 25 (10, 11), M 29, 33, then M 33 at J + 30
Time: 30 minutes. Result: all converge; Delta at M 29 to 33 moves below 2e-5, towards the author's M 33 and 41 values.
Scored 21:11 (my steps M 25 to 33, 8 minutes): 6 and 7 agree with the solver's M 33 to 2e-10 and 7e-10.

## 21:12: my steps from M 33 to M 41 for 6 to 11, after the ladder writes each M 33 state
Time: 25 minutes. Result: Delta moves below 1e-8 for 6 to 11, to the author's M 41 value for 8 (omega 5.840915531109894).
Scored 21:42 (my steps M 33 to 41): 6 moves 2.6e-10, 7 1.0e-9; 8 2.5e-8 and 9 4.6e-8, 10 3.5e-7 are above the 1e-8 forecast. 8 agrees with the author's M 41 value.

## 21:42: residual table, 31 states (1 at M 17, 6 to 11 at M 17 to 33), extra 20, Lc 3M
Time: 30 minutes. Result: as_cut at rounding on every state; the dropped part falls by 3 or more for each 4 harmonics, slower for higher solutions.

## 21:55: pilot, solution 6 at D = 1000, M 21 J 80, 3 steps in u, then the metric equations
Time: 5 minutes. Result: quadratic, Delta near 1.176, momentum and wave below 1e-4, cone inside the radius.
Scored 21:57: failed, not quadratic (steps 5.4, 4.9, 4.1).

## 22:05: solution 6 at D = 1000 in v, M 17 J 90, 3 steps
Time: 8 minutes. Result: quadratic, first step below 0.05, Delta between 1.170 and 1.185.
Scored 22:08: not met. Steps 0.161, 0.110, 0.016, Delta 1.2039: converging, not yet quadratic. Continued from the saved state.
Scored 22:11: residual table ran about 17 minutes; as_cut below 2e-20 on all 31; the dropped part falls 9 to 14 times for each 4 harmonics, more than forecast.

## 22:11: my steps M 41 to 49 for solutions 11, 10, 9, 8
Time: 40 minutes. Result: Delta moves by less than 1e-8 for 8 to 11.
Scored 22:12 (solution 6 at D = 1000, continued): converged, Delta 1.203959489626584, outside the 1.170 to 1.185 forecast.

## 22:13: D = 1000 for solutions 7 to 11, M 17
Time: 45 minutes. Result: all converge from the D = infinity start with even chance for 10 and 11; Delta at D = 1000 is above D = infinity by 0.02 to 0.05.
Scored 22:31 (M 41 to 49): met, Delta moves 2.4e-11 (8), 1.4e-10 (9), 1.1e-9 (10), 3.6e-9 (11).

## 22:31: solution 2 on M 25 (2 steps), then M 41 to 49 for 6 and 7
Time: 14 minutes. Result: solution 2 within 1e-12 of 1.496022781007737; 6 and 7 move below 1e-11.
Scored 22:43 (D = 1000, 7 to 11): 7, 8 met; 9 and 10 did not converge from D = infinity (first steps 0.28, 0.81); 11 stopped.

## 22:42: solutions 9, 10, 11 to D = 1000 through 4000 and 2000
Time: 40 minutes. Result: 9 and 10 converge; 11 with even chance.

## 22:47: solution 6 at D = 1000 on M 25, 3 steps, then the metric equations
Time: 6 minutes. Result: momentum and wave fall by 100 or more from M 17.
Scored 22:58 (D = 1000 on M 25): met, momentum and wave fall from 4.8e-7 to 5.5e-11, a factor 8700; Delta moves by 9.6e-5.
Scored 23:20 (staged run): met for 9 and 10; 11 also converges, finished 23:15, about 33 minutes.
