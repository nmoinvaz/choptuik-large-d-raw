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

## Why D 170 misses its left-out test (written 09:26 UTC, before)
D 170 at kf 9,9 and D 140 at kf 9,9 with ks 650 (in place of 504), in scratch. Forecast: D 140 moves by less than 2e-11 (the series
is long enough); D 170 kf9 differs from the kf 7 row by 1e-9 to 3e-9 (q9 interpolated there, no node). Time 12 min.

## The fit's K, fixed by t5 before the per-K left-out test was run (written 09:27 UTC)
K is the one of 4..7 whose worst left-out miss on solution 4's own rows is smallest, each interior D predicted from the K nearest
others; the controls 'known' and 'second' are judged at that K only. D 140 or D 170 leaves or changes only if a longer horizon
series or kf 9 moves its value by about 1e-8 in the direction the miss asks for.
Forecast: K 5 or 6 wins and D 170 still misses by 2e-9 to 8e-9, so the limit column stays empty.
Also wrong before: "without D 140 the worst miss is 1.33e-9" does not clear D 170, which is then the end point and not tested.

Scored 09:28 UTC (run/limit_K_skip519.txt): K = 6 (ok); D 170 misses by 6.8e-10, not 2e-9..8e-9 (wrong); the worst is
D 250 at 1.73e-9, so the limit column stays empty (ok). The known solution left out at K 6 on the same D: 4.2e-11.
D 519 is 5.3e-12 off the curve. With the kf 9 rows at D 140 to 360 (run/limit_K_side_kf9.txt) the worst is 1.52e-9.

Scored 09:42 UTC: restart at 1e-4, D 1291 comes back, off by 1.2e-14 (ok, 852 s). Solution 5 at D 212 crawled (|s| flat at
4e-29 to 7e-29 over more than 4 steps), stopped. D 250 next at kf 9 from fifth/D250_h5 (borrowed tie as a start only). Forecast:
solves in 15 min, Delta within 2e-6 of fifth/D250_h5's.

Scored 09:55 UTC (run/d170_test.txt): D 170 kf 9 minus its row -1.2e-9 (ok, 1e-9..3e-9); D 140 with ks 650 moves 4.6e-14
(ok, below 2e-11). Neither moves by 1e-8, so both rows stay and the fit fails.

## Solution 5 at D 82, 92, 120, 170 with its own quotient 9 (written 09:56 UTC, before)
q9 from D 74, 105, 140, 200. Forecast: all four solve, 25 min; D 170 moves from the borrowed tie by +3e-8 to 6e-8.
D 250 of the last forecast: wrong, it crawled like D 212 (scratch/s5_D250_crawl.log).

## Solution 5 at D 170, 120, 92, 82, kf 9 (written 09:59 UTC, before)
Replaces the interpolated quotient 9, whose node check failed (5.6e-4 against 3e-4). Forecast: all four solve, 20 min;
D 170 at kf 9 lies within 3e-9 of its kf 7 row with the interpolated q9.

## t5's harmonics test: solution 4 at D 250, M 48 from the M 32 row, then M 64 (written 10:10 UTC, before)
Same stages and tie as the row. Forecast: Delta moves by less than 1e-11 from M 32 to M 48 and by less than 1e-13 from
M 48 to M 64, so the harmonics are not the 1.7e-9 noise. Each solve under 30 min. Caps 60 and 75 min.
10:28 UTC: the two-stage M 48 run was stopped after 20 min without finishing its first stage (its Jacobian takes 18
times the M 32 time). Restarted as the row's last stage alone (--kf=7 --tail=7, tie from the state's own harmonic 7),
cap 100 min. Forecast unchanged for M 32 to M 48; time 60 min. M 64 may not fit before the cap.
10:42 UTC score: D 170, 120, 92 solved at kf 9 (491, 329, 445 s); D 82 did not (step cap, drifting at |s| 1e-24).
D 170 kf 9 against its kf 7 row with the interpolated q9: see run/s5_low.txt.

## Solution 5 at D 250, kf 9, from D 140, 170, 200 (written 10:42 UTC, before)
Forecast: solves in 20 min; Delta within 2e-5 of the D 250 row with the borrowed tie (fifth/D250_h5).

## More stages for solution 5 at kf 9, and a third M 32 stage for solution 4 at D 250 (written 10:44 UTC, before)
Two stages leave the tie above harmonic 9 unconverged: kf 9 rows miss the curve of the others by 4e-8 to 8e-8.
Forecast: after two more stages from their own states the last change is below 2e-9 at every D and each left-out miss
falls below 1e-8. Solution 4's third stage at D 250 moves Delta by about 1e-10. Time 45 min after D 250 of solution 5.
10:58 UTC score: M 48 solved in 27 min; Delta +9.5e-11 from the M 32 row (forecast below 1e-11: wrong; includes one
more stage of the tie, measured next).

## M 64 from the M 48 state (written 10:58 UTC, before)
Forecast: Delta moves by less than 2e-11 from M 48; 70 min; cap 150 min.

11:08 UTC score: D 250 kf 9 from the kf 9 states crawled (|s| 1.6e-29 flat, Delta drifting 1.35094 to 1.35115): wrong.
Stopped under the 4-steps rule (scratch/s5_D250_crawl2.log).

