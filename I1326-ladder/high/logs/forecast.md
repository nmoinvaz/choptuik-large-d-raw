# Forecasts, #1326 high-D walk (mm5)

## Step 1 (written 2026-12-24 02:34 UTC, before the run)

- Run: ladder_reduce.py walk from third D 100, 120, 140 (kf 13, ks 300) to D 170, 200, 250, --kf=5,7,11, ks 504, deg 2.
- Time: 35-70 min for the three D (about 4 min a stage at 4 threads on a loaded machine).
- Result: |Delta - held row| <= 5e-9 at all three D (bar 1e-7). The mutated run stops with a nonzero exit.
- D 300 (kf 11,13): freeing harmonic 13 moves Delta by about 6e-10 (the neighbors' size), not 3.1e-9.

## Limits at D = infinity (written 2026-12-24 02:42 UTC, before step 2)

Basis: solution 3's full limit sits 1.26e-3 in Delta below its M = 7 zero and 0.14% above it in A. The known limits'
Delta steps are 1.643894, 1.496023, 1.385299 (differences 0.1479, 0.1107), and A runs 2.72, 3.67, 4.365.

| solution | Delta | range | A | range |
|---|---|---|---|---|
| 4 | 1.2962 | 1.2950 to 1.2975 | 4.942 | 4.935 to 4.950 |
| 5 | 1.223 | 1.210 to 1.235 | 5.45 | 5.38 to 5.52 |

- Solution 4: inside the verdict's window of Z2 (5e-3 in Delta, 1% in A), left-out test passes.
- Time: step 2 about 2 h (about 6 to 15 min a D), step 3 about 2.5 h.

## D 300 with harmonics to 11 then 13 free (written 03:09 UTC)
Time 5-20 min if it converges. kf 11 may crawl as at D 250; then it is stopped and reported.
Forecast: Delta moves by 3e-10 to 1e-9 when harmonic 13 is freed (the neighbors' 6e-10, not the table's 3.1e-9).

## Solution 4 without the tail, kf 5,7,9 (written 03:09 UTC)
Time 1.5-3.5 h for the eleven D. kf 7 - kf 5 and kf 9 - kf 7 below 1e-5 at every D and not growing with D.

## Solution 5, kf 5,7 from D 63, 68, 74 (written 03:26 UTC)
Time 1-2.5 h for fifteen D. kf 5 Delta at D 82 to 140 equals the stored fifth_walk states' to 1e-5.

## t5's two causes of the kf 11 crawl at D 250, scratch copies (written 03:27 UTC)
Measurement at the kf 9 state: max |S_old^-1 S_new - 1| (row-scaled) above 0.1.
(a) finer gap (scratch/lr_gap.py): no change, the stage still crawls. I accept t5's objection: the error is dt0 itself.
(b) slope stop (scratch/lr_slope.py): the stage finishes in under 8 points, Delta within 1e-10 of 1.4735911580.
Time about 20 min.
After the measurement (03:32 UTC): 0.084, below 0.1. (a) crawls like the unchanged run. (b) as written never meets 1e-3 (floor about 0.1), so its
stage stops with "the slope's refinement does not converge". Each run at most 20 steps, about 10 min.

## Horizon length, t5's point 1 (written 04:10 UTC)
Our step 1 runs used ks 504 (D <= 250) and 467 (D 300), as third_solution.csv did, not 300. Residual change x gain at D 250 and 300:
ks 300 against 500 is large (Delta above 1e-6); the run's own ks against ks + 200 is below 1e-12 in Delta, so it is not the cause of 1.2e-10 and 6.4e-10.

## Solutions 4 and 5 with a tied tail, quotient 7 from solved states (written 04:10 UTC)
--tail=5, kf 5 then 7 to D 519, kf 5 twice from D 747 (kf 7's slope does not converge there). ks >= 504.
Solution 4: kf 7 with the tail within 1e-7 of the plain kf 7 Delta at D 140 to 519, within 1e-8 from D 250. All eleven D solve, 1 to 1.5 h.
Solution 5: kf7 - kf5 below 1e-6 at every D and falling. All fifteen D solve, 1.5 to 2 h.

## t5: slope()'s floor against h, D 250 kf 11 (written 04:20 UTC)
Correction stalls at 2e-37 (2^-93, as before), 2e-41 (2^-80), 2e-44 (2^-70), 2e-47 (2^-60): rounding goes as 1/h.
max |S^-1 e| from refinement 3 below 1e-3 at 2^-80 and beyond. S agrees between 2^-80 and 2^-70 to 1e-3; 2^-60 may be shifted by truncation.
The kf 11 stage with that h still does not finish in 20 steps: S was only 8% off, which cannot make the steps shrink by 0.7 to 0.98.

## Scored 05:52 UTC: solution 4 with the tail
Kf 7 within 1e-7 of plain at D 140 to 519: FALSE, 3.2e-7 at D 140 and 3.2e-6 at D 519 (plain held junk above harmonic 7, which kf7 - kf5 did not show).
All eleven D solve: TRUE. 1 to 1.5 h: FALSE, 1 h 40 min (04:10 to 05:50).
Limit Delta 1.2962 [1.2950, 1.2975]: FALSE, 1.298614, above the range by 1.1e-3. A 4.942 [4.935, 4.950]: TRUE, 4.939749.

## t5: is the harmonic cut the cause of solution 4's left-out misses? (written 05:54 UTC, before the run)
Run: --kf=9,9 --tail=5 from the kf 7 states at D 300, 360, 519 (the second stage ties from the solved h9), refit with those three rows.
If it is the cause, the worst miss falls from 7.6e-9 to below 1e-9. The best that new values at these three D alone can give is 5.0e-10,
with changes +1.5e-9 (300), +1.7e-9 (360), -4.1e-9 (519); those are the changes a pass needs.
My forecast: changes of 1e-9 to 5e-9, worst miss 1e-9 to 4e-9, so not a pass, because the other eight rows keep ties from the plain
walks' q7 (off the row's own by 3e-4 to 2e-3, jumping from D to D). With all rows redone this way: at or below 1e-9.

## Solution 4 with a repeated kf 7 stage (written 05:57 UTC, before the run; t5: skip the kf 9 test first)
Run: --kf=7,7 --tail=5 from each D's own state at D 140..519 (stage 1 repeats the old row, stage 2 ties from its own h7);
--kf=5,7,7 at D 747, 896, 1291. The old quotient tables, so only the tie of the second stage differs.
Forecast, Delta: the second stage moves each row by 1e-9 to 1e-8 (less than 2e-8 everywhere).
Forecast, left-out misses (now 0.6 to 7.6e-9): every D from 170 to 519 falls below 1e-9, the worst of these near 4e-10.
747 and 896: below 1e-9 if 747, 896 and 1291 all solve kf 7. I give that 1 in 3 (the slope's floor at h = 2^-93). If they do
not, those rows keep the interpolated tie, the misses at 519 to 896 stay at 1e-9 to 5e-9, and the test still fails.
Limit: Delta and A move by less than 2e-8 from 1.2986139802 and 4.9397487471. Time: 50 min to D 519, 45 min for the rest.

## Solution 5 walk restarted at D 105 (written 06:14 UTC)
From fifth_walk/D74 and fifth/D82, D92 (one state per D now). All D to 519 solve with --kf=5,7; 747 and up solve kf 5.
Time 1.5 h.
