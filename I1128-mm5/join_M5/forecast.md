# Forecasts, #1128 M = 5 (each written before its run)

## 2026-12-23 00:13 UTC, step 3: routes
- Time per exact J, D 120, ks 201, K 300: M 3 6.2 s, M 5 18.9 s (measured, scratch/timing.py). M 5 at D 300 about 75 s,
  D 1000 about 10 min (guess, ks^2).
- Order: b (coupling, D 120 and D 50), c (tail at the stalled points, then LM with more series terms), a (D 300 from the stored
  state). a goes last: the 1/n prediction failed at M 3 (below), so Delta cannot be held at a known value, and M 5 at D 1000
  costs about 10 min a step.
- Extra, not in the list, existing code: M 3 -> M 4 -> M 5 at D 120 (join2_band.py sweep --M=4). Forecast: M 4 converges 40%.
- Forecast: no route reaches 1e-60 (65%). b 20%, a 10%, c 5%.
- Delta at D 120 if M 5 converges: 1.65 +- 0.08 (a guess from M 3 1.646, ladder 1.729, the stalled point 1.611).

## Step 2, the prediction on M 3 (stored points, |F| <= 1e-60)
- Scored from I1128-band-sprite: join M 3 Delta -> 1.56485 (fit a + b/n + c/n^2, D 300..1000), slope 9.11. Predicted
  2 pi/3.88177 = 1.61863, slope 9.886. The join does not follow it. Not used at M 5.

## 2026-12-23 00:15 UTC, M 4 at D 120 (existing join2_band.py, from the M 3 point)
- About 5 min. Converges 40%. If it does, Delta 1.60 to 1.68.

## 2026-12-23 00:15 UTC, route c, the tail at the stalled points (D 120, 200)
- ks and K x 1.5: F changes by < 1e-11 (tails 4e-16 and 5e-21 against max|F| 1e-7, 2e-8), so the tail is not the floor (85%).
  LM with the longer series stalls where it did (85%). About 10 min.

## 2026-12-23 00:17 UTC, route a at D 300 from the stored state (M 3 control, then M 5)
- M 3 control: reaches the stored Delta 1.596139 (70%), 5 min.
- M 5: Delta held at the state's 1.678 with cut 1e-5 gets max|F| to 1e-4..1e-6; freed, it does not converge (85%). 30 min.

## 2026-12-23 00:32 UTC, route b, the coupling continuation (join2_m5.py couple)
- Control M 2 -> 3 needs an M 2 solution: LM from the M 3 point at D 120 (5 min, converges 50%).
- M 3 -> 5 at D 120 and D 50, 90 min cap each. Reaches e = 1 with |F| <= 1e-60: 20%. Turning point below e = 1: 45%.
  Stalls on the corrector: 35%. Time per e step 20-40 s at D 120.
- Scored 00:33: route c as forecast (F changes by 6e-9 and 2e-10 of max|F|). M 2 and M 4 at D 120 did not converge
  (floors 3.1e-3 and 1.1e-8). Route a's M 3 control with Delta held at the state's 1.678 did not converge (wrong held value).

## 2026-12-23 00:40 UTC, route a's M 3 control again, Delta held at 1.596 (the state's 1.678 less the 0.082 offset)
- Reaches the stored Delta to 1e-40 (75%), 10 min.

## 2026-12-23 00:47 UTC, route a at M 5 D 300 again, Delta held at 1.596; and the --mutate=centre control on M 3
- Held at 1.596 then freed: converges 10%; floor 1e-7..1e-9. 30 min. The control exits 1 (95%), 5 min.
- Scored 00:47: route a's M 3 control with Delta held at 1.596 passes (|F| 6.8e-85, Delta equal to the stored one), as forecast.
- The first M 5 route a run (held at 1.678) failed at 7.9e-8, as forecast.
- Scored 01:09: route a at M 5 D 300 held at 1.596 did not converge (max|F| 1.84e-8 after 14 LM steps), as forecast.
  The --mutate=centre control exited 1, as forecast.

## 2026-12-23 00:58 to 01:09 UTC, route b again: walk the D 120 path back to e = 1 (b4), rerun it with steps <= 0.08 (b5), D 50 (b6)
- b4 written at 01:09, after it started: e stays above 1 or crosses it below Delta 1.56; no converged point at e = 1 (70%).
- b5: reaches e = 1; the end solve converges 25%. b6: D 50 M 3 -> 5 converges at e = 1 30%. 30 min.

## 2026-12-23 01:27 UTC, landing on e = 1 at D 50 (b7)
- b6 crossed e = 1 between 0.999917 and 1.000190 with smooth Delta (1.7043, 1.7075); b6's interpolated end solve failed
  (|F| 2.3e-7). Forecast: false position along the path reaches e = 1 and Newton reaches 1e-60 (75%), Delta 1.706 +- 0.002,
  8 min. Scores: b4 and b6 as forecast (not converged).

## 2026-12-23 01:52 UTC, the bordered curve H(a,1) + mu v = 0 (couple --border): c1 M 3 control, c2 D 50, c3 D 120
- Why: b11 and b10 showed that the coupling path folds in Delta just short of e = 1 and then runs along e -> 1 with
  e - 1 ~ -C/(Delta0 - Delta). That is a nearly flat valley; join solutions on it are the zeros of one scalar, mu.
- c1 (from the D 200 point, at D 120): start reaches the curve 75%; if it does, the zero is the known Delta (80%). 15 min.
- c2, D 50: a zero of mu (a converged M 5 point) within 30 min 35%. c3, D 120: 25%.
- Scores: b7 to b11 did not converge (forecast b7 75%: wrong; the crossing was a jump between two branches).

