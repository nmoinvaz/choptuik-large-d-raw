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
