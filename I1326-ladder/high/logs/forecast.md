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

## The harmonic cut: kf 9,9 at D 300, 360, 519 and 250 (written 06:29 UTC, before the run)
Result of the repeated kf 7: worst left-out miss 1.99e-9 (D 250), 1.46e-9 (D 300), the rest below 3.6e-10. My forecast said all below
1e-9 and a limit moving less than 2e-8: both wrong (the limit moved 1.3e-7).
From each kf 7 state, --kf=9,9 --tail=5: harmonics 9 free, the tie above from the row's own h9. D 250 is added to t5's three.
A pass with only 300, 360, 519 replaced needs kf 9 - kf 7 near -1.2e-9, -1.1e-9, +2.4e-10.
My forecast: |kf 9 - kf 7| of 1e-10 to 5e-10 at 250 to 360 and not those values, so the worst miss stays above 1e-9 and the cut at
h7 is not the cause. D 519 kf 9 may fail at the slope (gains near 1e33). Time 40 min.

## Restart check with the new solver (s kept normalized, ef3fef6e), solution 4, --shift=0.01 (written 07:28 UTC, before)
All 11 final states come back to their row's Delta within 1e-9 (D 140 to 519 with --tail=7 --kf=7, D 747 to 1291 with --tail=5 --kf=5).
The likeliest miss is D 519 to 1291, where the gains are largest. --mutate=left at D 140 fails. Time 50 min.

Scored 07:29 UTC (D 250, 300, 360): kf9-kf7 in Delta -2.34e-8, -4.14e-8, -5.88e-8, forecast 1e-10 to 5e-10: wrong by 100x.
The left-out test with these rows mixed in (--side=kf9, run/limit_side_kf9.txt) gives 1.05e-6 at D 170, rc 1: mixing truncations, no test of the cause.

## Own quotient 9 for solution 4 (written 07:32 UTC, before)
t5's forecast: each new kf 7 Delta moves by -2.3e-8, -4.1e-8, -5.9e-8 at D 250, 300, 360, to within 10%, and the worst left-out
error of the fit stays near 2e-9.
One change from t5's plan: own kf 9 solves at D 140 and 200 are added as nodes, since the quadratic from D 250 to 360 gives
q9 = 0.955 at D 74 against 1.060 there. Only D 425.1 and 519 are then extrapolated.
Mine: the q9 left-out nodes are off by at most 3e-4; D 140 to 200 move by less than 2e-8; D 519 by about -1e-7. Time 45 min.

Scored 08:48 UTC, shift 0.01: D 200 came back (7.2e-11); D 140, 170, 250 hit the step cap, D 250 then 4.2e-9 from its row;
D 300 was stopped by me. Forecast "all 11 come back" wrong. The q9 forecast (left-out nodes within 3e-4) wrong: 4.1e-4 at D 200.
## Restart of the old-solver rows D 747, 896, 1291 with --shift=1e-4 (written 08:48 UTC, before)
All three come back within 1e-9. Time 30 min. --mutate=left at D 747 fails.

## D 747, 1000, 1291 of solution 4 with its own q9 tie, kf 5,5 (written 08:50 UTC, before; t5's order)
q9 from the kf 9 states at D 250, 300, 360, q7 from the walked states nearest each D. New minus old Delta, run/move_forecast.txt:
-9.55e-8, -1.01e-7, -1.04e-7 (central: the move extrapolated from D 360, 425.1, 519; other node sets reach -1.15e-7 to -1.41e-7).
D 1000 has no old row. Gate: D 747 within 10% of -9.55e-8. A second doubt: kf7-kf5 at D 250..519 is 2e-9 to 6e-9, so a kf 5 row
may miss a 1e-9 left-out test by that much. Time 10 min for D 747, 35 min for all three.
## Solution 5, own q9 nodes: kf 9,9 at D 105, 140, 200 (written 08:50 UTC, before)
All three solve. q9 near 1.060-0.004i at D 105, falling with D as for solution 4; q9(74) = 1.060572-0.004206i. Time 20 min.

Scored 08:57 UTC: D 747 moved -9.35e-8, 0.979 of the forecast (run/move_747.txt): gate passed. Time 6 min.

## Solution 5, kf 9,9 upward at D 225, 250, 300, 360 (written 08:57 UTC, before)
All four solve (225 is put in because the kf 7 walk at 250 hit the step cap). Delta at 250 near 1.355. Time 25 min.

Scored 09:25 UTC: D 225 crawled at kf 9 for 18 min and I stopped it (scratch/s5_D225_crawl.log): forecast wrong. Now D 212 first, then as before.
