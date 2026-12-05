# I1177-win2/below216: predicted stage times of each step, written before its run (the log is read at twice each)

## Step 1, D 206.0 (degree 2, KMAX 23, 4 threads, win2 beside D 100000 at BelowNormal)

Basis: mm5's P3 at 4 threads (guess + jump 13 s, ks gate + h5-h11 759 s, h13 428 s, tail h13 to h23 at M 48 3594 s, k* 549 s, total 5343 s = 89 min), grown by 1 + 0.0063 (216.13 − 206) = 1.064, times win2's factor 1.0 to 1.15
(win2 at 3 threads ran 90 to 99 min at D 253 to 260 against mm5's 4 threads 91.8 beside other jobs; the factor at 4 threads is unmeasured). The sentinel `watch_below216.sh` wakes at twice each figure.

| stage | predicted | 2x limit |
|---|---|---|
| guess + jump | 15 s (step 0's guess and jump took 16 s) | 60 s (the watcher's floor) |
| ks gate + h5 to h11 (rls) | 14 min | 28 min |
| h13 at M 32 (rls13) | 8.5 min | 17 min |
| tail h13 to h23 at M 48 | 66 min | 130 min |
| k* stage | 10.5 min | 22 min |
| whole job | 100 min (95 to 110) | 200 min |

Guess distance: −2.93e-8 (the model), stop if the recorded guess is off the converged jump by more than 2.9e-7 or the jump does not converge. B1 |direct − C| ≤ E = 1.0187938315024635e-17, C 1.693616144903736113642057552040350077554,
predicted share of E 0.076 to 0.078 (|direct − C| 7.8e-19 to 8.0e-19); B2, B3 as in `../step3/plan_below216.md` section 5. c23 model 7.1e-26 (cap 1e-25 not reached: KMAX 23).
Sources (M 32 h13 states): P3 `release_ls_h13_D216.1312.npz` (blob 3dd11cbb), P2 `..._D228.1312.npz` (c49818ae), P1 `..._D245.6366.npz` (364bdd67).

## Step 1 actual (D 206.0, 4 threads): 15:47:20 to 17:04:34 UTC, 77.2 min

guess + jump 14 s; ks gate + h5-h11 10.3 min (predicted 14); h13 6.7 min (8.5); tail 51.8 min (66); k* 8.1 min (10.5); total 77.2 min (100): 0.77 of the prediction at every stage, none late.
direct − C −8.06e-19 = 0.0791 E (predicted band 0.076 to 0.078); err_sum 6.44e-20; c23 −7.02e-26 (model 7.14e-26), r 0.00753; the guess 2.9292e-8 off (model 2.93e-8).

## Step 2, D 196.0 (degree 2, KMAX 23, 6 threads: the one later step at 6, to measure the scaling), written before the run

Sources (M 32 h13): D 206.0 (blob 9c457c5b), P3 (3dd11cbb), P2 (c49818ae). Guess distance with D 206's real Delta: −2.9294e-8 (limit 2.93e-7). C 1.696119945010719994220678571260734638682, E 2.5410962020015883e-17, predicted share of E 0.098 to 0.101
(the log-log slope of the share against 250 − D is 1.04, 1.13, 1.18 over the four solves; |direct − C| 2.5e-18 to 2.6e-18). c23 model 9.0e-26 (the model read 1.7% high at D 206; the cap 1e-25 is 12% above it): KMAX 23, h25 if the kmax rule says so after h23.
Stage times: step 1's actuals grown by 1 + 0.0063 (206 − 196) = 1.063, as at 4 threads: guess + jump 15 s, ks gate + h5-h11 11 min, h13 7 min, tail 55 min, k* 8.5 min, total 82 min at 4 threads; at 6 threads the scaling is unmeasured
(0.65 to 1.0 of that: 53 to 82 min). The sentinel's 2x limits are twice the 4-thread figures (22, 14, 110, 17 min; job 165 min), so a 6-thread run inside them is not late; the point of this step is the measured ratio to 82 min.

## Step 2 stopped at its ks gate, 17:08:26 UTC (job rc 6), before any stage after the jump

D 196.0, 6 threads: the guess (2.9294e-8 off, as modelled) and the jump (3 iterations) ran; the downward ks gate stepped up six times from KS0 = 230 (ks 230 to 830) and ended without a ks meeting the bar: 630 to 730 3.7e-56, 730 to 830 2.3e-64 against the bar 1e-64 ("gate none"). `ks_gate.py`'s default is 6 tries. The change falls by about 6e-9 per 100 of ks, so the next try (830 to 930) is of order 1e-72: the gate lands at ks 830.
At D 206 the gate met the bar at its sixth try (ks 740, 3.45e-65); below it the sixth is not enough. The bar and the step are the recipe's; only the cap of the search changes: a third edit of the tools copy, `--tries ${TRIES:-6}` (tools_deg/ladder_new.sh blob 3367a6f7; it less its three edits is the pinned 3039e5b9, checked by run_point_deg.sh through revert_tools_copy.py), TRIES=10 for D 196.
The converged jump is kept (ladder_new.sh reuses it); the first try's folder is in `D196.0_first_try`. The step is restarted at the gate; the predictions above stand (the stages after the gate have not run).

## Step 2 actual (D 196.0, 6 threads, TRIES 10): 17:11:37 to 18:06:40 UTC, 55.1 min (the jump kept from the first start: its 14 s are not in it)

ks gate + h5-h11 7.5 min (17:11:39 to 17:19:09), h13 4.3 min (to 17:23:28), tail 37.4 min (to 18:00:53), k* 5.8 min (to 18:06:40). Against step 1's 4-thread actuals grown by 1.063 (82.1 min predicted at 4 threads): 0.67 of it, stage by stage 0.66, 0.60, 0.68, 0.67; 4/6 = 0.667. The scaling from 4 to 6 threads is linear at this size.
direct − C −2.5915e-18 = 0.1020 E (predicted band 0.098 to 0.101: 1% above its top); err_sum 5.31e-20 (err_xcheck_M 5.31e-20); c19 +4.41e-21, c21 +3.19e-23, c23 −8.70e-26 (model 9.0e-26, 3.3% high), r 0.00724; kmax 23 suffices at D 196, h23 took no step. Guess −2.9294e-8, as modelled. Log-log slope of the share against 250 − D: 1.05, 1.09, 1.19, 1.24 (one more each solve).

## Step 3, D 187.5 (degree 2, KMAX 25, TRIES 10, 4 threads, as ordered; the scaling is measured), written before the run

Sources (M 32 h13): D 196.0 (blob a6911992), D 206.0 (9c457c5b), P3 216.13125 (3dd11cbb). Guess distance with D 196's real Delta: −2.6923e-8 (limit 2.69e-7). C 1.698455386500742262317076686319794243689, E 5.591e-17.
Predicted share of E 0.120 to 0.125 (slope 1.2 to 1.3 from 0.1020 at 54 below 250): |direct − C| 6.7e-18 to 7.0e-18; err_sum 4e-20 to 7e-20 (bar 1e-19); gate ks about 920 (KS0 220, TRIES 10 reaches 1220).
c23 model 1.066e-25 from D 196's value (1.081e-25 from D 206's): above the cap 1e-25, so h23 takes a full step and h25 is the released harmonic; KMAX 25.
Stage times at 4 threads = D 196's 6-thread actuals / 0.67 x 1.054 (growth over 8.5 of D): guess + jump 20 s; ks gate + h5-h11 12 min; h13 6.8 min; tail 68 min (the h15-h21 part 57 min, the h23 step and h25's check 11 min); k* 9.5 min; total 97 min (start 18:09, end about 19:46 UTC). The sentinel's 2x limits (22, 14, 110, 17 min; job 165) stand.
After it: D 179.5 (sources D 187.5, D 196, D 206; KMAX 25, TRIES 10), then the report.

