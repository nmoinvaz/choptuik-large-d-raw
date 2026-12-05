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
