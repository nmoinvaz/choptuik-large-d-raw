# gap count (#1326): forecasts, each written before its run

## Pilot (written before the start)
30 points over A 1.75-3.75, w 1.1-1.7, third_zero at rho 0.12 and 0.15, argcount at xi1 0.2 and 0.17, 6 processes.
Forecast: third_zero values at least 27 of 30 at rho 0.12, about 60 s a point; argcount at 0.2 gives no value at a
fifth or more of the points; the whole pilot takes 20 to 60 minutes.

## Known answer (written 01:40 UTC, before its start)
One ZERO cell at the second zero, |winding| 1; two with the plant; located within 2e-6 of hier.py's (3.770595, 1.128593)
at rho 0.12 and 0.10. 15 points and two locates on 3 processes: 10 to 20 minutes.

## Gap 1, A 1.65-3.95 x w 1.05-1.80 (written 01:40 UTC, before its start)
Zeros: exactly 1, the second solution's (3.7706, 1.1286). No zero off the ladder. Unresolved area under 1%.
Points: 384 base, under 100 midpoints. About 40 s a point on 6 processes: 45 to 75 minutes.

## Gap 2, A 5.45-7.05 x w 1.00-2.20 (written 01:40 UTC, before its start)
Zeros: 2 or 3, the ladder's fifth (A near 5.5), sixth (A near 6.0) and perhaps seventh (A near 6.4). None off the ladder.
Unresolved area under 5%, with the risk at A above 6.5, where the integrator's noise is untested.
Points: 425 base, under 250 midpoints. 40 to 80 s a point on 6 processes: 60 to 150 minutes.

## Scores (written 02:11 UTC)
Pilot: third_zero 30 of 30 valued at both radii (forecast >= 27), median 39 s (forecast 60 s); argcount valued 4 of 30 at
xi1 0.2 and 13 of 30 at 0.17 (forecast: a fifth or more without a value); 55 minutes (forecast 20-60).
Known answer: PASS as forecast, located within 2.7e-8 of hier.py; 20 minutes (forecast 10-20).

Gap 1 score (written 02:51 UTC): as forecast, one zero, the second solution's; no unresolved area; 424
points; 40 minutes (forecast 45 to 75, 02:11 to 02:51 UTC).

## Gap 2 at xi1 0.12: stopped (04:22 UTC 24 Dec)
Base grid nearly done at about 04:20 (forecast "60-150 min" for the whole count). Not scored: the tuned sheet at
xi1 0.12 oscillates in A above about A 6.2, w 1.3 (C3 alternates between columns 0.1 apart), and the radii give
different sheets (A 6.65, w 1.4: C3 0.0458 / 0.0037 / 0.0040 at rho 0.10 / 0.12 / 0.15; 256 bits, 1e-36 and start
radius 0.06 give the same). Kept in gap2_r012/. Forecast for the probe: rho 0.15 or above gives a smooth sheet.

## Probe, scored (04:26 UTC)
Radius 0.15 at A 6.45-7.05, w 1.4: C3 4.55, 4.30, 4.02, 3.76, 3.49, (6.95 not probed), 2.94 e-3, smooth; 0.12 is
off it by up to 6e-4, alternating. 0.18 and 0.20 were stopped: step size 1e-5, over 290 s per integration leg.

## Gap 2 at xi1 0.15: forecast, written before the start
Zeros: 2 or 3 (ladder zeros 5, 6, perhaps 7), none off the ladder. 425 base points and under 300 midpoints.
Time 90-180 min on 6 processes. The corner at A > 6, w > 1.8 may fail the sheet test or stay unresolved: at both
radii C3 falls steeply there (A 6.65, w 2.2: -0.031).

## Gap 2 base grid scored, and the rest (written 07:28 UTC, before its start)
Base grid: 329 of 425 points valued, 182 min to the stop (forecast 90-180 for the whole count). No ZERO cell yet.
The corner A >= 6.4, w >= 1.775 stalls at xi1 0.15 and is left out. Forecast: 1-2 h more for the front and midpoint
rounds, 600-1500 points; one or two ZERO cells, at the ladder zeros 5 and 6; unresolved area 25-40% of the box.

## Front rounds scored (09:34 UTC); midpoint round 1 forecast
Front: base points valued 329 -> 343 of 425, three rounds, 1 h 50 min; five tunes stopped at the 900 s limit
((6.35, 1.8) three times, (6.55, 1.75) twice). Midpoint round 1: 573 points, 90-150 min on 6 processes; a second
round of similar size may follow.

## Zero off the table in gap 2: M = 3 found, M = 5 and 7 forecast (13:27 UTC)
M = 3: (5.689113, 1.653483) at xi1 0.15 and 0.12. Forecast: it goes toward solution 5 limit (5.44, 1.34), moving
down in both A and w, and passes #1027 rule; M = 5 takes 1-2 h, M = 7 2-4 h.

## M = 5 boxes (t5) forecast, written 13:28 UTC before their start
Box 1 (A 5.43-5.49 x w 1.335-1.395, 9 points): winds +1 around dh370 zero. Box 2 (A 5.57-5.81 x w 1.53-1.77, 25 points):
winds 0, so gap 2 zero (5.689, 1.653) is solution 5 at M = 3. Time: 20-30 min a point, box 1 1 h, box 2 2-3 h.

## Box 1 scored (16:21 UTC): PASS, winds +1 in the fifth zero's cell, plant counted (101 points, ~1.6 h after the boxes started)

## Box 2 at rho 0.12 stops at w >= 1.71 (16:20 UTC): arc step 1.4e-7 after 89 min, the path singularity
Pilot (5.63, 1.71) at rho 0.10 and 0.15, forecast: at least one converges in 5-10 min. Then box 2 is re-tuned whole at
that radius (45 points, about 2 h on 2 processes); forecast: winds 0.

## Replan 17:29 UTC: other jobs fill the 20 cores since ~16:30, and nice had left my tunes at idle priority (starved)
Box 2 at rho 0.10, restarted on 5 processes from its own 0.12 tunes, ring first: ring (24 points) by 18:10, all 45 by
18:40; forecast: winds 0. Gap 2: only the ~105 midpoints at A <= 6.05, 1 process then 6, done by 19:45; the A > 6.05
midpoints are left out.

## Box 2 scored (18:41 UTC): winds 0, 65 points, 32 cells all CLEAR, as forecast; 1 h 12 min after the restart

## Final score (19:13 UTC)
Gap 2's midpoints at A <= 6.05 done 19:06 (forecast 19:45); 0.00125 of that part stays open, all at A 6.01-6.05, where
tunes do not converge.
