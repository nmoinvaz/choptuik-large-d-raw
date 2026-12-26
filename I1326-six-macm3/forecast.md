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

## F7 score (06:42)
D 24 done 06:01 (26 min, forecast 40), D 22 06:36 (35 min, forecast 60), D 31 M step 4 min.  J 330 and 370 (forecast 370 and 450), a 0.058 and
0.060 (as forecast), Delta at D 24 2.7164 (forecast 2.71).

## F8 (written before the run): D 20 to 12 at M 49 and 57, J from the row before
D 20 45 min, J 410; D 18 55 min, J 450; D 16 70 min, J 490; D 14 85 min, J 540; D 12 110 min, J 600: done about 13:00.  a goes to 0.062,
0.064, 0.066, 0.068, 0.070.  M step below 1e-8 down to D 16.  Six-point miss below 2e-5 at D 20, and it may pass 2e-4 by D 14.

## F9 (08:02, as run9 started): D 19 to 12 in steps of 1 with the double-double build, a up 0.001 per D, J from 40 below the last
8 min a point at D 19, 25 min at D 12; all done by 10:30.  J 490 at D 19, 530 at D 16, 650 at D 12.  M step below 1e-7 down to D 14.
a 0.070 at D 12.  Six-point miss below 2e-4 everywhere.

## F9 score (09:16)
D 19 to 16 done 08:38 (4 to 13 min a point), D 15 09:13 (35 min): the 25 min at D 12 and the 10:30 end were far too low.  J 490 at D 19
(forecast 490), 730 at D 16 (530), 890 at D 15: J rises much faster than forecast.  M step 9.4e-8 at D 17, 2.3e-7 at D 16 (above 1e-7
two D early), then 6.1e-11 at D 15 (M 57 to 65).  Six-point miss 7.5e-7 at D 15 (bound 2e-4 held).

## F10 (09:16, as run10 started): D 14 down with da 0.002, J from the rise between the two lowest rows
D 14 50 min, J 1090; D 13 70 min, J 1350; D 12 100 min, J 1700; D 11.4 90 min, J 2000: D 11.4 about 15:00.  a 0.069 at D 14, 0.075 at D 11.4.
M stays 57 and 65.  Memory below 1.5 GB.

## F11 (09:16): RT from an off state (t5 08:41)
Seeds at D 17, 16, 15 (noise 1e-12), D 14 predicted from them and solved: I expect it NOT to return to the series value to 1e-7 at D 14.

## F11 score (10:06)
As forecast: from an off state the RT solve did not return.  D 14 extrapolated from D 15, 16, 17 (3e-4 off in Delta) and D 15 interpolated from
D 14, 16, 17 (8.7e-5 off) both diverge in the second noise stage (rt/walk6, rt/test15, rt/test15b).  Seeds that start on the series solve 8e-10 to
1.6e-9 from it at D 15 to 17 with "rows" 2e-6.

## F10 score, D 14 (10:03)
50 min and J 1090, as forecast.  Run10 stopped at 10:10 during D 13 for the larger-a test t5 asked for.

## F12 (11:17): D 13 at a 0.075, rise mode
Four solves, done by 12:05.  J step (1130 to 1330) below 1e-8, M step (57 to 65) below 5e-9, a difference (0.073) below 1e-8, miss of the
six-point polynomial -1e-6 to -3e-6.  The first solve starts within 1e-4 in omega.

## F12 score (11:51)
Wrong: the first solve at a 0.075 converged to a wrong state (Delta 4.047), the next at a 0.071 diverged.  The quadratic start mixes states of
different J and a.

## F13 (11:56): D 13 from a linear start of D 14 and 15 at one a, J 890
The start solve at M 49 J 1000 a 0.069 converges in 10 min, the chain to 0.075 in 15 more, the row by 13:00.

## F13 score (14:24)
The chain reached 0.075 at 12:21, as forecast.  The row came at 14:23, not 13:00: the first M 65 solve ran 72 min at a step floor of 1e-11
under the old 1e-12 stop and was thrown away.  Delta 4.45987134973088, J step 2.9e-9, M step 9.1e-9.

## F14 (14:24): D 12 from a linear start of D 13 and 14 at a 0.075
The M 49 J 1000 solve converges from the linear start.  The row at M 57 and 65, J 1500 and 1780, is in by 15:45, with J and M steps below 1e-6
and the six-point miss between -2e-6 and -6e-6.

## F14 score (17:12)
The M 49 J 1000 solve converged to a wrong state (omega off by several percent); J 1000 is too short at D 12.  The row came at 17:11, not 15:45,
and needed J 2090, not 1780: J 1490 to 1770 moved Delta by -4.3e-6.  M step 1.2e-7 and J step 1.6e-9 as forecast; the six-point miss is -4.1e-6, as forecast.

## F15 (17:12): D 11 from a linear start of D 11.5 and 12 at J 2090, a 0.075, M 65 and 73
M 57 to 65 would be above 1e-6 (1.2e-7 at D 12, 13 times that per unit of D going down), so the row takes M 65 and 73.  M 49 J 2090 converges by
17:35.  The row is in by 20:00, Delta 5.3 (+- 0.05, a guess from the run of values), J step below 1e-6, M step 65 to 73 below 1e-6, at most 3 GB.

## F15 score (19:50)
M 49 J 2090 converged at 17:21 as forecast.  The row came at 19:49, before 20:00: Delta 5.31680007799426 (forecast 5.3 +- 0.05), J step 4.1e-8
and M step 2.1e-8, both below 1e-6.  J 2490 was too short (2090 to 2490 moved Delta by -3.1e-5), so the rise went on to 2930.

## F16 (19:56): D 10, a 0.075, 6 threads, cap 04:00 UTC
Stages: M 49 J 2930 from a degree-1 extrapolation of D 11 to 16 (omega from the six rows above), M 65 J 3500, M 65 J 4100, M 73 J 4100.
Forecast: about 3 h in all (25, 35, 40 and 75 min), Delta 5.935 +- 0.001, J step 3500 to 4100 below 1e-6 (D 11: 4.1e-8 at 2490 to 2930), at most 4.5 GB.

## F16 amended (20:15)
The D 10 solve from D 11 and 12 did not settle (3 steps, |R| 2.6e3 to 1.07e3, omega 0.973 against 1.059), stopped.  Now D 10.5 first, then D 10.
Forecast: D 10.5 settles in at most 8 steps (|R| below 10 after 5), Delta 5.605 +- 0.001; D 10 rows by about 00:30 UTC; J step below 1e-6.

## F16 score, first part (21:26)
D 10.5 (M 49 J 2930) settled in 5 steps, |R| 3.3e-9 after the 5th: forecast held.  Delta 5.60468649004024, forecast 5.605 +- 0.001: held.
D 10 M 65 J 3500 at 21:25: Delta 5.93532628891086, 4.9e-6 below the six rows above.  J step and time not yet scored.

## F16 score, end (21:58)
D 10 M 65 J 4100 at 21:56: Delta 5.93531215307321, 1.9e-5 below the six rows above; J step from 3500 is -1.41e-5.  Forecast "J step below 1e-6": failed.
Stopped there, M 73 not run.  "D 10 rows by about 00:30": no row.  Memory 3.40 GB (forecast at most 4.5): held.  Time 2 h 0 min from the first launch.
