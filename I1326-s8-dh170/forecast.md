# Forecasts, I1326-s8-dh170 (times UTC)

## F1 2026-12-26 02:06 control, solution 8 at D = inf, M 33 J 170, started from the M 25 J 210 start, 5 threads
Forecast: 2 to 4 Newton steps, 3 to 15 min. Delta within 1e-5 of 1.0757193 (main's M 41 J 98 row has 1.07571926).

## F1 scored 02:09
Control: M 33 J 170, D = inf: 5 steps, 194 s at 5 threads (user 261 s: threads help by 1.3 only, so jobs run at 1 thread each),
omega 5.840915666430269, Delta 2 pi/omega = 1.0757192307; main's M 41 J 98 row has 1.07571925561, diff -2.5e-8 (forecast: within 1e-5, met;
forecast time 3 to 15 min, met at 3.2 min).

## F2 2026-12-26 02:11 precision at D = inf, M 25 33 41 49 x J 170 210 250 (12 solves, 5 at a time, 1 thread each, from the M 33 J 170 state)
Forecast: M 33 J 170 takes about 4.3 min of one thread. Cost per step grows about as M^2 J (elimination over J powers of 2K harmonics blocks),
so M 49 J 250 about 4.3 x (49/33)^2 x (250/170) = 14 min or more. All 12 done in 25 to 45 min. Memory under 2 GB per job.
Delta steps: M 25 to 33 about 1e-6 to 1e-5, 33 to 41 about 1e-7 (the main row: M 33 to 41 is 2.5e-8), 41 to 49 under 1e-8; J 170 to 210 under 1e-9.

## F2 scored 03:09 (D = inf grid, 12 solves from 02:25, 5 at a time, 1 thread each)
All 12 converged, 4 to 5 steps. omega does not depend on J at all at D = inf: the same 16 digits at J 170, 210, 250 for each M.
omega: M 25 5.840883775800060, M 33 5.840915666430269, M 41 5.840915531222065, M 49 5.840915531338471.
Delta steps (Delta = 2 pi/omega): 25 to 33 -5.9e-6 (forecast 1e-6 to 1e-5: met), 33 to 41 +2.5e-8 (forecast ~1e-7: lower), 41 to 49 -2.1e-11.
Seconds at one thread beside 4 others (wall): M 25 167 to 345, M 33 240 to 450, M 41 658 to 1384, M 49 1089 to 1743 (J 170 to 250).
Forecast M 49 J 250 14 min: took 29 min (missed). Memory: 135 MB maximum seen early (forecast under 2 GB: met).
The wait on grid.log 02:11 to 02:25 watched a log that nothing wrote (relative path in gridjob.sh): 14 min lost.

## F3 2026-12-26 03:10 precision at D 56 (M 25 33 41 49 x J 170 210 250, three chains, one per J, from the start state D56 M25 J210, 1 thread each)
Forecast: at D 56 a row has 2 to 3 times the decades of growth and the solve takes 2 to 3 x the D = inf time at equal M, J: M 25 10 min, M 33 15 min,
M 41 40 min, M 49 70 min, so a chain takes about 2.2 h at one thread (less when the 5 cores are not shared). Delta steps at D 56: 25 to 33 3e-4 (t4d: 2.3e-4 at D 50),
33 to 41 2e-6, 41 to 49 3e-8 to 1e-7, J 170 to 210 under 1e-8, J 210 to 250 under 1e-9.

## F4 2026-12-26 03:12 nodes at D 127.92 and above plus held-out D 300 (7 D), two parts of one thread each, (M 33, J 130), (M 41, J 130), (M 41, J 170)
Started on t5's order before the D 56 grid ends, with M 41 J 170 the node value (t5 hc, 03:12). Replaces a first start at M 41 and 49 that ran 2 min and was killed.
Forecast: 12 to 20 min per D (at D = inf: M 33 J 170 4 min, M 41 J 170 11 min at one thread beside four others), so 7 D on two parts take 1 to 1.5 h, done by 04:30.
Steps: M 33 to 41 at D = inf is 2.5e-8, so each node's M step about 1e-8 to 1e-7 (a gap against ladder_nodes's J 130 at D 128: J step 130 to 170 about 1e-7, guess).

## F4 scored 03:50 (killed: t5's order of 03:40 replaced it)
At 03:12 to 03:48 the node jobs and the D 56 chains ran at nice 19, not 12: ladder_n.py's solve adds `nice -n 10` to the nice 12 I started with, and the machine's load was 22 on 8 cores.
M33 J130 solves took 440 s (D inf) and 1812 s (D 2668.2), M 41 J130 at D inf 1777 s; the D 56 chains had not finished one M 33 solve in 31 min. Forecast 12 to 20 min per D: missed 3 to 5 times.
Fix: my python runs at nice 0 now, so the solver is at nice 10 (t5 03:40).

## F5 2026-12-26 03:53 one solve per node (nodes2.py: M 41, J 170, J 210 below D 80; 3 workers) and the D 56 chain at J 210 (M 33, 41, 49)
t5's rule: one solve per node, extra M 33 at D near 100 and D = inf, at D 56 M 41 J 210 plus the J step.
Forecast at nice 10 under load 20: one M 41 J 170 solve from a polynomial guess 15 to 35 min (at 02:25, nice 19 equivalent... 11 min at J 170 one thread beside 4 of mine), J 210 below D 80 25 to 50 min;
12 nodes + 3 held + the M 33 at D 96.5 = 16 solves on 3 workers = 6 rounds of about 30 min = 3 h; ready about 07:00. D 56 chain: M 33 20 min, M 41 50 min, M 49 80 min.

## F6 2026-12-26 04:15 (written before the result): M 41 to 49 step at D 67.2623, J 210 (t5 04:05: M 49 for every node if the step is above 1e-7)
Solution 9 steps +2.7e-6 at D 64, solution 7 about 1e-7 or less at M 41 to 49 (its 33 to 41 is 1.9e-6 at D 56); solution 8 lies between.
Forecast: step +3e-7 to +3e-6 (above 1e-7, so every node goes to M 49). Seconds of the M 49 solve at D 67 J 210 from the M 41 state: 40 to 90 min at load 19 and nice 10 (M 41 J 210 from a guess: 25 to 50 min).
