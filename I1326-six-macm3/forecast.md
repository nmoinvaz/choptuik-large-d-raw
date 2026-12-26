# forecasts (times date -u)

## F1, 2026-12-26 00:19 UTC: control, D inf M 33 J 130 from the M 17 state, 2 threads
Forecast: 3 to 8 min, Delta within 1e-8 of 1.16941764478508.
F1 scored: 22 s, 0.07 GB, Delta 1.1694176450436748, off 2.6e-10. Faster than forecast (3 to 8 min).

## F2, 2026-12-26 00:20 UTC: M 17 walk D 82 to 45, J 130, a 0.03, dx 0.001, 2 threads
Forecast: 12 to 16 points, about 6 s each, all nearest solution 6, under 5 min.
F2 scored: 14 points, 8 to 12 s each, 133 s wall, all nearest solution 6. check exit 0, --mutate=five exit 1.

## F3, 2026-12-26 00:23 UTC: precision ladder at D inf, 60, 46: M 25 33 41 49 at J 130, M 49 at J 170, a 0.03, 2 threads
Forecast: 5 to 10 min a D, under 30 min in all. M step at M 41 below 1e-9 at D inf; at D 46 M 49 may be needed.
F3 first part, 2026-12-26 00:32 UTC: D inf M step 25>33 4.5e-7, 33>41 -2.6e-10, 41>49 3.9e-14; D 60 M step -1.0e-7 (33>41), -1.4e-10 (41>49). J step at D 60 130>170 -7.2e-7 (forecast missed: J 130 is too small at finite D), J 170 and 210 agree to 1.6e-13.
F3 scored, 2026-12-26 00:43 UTC (logs/precision.log, precision46.log, jsweep46.log). Forecast of the times held. M step (change of Delta from the M before):
| D | 25>33 | 33>41 | 41>49 | 49>57 | J step | J |
| inf | +4.5e-7 | -2.6e-10 | +3.9e-14 | | 1.3e-34 | 130>170 |
| 60 | +3.9e-5 | -1.0e-7 | -1.4e-10 | | -7.2e-7, then 1.6e-13 | 130>170, 170>210 (M 33) |
| 46 | | -4.1e-7 | -1.2e-9 | +9.4e-13 | -4.2e-7, then 2.4e-12 | 170>210, 210>250 (M 33) |
Choice: M 49 (smallest with M step below 1e-9 at D inf and 60), J 170 then 210; below D 50 M 57, J 210 then 250 (at D 46 the M step of 49 is 1.2e-9).
## F4: the 20 nodes and 3 held-out D, each (M-8,J1), (M,J1), (M,J2), 2 threads
Forecast: 4 min a point at D >= 50 (19 points), 6 min below (4 points), 1.7 h wall in all, peak 0.5 GB. All M and J steps below 1e-9.
2026-12-26 02:05 UTC, t5's stop rule: solves from 02:04:46 on use the e6704cab8 build (one more step a solve). The node run's last 5 points
take about 30% longer than F4's forecast. 12 finished states with |R| above 1e-24 are still on disk (logs/list_R.py); 3 of M 17 stepped once: Delta moved
at most 1.5e-21 (logs/step_again_M17.log). The other 9 get their step after the node run, within the 2 threads.

## F5: solution 6 below D 46 (written 2026-12-26 02:41 UTC, not yet run)
D 40, 42, 38, 34, 31, 28, 26, 24, 22 at M 41, J 250 and 290, a 0.03; M 49 at D 40, 31, 22.
Forecast: D 40 Delta within 1e-5 of the grid value 2.0460082, not the older 2.0460365.
6 min a point at D 40, 60 min for the nine; J rises by 40 once or twice before D 22.
M step at D 40 below 1e-8, J step at D 40 below 1e-9.
Score at D 40 (2026-12-26 03:17 UTC, logs/run3.log): MISSED. Delta 2.05211713552063 is neither grid value (6e-3 above). M step -4.0e-9
and J step 8.0e-13 as forecast. 570 s for the point with its M step, 314 s without, not 6 min.

## F6 (written before the run): D 34 to 22 with two a at each D
About 5 min per D and 35 min for the six D (two a, each J 170 and 210; a J 250 at some; M 49 at D 34, 26, 22). The a kept rises from
0.05 to 0.06 or 0.07 by D 22. The two a differ by less than 1e-9 at J 210 down to D 26. M steps stay below 1e-7 down to D 28.

## F7 (written before the run, 05:35): D 24 and 22 at M 49, J from 250, and the M step at D 31
D 26's M step was 2.2e-7, so these are at M 49.  D 24 about 40 min, D 22 about 60 min (with M 57), D 31 4 min.  D 24 needs J 370,
D 22 J 450; the a kept is 0.058 and 0.060.  Delta near 2.71 at D 24.
