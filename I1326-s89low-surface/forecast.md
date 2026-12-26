# Forecasts, #1326 solutions 8 and 9 below D 46 (surface-laptop-4)

## Control, solution 8 at D 46 (57, 340), written 2026-12-26 08:02 UTC, before the run

1.997465128174 to 1e-9 (95%).  A few minutes on 3 threads; no timing of this solver on this machine to go on.

Scored 08:11 UTC: 1.997465128174, off by 3.8e-13 (right); 149 s on 3 threads.

## Walks of 8 and 9, written 2026-12-26 08:11 UTC, before the runs

Solution 8 on 1 thread, value at M 49 and J 300: about 10 min a point, D 20 in 2 h.  Solution 9 on 2 threads, value at M 57 and J 340: about
9 min a point, D 20 in 1.6 h.  Both reach D 20 with every step under 1e-6 (50%: I expect J and M to have to rise below D 30, and the cubic check
to need shorter steps in places).

## Probe of a larger a, solution 9 at D 31 (M 57), written 2026-12-26 09:45 UTC, before the run

The value at J 500 and a 0.032 is 2.582881348, the cubic 2.582897.  At a 0.038, J 420 comes within 1e-5 of the cubic (60%).  15 min on 2 threads.

## Scan of the miss against a at fixed J, M 33, written 2026-12-26 10:06 UTC, before the run

9 at D 31, J 340, a 0.032 to 0.050: the miss falls as a rises up to 0.044, and 0.050 is no worse than 0.044 (60%).
8 at D 40, J 260, a 0.025 to 0.040: the smallest miss is at 0.035 or 0.040 (70%).  20 min on 1 thread.

Scored 2026-12-26 10:59 UTC.  9: the miss fell up to 0.044 as forecast, and 0.050 was worse than 0.044 (+3.7e-3): wrong.
8: a plateau from 0.035 up, 0.046 the smallest: right on the floor, wrong on the values.  Time: 30 min, forecast 20.

## Walks, rescored 2026-12-26 12:05 UTC
D 20 in 2 h (by about 10:30 UTC) for both: wrong. At 12:05 the walks are at D 29 and D 28. A fixed a, then a guess cut by re-expansion, then a tolerance
below the rounding floor cost most of the time.

## Walks on t5's rules, written 2026-12-26 12:05 UTC
9 reaches D 29, 27, 25 by 13:05 and 8 reaches D 28, 25 by 13:00, all rows with four misses below 1e-6 (60%).

Scored 2026-12-26 14:40 UTC.  By 13:05: 9 had D 29 only and 8 had D 31 only: wrong.  The rows came in: 9 D 27 at 13:37, 8 D 28 and 26.41 at 13:41, 8 D 25 at 14:07,
9 D 25 at 14:23 (leave-one-out 1.1e-6, waits for a point below).

## D 24, written 2026-12-26 14:40 UTC
No lead-in, a capped, J raised.  8 at D 24 (M 57/65, J 560 to 660, a 0.0509): Delta 2.98831 within 1e-4, a row that counts by 15:25 (65%).
9 at D 24 (M 65/73, J 660 to 760, a 0.0499): Delta 3.12479 within 1e-4, a row that counts by 15:50 (60%).

Scored 2026-12-26 20:55 UTC.  D 24: both rows counted at 15:09, Delta within 1e-5 of the forecast values: right.

## 9 at D 19, written 2026-12-26 21:14 UTC
(81, 1600) at a 0.0499 on 2 threads and at a 0.0479 on 1 thread, from the J 1380 state: both done by 21:55 (65%), the J step from 1380 below 1e-6 (95%).

Scored 2026-12-26 22:12 UTC.  9 at D 19, both solves by 21:55 (65%): wrong, the a-step solve took 3290 s on 1 thread and ended about 22:08.  J step from 1380
below 1e-6 (95%): right, 6e-10.
