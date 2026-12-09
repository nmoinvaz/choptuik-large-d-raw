# desk/resample_rn3024: the re-noded M 320 -> M 384 seed at D 3.024 (#1153, t5's order after 3.028; written 2026-12-08 22:08 UTC, before any solver run on this seed)

Machine macm3. Code: main cb6c9ab96 (hp rev), venv-macm3-i1153b, the same `desk/build_seed_rn.py` as at 3.028.

## Premise
Input: raw I1153-dh610/march/mq_D3.0240_M320.npz, git blob 13836b6406d58143ccd3b7a0eb1b2c19a90ed0a6 (at origin/main when read), sha256 d13b1984430523c14a6880fd49a0511f08e260f2b8d9afcb60884754dd3bebc9.
It is the converged state of dh610's solve mq_D3.0240_M320 (json: converged, reason floor, |F| 2.44e-28, 6 Newton steps, 2051 tilted steps, margin 5.4388e-4, start state mqs_D3.0240_M320.npz),
Delta 2.2499424415683923887393203113220139601051751874297 (mq_done_D3.024.txt). Same chart as at 3.028: K 20 nodes, designed h.
I use this file and not mqr_D3.0240_M320.npz (the replan, 1791 steps, Delta 2.24994244156839238873932031132198930...): the two Delta differ by 2.5e-29, but the M 384 solution needs
more steps than the M 320 state's own plan (at 3.028 the own plans were 1855 at M 320 and 2109 at M 384, ratio 1.137; 1791 x 1.137 = 2036), and 2051 covers that, 1791 does not.
This is also what was done at 3.028 (the solve's file, plan as stored). The seed (rn/seed384_from320_D3.0240.npz): resample_z exact, K 20; h and hp resampled by zero-padded FFT as at 3.028,
band-limit tails 8.8e-17 and 1.1e-16, round trip M 320 -> 384 -> 320 1.6e-19 and 4.3e-19 (3.028: 9e-17, 7e-17, 1.6e-19, 3.3e-19).

## Predictions (written before the probe and before call 1)
Tails of block 0 (desk/tails_rn.py, |c_k| at k = 193 / 241 / 289 / 313 of dh610's re-noded M 320 states):
- 3.028: 2.58e-1 / 7.51e-2 / 1.26e-2 / 3.14e-3
- 3.026: 3.19e-1 / 9.76e-2 / 1.67e-2 / 4.15e-3
- 3.024: 3.98e-1 / 1.28e-1 / 2.22e-2 / 5.51e-3
Growth 3.028 -> 3.024: 1.54 / 1.71 / 1.77 / 1.75 (1.32 per 0.002 at k 241 to 313).

1. dDelta(M 384 - M 320) at D 3.024: central -1.1e-8, range -(0.8 to 2.5)e-8 (negative; the range is for the magnitude). Basis: the measured -3.974e-9 at 3.028 (same chart, same code)
   times a growth G over D 0.004. Scalings:
   (a) the model3x exponent: sigma(3.024) / sigma(3.028) = 2.3668e-8 / 9.524e-9 = 2.485, so -9.9e-9;
   (b) dDelta proportional to tail^p with the same-chart tail growth 1.72 (k 241 to 313) and p from the one cross-chart pair that exists (3.04315 -> 3.028: dDelta x 39 for tails x 5.5, p = 2.15):
       p = 2: -1.18e-8; p = 2.15: -1.28e-8; p = 3: -2.0e-8; p = 3.5: -2.7e-8;
   (c) the old-chart pairs (this task, m384/: dDelta -2.0e-9 at 3.038, -1.15e-8 at 3.036, -9.8e-8 at 3.033, -1.8e-7 at 3.032) grow 620 to 880 per unit D, which would give -(4.7 to 13)e-8 at 3.024;
       I do not use (c): that chart's valley was under-resolved (its change at 3.032 is 46 x the re-noded one at 3.028), so its growth rate does not carry over.
   Central = the geometric mean of (a) and (b) at p = 2.15. The weak point: G rests on one measured dDelta and one cross-chart p; my 3.028 prediction from tail scaling alone missed by 7 x.
   Bin probabilities (my estimate): at or below 1 sigma_model 10 percent, between 1 sigma_model and the 3x bar 75 percent, above the bar 15 percent.
2. Start |F| of the resampled seed (the probe, one residual): central 4e-4, range 1.5e-4 to 1.5e-3. Basis: 1.25e-4 measured at 3.028 times the tail growth 1.72 to the power 1 to 2 (1.7 to 3), widened.
3. Time per Newton call at M 384, 8 threads: 2051 steps x 1.82 to 1.94 s per step (3.028: 3899 s and 4147 s wall at 2142 steps) = 3730 to 3980 s, 62 to 66 min.
   Calls to convergence at tol 1e-12: two (55 percent) or three. At 3.028 F1 = 1.36 F0^2 and F2 = 1.36 F1^2; with c 1.4 to 4 and F0 = 4e-4: F1 = 2e-7 to 6e-7, F2 = 7e-14 to 1.6e-12, which straddles tol.
   Timeline from a start near 22:20 UTC: call 1 ends about 23:25, call 2 about 00:30, call 3 about 01:35. The budget ends 01:36 UTC 9 Dec: no call starts when its predicted end (start + 4100 s) is after it.

## What each outcome of dDelta means for model3x at D 3.024
The csv row (march/delta_tilted.csv, kind model3x): sigma 2.366844e-8 = 3 x 7.889e-9. Measured |dDelta| is Delta(M 384) - Delta(M 320), Delta(M 320) = 2.2499424415683923887.
- |dDelta| <= 7.889e-9: sigma holds at 3.024; it overstates the change by 2.367e-8 / |dDelta| (3 or more). The model's 1-sigma overstates it by 7.889e-9 / |dDelta|.
- 7.889e-9 < |dDelta| <= 2.367e-8: inside the 3x bar, but the model's 1-sigma is low by |dDelta| / 7.889e-9 (1 to 3). The prediction above is in this bin, at 1.4 (3.028: 1.254).
- |dDelta| > 2.367e-8: sigma is understated by |dDelta| / 2.367e-8; the csv sigma at 3.024 is too small, and the one at 3.022 (3.73e-8, unchecked as well) is suspect.
The error of dDelta from the Newton convergence is stated as at 3.028 (extrapolation from the last step's dDelta per unit input |F|), apart from the resolution change itself.

## Stop rules (as at 3.028)
floor, cut with min_cut 2, two lam at or below 0.125, gate (3 calls, |F| 1e-3), feeder tol 1e-12 and no replan, and the branch guard |Delta - 2.2499424415683923887| > 1e-6.
If the budget ends before convergence: stop and report the last state, no extension.

## Probe (written 2026-12-08 22:09 UTC, rn/rn384p_D3.0240_M384.*, one residual, 44 s)
Start |F| 2.49e-4 against the central 4e-4 (range 1.5e-4 to 1.5e-3): inside, ratio 0.62. Margin 5.449e-4 (dh610's M 320: 5.4388e-4), 2051 tilted steps, end rel 9.41e-6.

## Call 1 result and a correction, written 2026-12-08 23:18 UTC before call 2 ends (rn/rn384_D3.0240_M384.jsonl)
Call 1: lam 1.0, |F| 2.486e-04 -> 9.000e-08, dz 1.102, margin 5.4488e-04, 2051 steps, 4038 s wall (3938 s in the call), pivots 3.81e-05 and 12.0. Delta - Delta(M 320) = -1.4986e-09.
Start |F| (probe 2.486e-04): inside the predicted 1.5e-4 to 1.5e-3. Time: 4038 s wall, 1.5% over the predicted 3730 to 3980 s upper edge (3938 s in the call, inside).
Move of Delta per unit |F| of the previous state, by step: this task step 1 -6.03e-06; 3.028 step 1 -6.57e-06, step 2 -1.489e-01.
At 3.028 step 2 carried 79% of the final dDelta (-3.154e-09 of -3.974e-09). So the step-1 ratio is no guide to the step-2 ratio, and the "Newton tail about 5e-13" in my first report of call 1 (the step-1 ratio times |F| 9.0e-08) is withdrawn.
Estimate 1 (step-1 ratio, as at 3.028's convergence-error line): final dDelta = -1.4986e-09 + 5e-13.
Estimate 2 (step-2 ratio of 3.028, 0.149 per unit |F|, a single point): call 2 moves Delta by -1.340e-08, final dDelta = -1.490e-08. This is the prediction for call 2, set before it ends.
The old chart (m384/q384_*) alternates: step 2 ratio +0.32 to +0.34 and cancels most of step 1, step 4 +0.23 to +0.27; so the sign of the call-2 move is not fixed by 3.028 alone.
Bins (all open until call 2): estimate 1 gives bin 1 (|dDelta| at or below 7.889e-9, sigma overstates 15.8x); estimate 2 gives bin 2 (1-sigma low by 1.89x). The original prediction -1.1e-8 is not yet scored.


## Result (written 2026-12-09 00:26 UTC; rn/rn384_D3.0240_M384.{json,jsonl,log,npz}, converged, reason tol)
Two Newton calls (lam 1.0 both, no cut, no floor), then the finalizer (26 s, no Newton call): |F| 2.486e-04 -> 9.000e-08 -> 2.241e-14. Delta(M 384) = 2.2499424277730086485513165228924531737278741074190.
dDelta(M 384 - M 320) at D 3.024 = **-1.379538e-08** (Delta(M 384) - 2.2499424415683923887393203113220139601051751874297). Branch guard 1e-6: Delta moved 1.4e-08, far inside.
The Newton convergence error of this number is about |step-2 ratio| x |F| = 0.14 x 2.24e-14 = 3.1e-15 (an extrapolation from the last step, not an enclosure; with the largest ratio seen in any M 384 run, 0.344,
7.7e-15); it is 2e-07 of dDelta. dDelta is the change of the resolution M 320 to M 384, not an error bar on Delta(M 384).

### Against the 3.024 row (kind model3x, sigma 2.366844e-08 = 3 x 7.8895e-09)
|dDelta| = 1.3795e-08: bin 2, inside the 3x bar (0.583 of it), above the model's 1-sigma, which is low by 1.749x. The csv sigma overstates the change by 1.716x.
At 3.028: 0.417 of the bar, 1-sigma low by 1.254x. So the model's 1-sigma is further off at 3.024 than at 3.028.
The change grew by 3.471x from 3.028 to 3.024 (|dDelta| 3.9742e-09 to 1.3795e-08); the model3x sigma grows by 2.485x over the same step. The csv's 3.022 sigma (3.73e-8) is therefore not checked by this:
if the measured growth per 0.002 in D (1.863x) continues, |dDelta| at 3.022 is about 2.57e-08, 0.69 of that sigma; the fraction of the bar rises by 1.182x per 0.002
(two points of one chart, an extrapolation). At that rate the fraction is 0.96 at D 3.018 and 1.14 at 3.016.

### Move of Delta per unit |F| of the previous state
| step | 3.024 | 3.028 |
|---|---|---|
| 1 | -6.028e-06 | -6.573e-06 |
| 2 | -0.1366 | -0.1489 |
Step 2 carried 89.1% of the final dDelta here (3.028: 79%). F1 = c1 F0^2 with c1 = 1.46 (3.028: 1.36); F2 = c2 F1^2 with c2 = 2.77 (3.028: 2.41).

### Scoring of the predictions (written before the probe, except where marked)
| quantity | predicted | measured | verdict |
|---|---|---|---|
| dDelta, central | -1.1e-8, range -(0.8 to 2.5)e-8 | -1.3795e-08 | inside the range; the measurement is 1.25x the central value |
| scaling (a), model3x exponent, x2.485 | -9.9e-9 | | 28% low; the measured growth is 3.471x |
| scaling (b), tail growth 1.72 with p 2.15 from the cross-chart pair | -1.28e-8 | | 7% low; p 2 gives -1.18e-8, p 3 -2.0e-8; the measured growth gives p = 2.29 |
| scaling (c), old-chart rates | -(4.7 to 13)e-8 | | not used; 3.4x to 9.4x too high |
| tail estimate 1 (step-1 ratio, final = -1.499e-09) | | | failed, 9.2x too small; step 1 is no guide to step 2 |
| tail estimate 2 (3.028's step-2 ratio, set at 23:18 UTC before call 2 ended) | -1.490e-08 | | held, 8% above the measurement |
| start |F| | central 4e-4, range 1.5e-4 to 1.5e-3 | 2.486e-04 | inside |
| time per call, 2051 steps x 1.82 to 1.94 s | 3730 to 3980 s | 4038 s and 4127 s wall (1.97 and 2.01 s per step) | above the edge by 1.4% and 3.7%; this machine was slower per step than at 3.028 (1.82 and 1.94) |
| calls | 2 or 3, F2 7e-14 to 1.6e-12 | 2 Newton calls, F2 2.24e-14 | F2 in the note was 3x to 70x too high; the later c1-based value (1.2e-14) held within 1.9x |
| bin | bin 2 (75 percent) | bin 2 | |
The 3.028 miss (7x too low) was a tail-scaling prediction; here the same-chart tail scaling with p from the cross-chart pair came within 7%, and the model3x exponent within 28%.
Both rest on two points of one chart for G, so the agreement of (b) is not yet a test of p.