## Solution 5 at D 155 and 185, between solved rows (written 11:19 UTC, before)
D 212, 225 and 250 crawl at kf 9, so the fit of solution 5 gets its seventh and eighth points inside D 140 to 200.
Forecast: both solve with kf 9,9,9, 20 min, last change below 2e-9, and each lies within 1e-7 of the curve of the others.

11:36 UTC score: M 64 did not solve (STOP: no point at t = 0 after 128 s, fourth_M64/D250.log); rc 1. Not retried: M 32
to M 48 at the same number of stages is -4.0e-12 (run/d250_M.txt), far below t5's 5e-10. The third stage alone is +9.9e-11.

11:43 UTC score: D 155 straight to kf 9 from an interpolated start crawled (|s| flat near 1e-29, step cap): wrong
(scratch/s5_D155_direct_crawl.log). Every kf 9 row that solved started from its own D's kf 7 state.

## D 155 and 185 through kf 5 and 7 first (written 11:43 UTC, before)
Forecast: both solve kf 5,7,9,9 within 30 min; D 155 and 185 on the curve of the others within 1e-7. If kf 9 still
crawls from the same D's kf 7 state, the node idea is dropped.

11:57 UTC score: D 155 solved kf 5,7,9,9 in 14 min: right so far.

## D 212 through kf 5 and 7 (written 11:57 UTC, before)
D 155 shows that kf 5 and 7 first gets a kf 9 row from an interpolated start. D 212 and 225 were only tried straight at
kf 9. Forecast: D 212 solves all four stages within 25 min; if a stage crawls it is stopped and the fit ends at D 200.

## Step 4: two more harmonics, and M 48 (written 12:16 UTC, before)
Solution 5: kf 11,11 at M 32 moves Delta from the kf 9 row by less than 1e-9 at D 105, 140, 200 (10 min each).
M 48 at kf 9 moves D 140 and 200 by less than 1e-10, and M 48 at kf 7 moves solution 4 at D 140 by less than 1e-10
(30 to 50 min each, cap 55).

## D 250 of solution 5, asked by t5 (written 12:17 UTC, before)
The start is now extrapolated from the converged kf 9 rows at D 140 to 200 and freed to kf 7 first, in place of the
kf 5 state that crawled. Forecast: solves in 30 min, Delta within 2e-6 of 1.350936 (the degree 4 curve), and then the
worst left-out miss at K 7 is below 1e-9. M 48 of solution 5 was stopped for it, and solution 4 at D 140 and M 48 dropped.

## M 48 of solution 5, restarted 12:35 UTC beside D 250, D 200 first
Same forecast as before: M 48 at kf 9 moves D 140 and 200 by less than 1e-10, 30 to 50 min each, cap 55.
kf 11 score so far: D 105 moved -7.5e-9 and D 140 did not solve, so the 1e-9 forecast is wrong at D 105.

## D 250 score and kf 11 at D 92 and 120 (written 12:36 UTC, before)
D 250 missed: it solved at kf 7 (Delta 1.350919081867) and crawled at kf 9 for 15 min, |s| 5e-30 to 3.7e-29 with no
fall, Delta drifting to 1.35048. Stopped. Log scratch/s5_D250_from_rows_crawl.log.
kf 11 moved D 105 by -7.5e-9, more than the fit's worst left-out miss 5.09e-9 (at D 105). Forecast: D 92 moves by
1e-8 to 5e-8, D 120 by 5e-10 to 5e-9, 10 min each, and with --side=kf11 the worst left-out miss at K 6 falls below 2e-9.

## kf 11 score, and D 155 and 170 (written 12:48 UTC, before)
D 92 moved -6.6e-9 and D 120 -9.1e-9 (two stages; the last stage still moves -3e-10 to -1e-9). D 92 was forecast at
1e-8 to 5e-8 (wrong, smaller) and D 120 at 5e-10 to 5e-9 (wrong, larger). With D 92 to 120 at kf 11 and D 140 to 170
at kf 9 the worst left-out miss grew to 3.05e-8 at K 6: the rows are not cut alike.
Forecast: D 155 moves by -2e-9 to -8e-9, D 170 by -5e-10 to -4e-9, 15 min together; with D 140 also at kf 11 the worst
left-out miss at K 6 is below 3e-9.

## D 155 kf 11 with the inner solve in qd (written 12:57 UTC, before)
D 155 and 170 missed: kf 11 stalled at t ~ 1e-7 as D 140 did. M 48 at D 200 gave no point at t = 0 (rc 1).
Forecast: with --inner=qd D 155 solves within 25 min and moves by -2e-9 to -8e-9; about even odds that it solves.
Score (13:09 UTC): D 155 and 170 did not solve at kf 11, and the qd inner solve stalled the same way at D 155
(scratch/s5_D155_kf11_qd_stall.log), so both forecasts are wrong. M 48 of solution 5 gave no point at t = 0 at D 200
and D 140, so the 1e-10 forecast is untested. D 140 to 170 stay at kf 9. Table: run/step4.txt.