## Step 3 actual (D 187.5, 4 threads, KMAX 25, TRIES 10): 18:09:21 to 19:44:10 UTC, 94.8 min (predicted 97)

guess + jump 14 s; ks gate (820) + h5-h11 10.9 min (12); M 32 h13 16.0 min (6.8: 6 outer steps, D 196 and D 206 had 3; the I1220 side runs overlapped it for 18:20 to 18:36, the contention share is not separated); tail 59.3 min (68); k* 8.6 min (9.5).
direct 1.698455386500742255428141775780489119411, C 1.698455386500742262317076686319794243689: direct - C -6.889e-18 = 0.1232 E (predicted 0.120 to 0.125); err_sum 4.662e-20 (predicted 4e-20 to 7e-20); final od F 9.5e-53;
c19 +4.94e-21, c21 +3.45e-23, c23 -1.050e-25 (model 1.07e-25), h23 took one step, h25 released; guess -2.6924e-8 as modelled. All bars pass; the controls fire (Delta + 1e-16 fails B1, F x 1e20 fails B2a, guess x 1e3 fails G).
Against the #1206 formula (K 48): direct - 1.698455386500742255475187 = -4.705e-20 = -1.009 err_sum; against K 56 (K 48 - 4.2e-20): -5.0e-21.
Share trend vs 250 - D: 0.0066, 0.036, 0.058, 0.079, 0.102, 0.123 at 4.4, 21.9, 33.9, 44.0, 54.0, 62.5; log-log slope 1.05, 1.09, 1.19, 1.24, 1.41.