## 2026-12-23 01:53 UTC, d1 to d3: the same curve with v = unit residual at the start (start exactly on the curve)
- c1 to c3 stopped: full Newton onto the curve from the weak-vector start jumped about. Same targets as c1 to c3:
  d1 reaches the known M 3 Delta (75%), d2 finds a zero at D 50 (35%), d3 at D 120 (25%). 30 min.

## 2026-12-23 02:06 UTC, border route on M 3
- score: e1 (from the D 108.432 point, at D 120) exit 0: Delta equals the stored one to all digits, 27 steps, 477 s.
  d1 (from the D 200 point) left the neighbourhood of the root and was stopped: the route needs a near start.
- e2: the same with --mutate=coupling must exit 1 (95%), 12 min.

## 2026-12-23 02:13 UTC, the other direction: g2 (D 50), g3 (D 120), e3 (mutated, reversed)
- f2 and f3 (forward) run along a valley with mu slowly falling in size; g2 and g3 follow it the other way, 30 min.
  Forecast: neither finds a zero of mu (65%); the curve gives min |H| against Delta, the separating measurement.
- e3 exits 1 (90%).

## 2026-12-23 02:23 UTC, g4: the reversed D 50 curve with steps <= 0.02
- g2 went from mu = -6.1e-6 to +2.0e-5 in one step of 0.12 (14 corrector its). Forecast: with small steps mu does not
  cross zero, so g2's crossing was a hop to the other branch (75%). If it crosses continuously, a solution is there.
- score: e2 and e3, the mutated M 3 controls, do not reach the known Delta (e2 exit 1, off by 0.178).

## 2026-12-23 02:23 UTC, h: the coupling path at D 30 (route b at low D, where the join is better conditioned)
- Why: sigma_min of the join grows as D falls (E(x_l) n^-3), so M 5 from M 3 may have no valley at D 30.
- Forecast: reaches e = 1 and converges to 1e-60 in 25 min 45%; folds or drifts near e = 1 as at D 50 and 120, 55%.

## 2026-12-23 02:27 UTC, i: the D 30 coupling path with ks 192
- h_D30 (ks 48) stopped: at M 5 the horizon tail at the embedded point is 2.4e-6 with ks 48, 3.4e-12 with 96,
  6.6e-17 with 144 (scratch/lowD_tail.py), so ks = 3.4 n / 2 is too short for M 5 at D 30.
- Forecast: the fold at e = 0.002 moves or goes away 50%; reaches e = 1 and converges 30%.

## 2026-12-23 02:36 UTC, f5: f3 resumed (D 120, forward), 45 min
- f3 stopped on time with mu = -2.0e-7 and rising (start -5.5e-7), max|F| 1.66e-9, Delta 1.59918.
- Forecast: mu reaches 0 and Newton converges to 1e-60 30%; turns back before 0 70%.
- scores: f2 (D 50) no zero, time stop (as forecast, 65%); g2, g4 (reversed D 50): mu turns to large negative values,
  g2's crossing was a hop to another branch (forecast 75%: right); i (D 30, ks 192): the coupling path folds at
  e = 0.0019 and turns back, so D 30 has no path from M 3 either (converges 30%: it did not).

## 2026-12-23 02:36 UTC, f6, f7: the bordered curve at D 200 both ways, from the stored stalled point m5f_200
- Forecast: a zero of mu in 40 min 20%.

## 2026-12-23 02:59 UTC, k: Newton in a at fixed mu, mu from the f5 crossing down to 0 (D 120)
- f5 crossed mu = 0 between steps 85 and 86 (mu -3.0e-8 at Delta 1.598433, +3.5e-8 at 1.598288); the slope on the
  landing points, -5.4e-4 per unit of Delta, agrees with the chord -4.5e-4, so it looks like one branch.
- Forecast: k reaches mu = 0 with a converged M 5 point, Delta 1.59836 +- 1e-4: 70%. 15 min.
- 03:05 score k: reached mu = 0 at D 120, Delta 1.598359648 (forecast 1.59836 +- 1e-4: right), about 10 min (forecast 15).

## l (03:05 UTC): solve subcommand at D 120
Forecast (80%): 420-bit Newton from the k point converges to max|F| < 1e-60 in <= 3 steps and the 1e-6 perturbed start returns; 10 min.
- 03:20 score l: D 120 M 5 converged (max|F| 3.6e-105, quadratic, perturbed returned): right, 6 min (forecast 10). Delta 1.5983596481615135, not the prediction 1.7333 (M = 3 misses it too).

## m (03:20 UTC): more D
Forecast (70%): D 116, 128, 200 converge; sigma_min n^3/E at D 120..128 stays within 20% of 1.4e-5; 40 min.
- 04:12 score m: D 116, 128, 200 converged (ladder): right. sigma_min n^3/E at D 120..128 1.37e-5 to 1.30e-5, within 20%: right. Time about 45 min (forecast 40).
- 04:12 side result: a walk from the stalled m5f_120 point ran to a point where sigma_min/|mu| = 0.020; Newton on the join stops at max|F| 7.5e-10, Delta 1.5875. Not a solution.

## Late scores (2026-12-23 05:56 UTC)
- up2 (ladder D 230, 270, 320, 400, 500) ran 04:15 to about 05:35 without a written forecast (missed).
- r_D120, r5_D120, joins: short checks, no forecast. r5_D120 (solve straight from b5_D120.json) crawled along the valley
  and was stopped at 05:56 (exit 143).
