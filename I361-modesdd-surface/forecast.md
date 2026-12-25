# Forecasts (times are wall clock on surface-laptop-4, one thread a process)

## Step 1, cost (measured, cost.log, 2026-12-24 23:41 UTC)

Block (J, M): N = (J+1)(M+1) = 1952, 2806, 3726; the matrix has complex order 2N.

- dd_solve: 0.3 s at n = 1000, 2.4 s at n = 2000 (0.29 GB peak). At n^3, the real form of the complex block at (80,45), order 14904, would take about
  17 minutes and more than 6 GB: over the 4 GB budget. So no full double-double LU of the large blocks.
- Route: the k-block is diagonal, so k = Q h/(D2 + z) and the solve has order N+1; a float64 LU of it, with residuals of the unreduced system in double-double,
  refined until the correction stalls. Cost at (80,45): matmul 9 s + LU 3.3 s a factorization, dd matvec 0.3 s. No block should take 40 minutes.

## Step 2, written 2026-12-24 before any double-double eigenvalue

The main doubt is the center, not the arithmetic: solution 3's center has |F| = 1.9e-12 and a truncation tail of about 1e-17 at J 130, M 121.

- Solution 1, (40,21)-(60,31): errors of 0, 1, 2 fall from 1e-11..7e-10 to the center's and the cut's level, 1e-12 or less. 40-50% that they stop near 1e-10
  (the center's own error).
- Solution 3, errors of 0, 1, 2 with the stored center: I expect 1e-7 to 1e-4, not dd level. Chance that all are within 1e-6 at (60,45) and (80,45): 50%.
  If not, the center has to be refined and the runs repeated.
- Count of solution 3: 7 at every block (85%). Pairs move by less than 1e-6 between (60,45) and (80,45): 60%.
- Time: (60,31) 10 min, (60,45) 20 min, (80,45) 45 min including the winding count (the count is the long part).

## Step 3/4

- Solutions 4 and 5: not yet forecast; to be written after the iterates have been printed.
- Counts for 4 and 5 (from 3, 5, 7 for solutions 1, 2, 3): 9 and 11 (low confidence; the last task forecast 13 and 17 and was high).

## Runs started 2026-12-24 23:46 UTC: solution 3 (60,31) dd, solution 1 (60,31) dd, planted eigenvalue on solution 1 (40,21)

- s3 (60,31): 6 min. Count 7 (90%); errors of 0, 1, 2 below 1e-6 (50%), probably 1e-9 to 1e-5.
- s1: errors 1e-13 or less, count 3. Planted 0.5+1i found below 1e-10, count 4; with --mutate=plant, exit 1.

## Step 3, traces (written 2026-12-25 before them)

Measured first (logs/start_decay.log): at rho 1/45 the start of solution 4 still has 1e-3 of its l1 size at powers 60-69 (solution 3's: 4e-11), solution 5 at 1/55 the same.
Hypothesis 1: the growth at the second iterate is outside the block (powers above J), where the update is Y -= F without a solve; inside the block the step is small.
If so |F| outside the block grows from iterate 0 to 1 while the block's falls. If instead the block's step is as large as Y itself, the start is too far and the step needs damping.
Forecast: outside the block (70%).

Scored 00:40-00:43 UTC: hypothesis 1 wrong. For 5 and 4 the blow-up is in the block's step (3e9 and 7e2 at the second iterate, low powers and harmonics), not outside it.
Cause seen in the code: nk_point forms the block's inverse once, at the start. Hypothesis 2: that stale inverse.
Forecast with --fresh=1 (inverse formed at every iterate): solution 4 at rho 1/60 converges (60%); solution 5 at 1/55, whose start has |F| 0.77, still diverges and needs damping (65%).
About 2.5 min an iterate at (80,41).

Scored 01:06 UTC: solution 4 converged with --fresh=1 (|F| 5.9e-12, iterate 9; forecast 60%). Solution 5 at 1/55 does not diverge but drifts to Delta 1.259 (table 1.228); stopped at iterate 4.
Next, one change: the radius 1/63 (start5b, whose tail decays faster, so the missing harmonics leave a smaller residual). Forecast: converges to Delta 1.22821 (50%).

Scored 01:20 UTC: radius 1/63 alone does not do it: the first full step takes Delta from 1.2282 to 1.2046 (|F| 1.5e-2 before and after). Forecast 50% wrong.
Next, one change: damping by the natural monotonicity test (--damp=8, the correction must shorten). Forecast: converges to Delta 1.22821 (55%).

## s3 (80,45), written 01:38 UTC before the run
(60,45) took 44 min (over the 40 min line; t5 told). Forecast: 75 min; count 7 (95%); errors of 0, 1, 2 below 3e-8 (80%); above-line eigenvalues move from (60,45) by less than 1e-6 (70%).

Scored 01:36 UTC: the damping by correction length found no step (2^0 to 2^-8), forecast 55% wrong. diag_step: a step in the block alone of 1/64 lengthens the correction 2900 times, so X is no inverse.
diag_cond: at (80,41) the start's block has condition 1e20 to 1e22 (solution 5), 3e18 to 3e21 (4); solution 3 at (60,31) 3e14 to 6e15. Hypothesis 3: the float64 inverse, and the condition grows with the block.
Next: the same measure and --fresh=1 at (60,31). Forecast: condition below 1e16 (70%); solutions 4 and 5 converge there with full steps (50%).

Scored 01:44 UTC: condition below 1e16 at (60,31): 9e15 for solution 5 at T=1 (7e13 at 0.85), 9e19 for solution 4: wrong for 4. (60,31) with full steps diverges for 5 (stopped; 4's run not made).
Solution 4's --fresh=1 run at (80,41) ended at |F| 5.9e-12, Delta 1.29861420658 (table 1.29861415564).
Next, one change: the block inverted in the scaling --tj=0.85. Forecast: solution 5 converges at (60,31) to Delta 1.22821 (55%); solution 4's s4.json passes check --direct (75%).

Scored 01:52 UTC: the scaling --tj=0.85 changes nothing (first iterate Delta 1.27774535 against 1.27774521 without): 55% wrong. The (60,31) step is exact to float64 and still goes away; the inverse's rounding is not the cause there.
Newton's iterates do not depend on rho or on tj (they are diagonal scalings), and the first step goes to Delta 1.205 at (80,41) and 1.278 at (60,31). So the start is outside the basin at either size.
Hypothesis 4: the start lacks harmonics above 25 (its residual is at harmonics 20 to 39). Test: conv_v lifted to M=33 (J=60, 0.8 GB), then the same nk_point run.
Forecast: the lift takes 8 min; |F| at rho 1/63 falls tenfold (65%); nk_point then converges at (60,31) to Delta 1.22821 (45%).

Scored 01:57 UTC: the lift took 89 s an M step (2 min in all, peak 1.75 GB; with lane A's 3.0 GB that passed the 4 GB limit for about a minute). |F| fell eightfold, not tenfold; nk_point still goes away (Delta 1.199, 1.207): the 45% forecast wrong.
The phase condition is sound (Y(0,1) is imaginary, its real part is fixed).
Hypothesis 5: nk_point's matrix is not the derivative of its residual for solution 5 (float64 box of 45 harmonics). Test diag_lin: a block step t d changes F by -t F.
Forecast: the ratio is below 1e-2 for solution 3 and above 1e-1 for solution 5 (40%).

Scored 02:07 UTC: hypothesis 5 wrong (forecast 40%). The matrix is the derivative (ratio falls with t to 3e-5 for solution 5, 7e-7 for 3).
Measured: |X F|/|F| on the block is 1.2e5 for solution 5 against 1.2 for 3, and the step is linear only for t far below 1e-4. No center for 5.

## Solution 4's count, written 02:07 UTC
Center center/s4.json passes check --direct. Forecast: 9 eigenvalues with Re >= -0.1 (60%), with 0, 1, 2 within 1e-6 at (60,45) (50%).
float64 (60,31) now (2 min, 0.8 GB); double-double (60,31) 15 min and (60,45) 45 min after lane A ends.

Scored 02:21 UTC: (40,21) has no 0, 1, 2 for solution 4 and none for solution 3 either (errors 2.6, 1.6, 0.57, winding 12): the block is too small for both; the float64 lists at (60,31) stay wrong for 4 (errors 1.4) and right for 3 (3e-4) at every tj tried.

Scored 03:26 UTC: --mutate=f64 as written (entries only) exits 0: errors 4.3e-7, 7.7e-8, 9.4e-9 on solution 3 at (60,31). Entries in float64 are enough there; it is the residual and solve that must be double-double. Changed to round the residual too; forecast errors above 1e-4 and exit 1.
Solution 4 at (60,31): 16 refined eigenvalues against a winding of 4: the walk is wrong. Hypothesis: the argument turns 4 pi across a segment unseen (both halves then read 0). Forecast: a dense walk gives 16 (75%).

Scored 03:34 UTC: the dense walk of solution 4 at (60,31) gives 16.0000, the refined count: the hypothesis held (forecast 75%). mode_dd.py walk plants the case (16 of 16; 0 with --mutate=coarse).

## Reruns with the fixed walk, written 03:36 UTC
Forecast: solution 3 gives winding 7 at all three blocks again (85%; the refined list and the float64 list both had 7 and neither uses the walk). Lane A ends about 06:20.

## Solution 4 at (60,45), float64 probe, written 04:20 UTC
Forecast: 0, 1, 2 still more than 1e-2 away (55%).

Scored 06:14 UTC: solution 3 gives winding 7 at all three blocks on the fixed walk (forecast 85%). (80,45) took 92 min.

Scored 06:35 UTC: solution 4 at (60,45) in float64 still misses 0, 1, 2 (0.5 to 0.7; forecast held). Solution 4 at (60,31) on the fixed walk: 16 from 413 points, as refined. Entries alone in float64 (--entries=f64): 4.3e-7, exit 0.