## Step 4, D 179.5 (degree 2, KMAX 25, TRIES 10, 6 threads), written before the run

Sources (M 32 h13): D 187.5 (blob fbc83c55), D 196.0 (a6911992), D 206.0 (9c457c5b). Guess distance with D 187.5's real Delta: -2.7297e-8 (limit 2.73e-7). C 1.700852723883173495809261044863463083058, E 1.190e-16.
Predicted share of E 0.14 to 0.15 (slope 1.3 to 1.5 from 0.123 at 62.5 below 250): |direct - C| 1.7e-17 to 1.8e-17; err_sum 3.5e-20 to 6e-20; gate ks about 830 to 870. c23 model 1.30e-25 (D 187.5's -1.050e-25 scaled by (187.5/179.5)^4.584 = 1.22: 1.28e-25), above the cap: h23 takes a full step, KMAX 25.
Stage times at 6 threads = step 3's 4-thread actuals x 0.67 (measured 4 to 6 threads) x 1.05 (growth over 8 of D): guess + jump 12 s; ks gate + h5-h11 7.7 min; M 32 h13 4.8 to 11 min (3 to 6 outer steps); tail 41.7 min; k* 6.0 min; total 61 to 67 min, 64 central (start about 19:55, end about 21:00 UTC).
D 150's run beside it (6 threads, below) and D 100000 put 19 of 20 logical processors to work: a slowdown of up to 15% is possible (73 min). The sentinel's limits stand (22, 17, 110, 17 min, 2x); the job cap is 165 min.
After it: the report, and I stop (t5's order).

## D 150.0 tail and k* from the chain-started h13 state (I1220-win2/D150.0_chain_rls13, 6 threads), written before the run

Criteria: I1220-win2/criteria.md sections 10 to 12 (pushed 3486d0a44). Start: ladder_tail_1220.sh 150.0 146 6 ... 48 25 at the chain-started h13 state (Delta 1.71186702661391502261), KMAX 25 (c23 model 3.1e-25).
Tail = step 3's 59.3 min x 0.67 x 1.2 (growth over 37.5 of D, taken at 0.5%/D after step 3's tail ran 13% under its 0.63%/D prediction) = 47.7 min; k* 8.6 x 0.67 x 1.2 = 6.9 min; total 54.6 min (45 to 65) at 6 threads, 82 min if only 4 were free.
Predicted final Delta 1.7118670266139148 +- 5e-17 (the h13 state's 1.7118670266139150226 and the tail's shift -1.3e-16 to -2.3e-16 as at D 206 and D 196); #1206 formula (K 48) 1.711867026613914796452512, K 56 1.7118670266139137964; fit C 1.711867026613915345829887, E 2.2654e-15.
B1 share |direct - C| / E: about 0.2 (the final minus C of 4e-16 to 1.7e-15 is 0.2 to 0.8 of E: the fit's extrapolation to D 150 is untested; B1 may fail). err_sum 3e-20 to 6e-20 (bar 1e-19).

Correction to the D 150 paragraph above (written before its run, 19:50 UTC): the predicted final Delta 1.7118670266139148 against C 1.7118670266139153458 is |direct - C| = 5.5e-16 +- 5e-17, 0.24 E (E 2.2654e-15); B1 passes by a wide margin if the prediction holds. The sentence "4e-16 to 1.7e-15 ... 0.2 to 0.8 of E" is replaced by this.
D 179.5 started 19:45:36 UTC at 6 threads; its guess is -2.7297e-8 off (model -2.7297e-8). D 150's tail starts next, 6 threads, 19:5x UTC.

## Step 4 actual (D 179.5, 6 threads, KMAX 25, TRIES 10): 19:45:36 to 20:47:40 UTC, 62.0 min (predicted 64)

ks gate + h5-h11 9.1 min (7.7); M 32 h13 6.5 (4.8 to 11); tail 40.6 (41.7); k* 5.7 (6.0). D 150's chain-started run beside it at 6 threads and D 100000: no slowdown beyond the predicted 15%.

## D 180.0 by two methods (I1220-win2 criteria sections 13 to 15, pushed 4182138d6), 6 threads each, started together at 20:5x UTC; written before the runs

Both beside D 100000 (about 7 logical processors): 19 of 20 busy, as D 179.5 and D 150 were; commit headroom 30 GB.
Walk (D180.0_walk): the pipeline as D 179.5, sources D 179.5, 187.5, 196 (h13 states), guess 5.3e-10 above C; stages 62 min x 1.1 (contention with the other run) = 68 min (60 to 78): gate + h5-h11 10 min, h13 7 min, tail 45 min, k* 6 min.
Chain (D180.0_chain): the converged jump kept (X_D180.0, 2 iterations, start 1.2e-14); gate + h5-h13 at the second test's ratio to the walk (22.7/17.0 = 1.33): (9.1 + 6.5) x 1.33 x 1.1 = 23 min; tail 45 min; k* 6 min (D 150's took 0.9 min: a re-converge is needed only when gain x F > 1e-27): 74 min (65 to 85).
Both end between 21:55 and 22:15 UTC. C 1.700696732542635977827572257878582444048, E 1.1344e-16; share of E 0.15 to 0.16 for each (the walk's 0.123 at D 187.5 and the slope 1.4); err_sum 3.5e-20 to 5.5e-20 each; bar of the rule about 7e-20 to 1.1e-19; the difference between the two predicted under 1e-21.

D 179.5 result (graded after the D 180 pair's launch): direct 1.700852723883173478566077830762556148487, C 1.700852723883173495809261044863463083058: -1.724e-17 = 0.1449 E (predicted 0.14 to 0.15); err_sum 1.203e-20 (predicted 3.5e-20 to 6e-20: a third of it; err_xcheck_M 1.199e-20);
final od F 4.5e-53; gate 810 to 910 6.95e-71; guess -2.7298e-8 as modelled, 3 iterations; c19 +5.53e-21, c21 +3.72e-23, c23 -1.261e-25 (model 1.28e-25), h23 one step, h25 released. All bars pass; controls fire (Delta + 3e-16 fails B1: the walk's 1e-16 stays within E = 1.19e-16, F x 1e20 fails B2a, guess x 1e3 fails G).
#1206 formula (K 48) 1.700852723883173478662129: direct - formula = -9.605e-20 = -7.98 err_sum; against K 56 (K 48 - 8.6e-20): -1.005e-20 = -0.84 err_sum.

## D 180.0 by two methods: actual (grade_pair.txt in I1220-win2)

Walk 20:48:27 to 21:47:47 UTC, 59.3 min (predicted 68); chain 20:48:27 to 21:43:46, 55.3 min (predicted 74): gate + h5-h13 15.6 min (23), tail 34.8 (45), k* 4.9 (6). The walk: gate + h5-h11 6.5, h13 7.9, tail 39.3, k* 5.5. The second test's +33% for the chain-started h5-h13 stages (22.7 against 17.0 min) was not repeated: 15.6 min against the walk's 14.4 (+8%).
|Delta_chain - Delta_walk| 1.445e-37, bar 6.677e-20, PASS; err_sum 3.338e-20 each (predicted 3.5e-20 to 5.5e-20); share of E 0.1435 (predicted 0.15 to 0.16). direct - K 48 -9.19e-20 = -2.75 err_sum, direct - K 56 -9.7e-21 = -0.29 err_sum.
Note before the D 100 launch (21:48 UTC): the D 100 prediction's sentence that the M shift "crosses zero near D 183 and grows in magnitude below" rested on D 179.5 and D 150; D 180.0 (-3.33e-20) is not on that line (D 179.5 is -1.20e-20), so the M shift is not a smooth trend and the linear extrapolation to D 100 (-4e-19) is weaker than I wrote. The prediction text stands as pushed (07a0d806c); the range 1e-19 to 5e-19 is probably too high, and B3 may well pass at D 100: unknown.
D 100.0 started 21:48:56 UTC at 6 threads beside D 100000, as predicted before the launch (07a0d806c): 58 min, end about 22:47.
