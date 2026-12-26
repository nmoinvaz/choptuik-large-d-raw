# Forecasts and scores (#1326, solutions 10 and 11). Times from date -u.

## F1: walk of solution 10, M 25 J 210, D = inf to 50, 3 threads, below-normal (2026-12-26 03:50)
Forecast: about 10 points, 1.5 to 6 min each on the loaded machine, done in 20 to 60 min. Every point is taken (miss below 0.4%), D 50 is reached.
Score F1 (04:01): wrong. A first step of 0.002 cannot be taken: from D = inf the constant predictor misses by 4.6e-2 at D 1002 and 1.2e-1 at D 502.
Restarted with --dx=0.0001. D = inf took 46 s, D 1002 116 s, D 502 414 s (far start).

## F2: the same walk with a first step of 0.0001 (2026-12-26 04:01)
Forecast: the step grows to its cap 0.003 within about 6 points; about 16 points to D 50; 1 to 4 min each; done in 30 to 70 min.

## F3: walk of solution 10 from D 92 to 50 with a rising from 0.0216 to 0.029 (M 25 J 210, 1 thread, 2026-12-26 05:06)
Forecast: about 8 points (stops 78, 65), 2 to 8 min each, done in 20 to 60 min; every miss below 0.4%; A falls smoothly, staying about 3.5% above solution 9.
Score F3 (05:19): wrong. The first step D 92 to 78 diverged (residual 1.9e38): a moved 9.5% at once and the re-expanded start carried
garbage above power 100. Fixed: a moves at most 4.5% a step and the powers above 100 start at zero.

## F4 (2026-12-26 05:19)
walk10b again (1 thread): steps of about 4% in a, 9 to 12 points to D 56, 3 to 8 min each, done in 40 to 90 min, every miss below 0.4%.
nodes10 at D = inf, 2668.2, 682.33, 314.917, 186.746, 127.92, 300 (2 jobs, M 41/49, J 210/250): 12 to 20 min a node, done in 45 to 75 min;
M step below 1e-8 at D >= 180 and below 1e-7 at D 128.
Score F4 walk (06:07): right down to D 56 (8 points from D 92, 170 to 320 s each, largest miss 8.9e-4). D 50 missed by 5.2e-2
with a held at 0.029 below D 56; the walk was stopped there.

## F5: M and J ladder at D 56, a = 0.029 (M 25..57, J 210 and 250, 1 thread, 2026-12-26 06:07)
Forecast: M 41 to 49 moves Delta by 1e-8 to 1e-6; M 49 to 57 below 1e-8; J 250 moves it below 1e-8; 60 to 100 min.
Score F5 (06:45): wrong. J 210 at a = 0.029 is 6.3e-5 short at D 56 (M 41); the ladder was stopped. t5 then gave solution 9's settings.

## F6: low-D nodes of solution 10 at a = 0.028, M 49/57 (2026-12-26 06:45)
Forecast: D 78.3027 meets 1.610103149 and D 67.2623 meets 1.714629589 to 1e-6; M step below 1e-6 at D 67, below 1e-7 at D 96;
J step 210 to 250 below 1e-8 at D 78; 40 to 70 min a node on one thread.
Score F4 nodes (07:03): D >= 128 done; 12 to 34 min a node; M step 1.2e-9 to 1.4e-8 at D >= 300 (as forecast), 3e-8 at D 187 and
128 (forecast below 1e-8 at D >= 180: wrong there).

## F7: walk of solution 11, inf to D 56 (M 25 J 210, 1 thread, 2026-12-26 07:03)
Forecast: about 22 points, 60 to 300 s each, done in 60 to 100 min; every miss below 0.4%; A stays about 4% above solution 10.

## F8: low-D nodes with the a step at M 33 (2026-12-26 07:41)
Forecast: D 96.5449, 78.3027, 67.2623, 74, 100 done by about 11:30 UTC; D 57.1163 and 56 by about 11:30 UTC.
Score F8 (07:57): superseded. t5 gave a double-double build; it met the stored D 96.54 value to 8e-25 in 65 s against 895 s. All jobs moved to it.

## F9: everything left of solution 10, and the walk of 11, with ladder_newton_dd (2026-12-26 07:57)
Forecast: the low nodes of 10 done by 09:00 UTC, walk 11 to D 56 by 08:30 UTC.

## F10: M and J ladder of solution 10 at D 56 with ladder_newton_dd (2026-12-26 08:26)
Forecast: at J 350, M 57 to 65 moves Delta by 5e-8 and 65 to 73 by 2e-9; J 350 to 400 by below 1e-9; 20 to 30 min.
