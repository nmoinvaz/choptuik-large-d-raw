# D 3.01125 (M 320, nh chart, H0 predictor): predictions, written before the build (01:48 UTC 11 Dec 2026; hp rev b0688f8c)

Order (t5, 01:46 UTC): after 3.0115 converges and replans, take a half step, D 3.01125, whatever the gate forecast says; write down the half step's start |F| and |F2|/|F1|^2 first; stop and report
if the half step also misses |F| after calls 1 and 2 above its range. Scores are appended below as they land. The gate stays 1.5e-2 on the start.
States: Z1 3.0115r, Z2 3.0120r, Z3 3.0125r (not yet made: 3.0115 is in call 3 of its pilot). P3 = |(D-D1)(D-D2)(D-D3)| = 0.00025 * 0.00075 * 0.00125 = 2.34375e-10 (3.0115: 7.5e-10).

## What the last six points give (|F| per call from `pilot.out`; c_n = |F_n| / |F_(n-1)|^2)

| D | start | c1 | c2 | c3 |
|---|---|---|---|---|
| 3.0140 | 5.06e-3 | 0.496 | 1.96 | 223 |
| 3.0135 | 6.27e-3 | 0.432 | 2.01 | 129 |
| 3.0130 | 7.19e-3 | 0.391 | 3.46 | 68.9 |
| 3.0125 | 7.39e-3 | 0.555 | 2.66 | 56.1 |
| 3.0120 | 7.63e-3 | 0.740 | 98 | 0.912 |
| 3.0115 | 9.71e-3 | 0.740 | 1790 | (call 3 running) |

c1 is flat at 0.74 over the last two points; c2 is not: log10 c2 = 0.29, 0.30, 0.54, 0.42, 1.99, 3.25, with the last two steps +1.57, +1.26 (declining increments).

## Predictions (value, range)

1. Start |F|: K3 interpolated halfway between the 3.0115 K3 (1.294e7) and the quadratic forecast at 3.0110 (1.8145e7): 1.54e7 (1.25e7 to 2.2e7); times P3: **3.6e-3 (2.9e-3 to 5.2e-3)**. Gate 1.5e-2 passes with p 0.97.
2. |F| after call 1: c1 0.8 (0.6 to 1.0) times the start squared: **1.0e-5 (5e-6 to 2.7e-5)**.
3. **|F2|/|F1|^2 (call 2): 7e3 (1.5e3 to 3e4).** Fit: log10 c2 continues its declining increments, +1.3 per full step at 3.0110, so +0.5 to +0.65 per half step from 3.25: 3.75 to 3.9; the range is +-0.7 in log10.
4. |F| after call 2: c2 times |F1|^2: **7.6e-7 (1e-7 to 5e-6)**. The stop rule: |F| after call 1 and after call 2 both above their ranges stops the march.
5. Delta0 - Delta (converged): K = 4780 (4720 to 4840) times P3: **1.12e-6 (1.106e-6 to 1.134e-6)** (K: 3916, 4084, 4253, 4417, 4567, 4712 at 3.0115; increments 168, 169, 164, 150, 145). Delta0 itself is the build's.
6. HOLD max change: 3.9e-3 (3.2e-3 to 4.8e-3) (the held harmonics move by the distance from Z1: the linear term halves, the quadratic term is 0.375 of its full-step value; 3.0115: 8.25e-3).
7. Margin 5.96e-4 (5.85e-4 to 6.05e-4) at xi 0.00964 (0.00958 to 0.00970), theta index 71 or 72; min(c-x) -2.341e-3 (-2.325e-3 to -2.36e-3).
8. Plan on the predicted state (cost only): 1740 (1670 to 1800). Plain `--hold_k 0` control: 1e9 (1e8 to 3e10), far above the held start.
9. Converged in 5 calls p 0.5, 4 calls p 0.2, 6 or more p 0.3. Call time 1195 s (1160 to 1240). Replan floor 5e-28 (1e-28 to 2e-27).
10. L at the midpoint 3.011375 and the formula's gap: written after 3.0115 is scored (its converged Delta is needed first).

## Item 10, written 02:47 UTC after 3.0115 converged

L at the midpoint 3.011375 (between 3.01125 and 3.0115): formula_L(3.011375) = 0.088170 (computed). Gap (L minus formula) at the midpoints 3.01375 to 3.01175: -0.003587, -0.003816, -0.004063, -0.004329, -0.004615
(widening 229, 247, 266, 286; ratio 1.075 per step). The next widening 307 per 0.0005; the midpoint is 0.000375 further on (0.75 of a step): gap -0.004615 - 0.75 * 0.000307 = -0.004845.
**L 0.08333 (0.08327 to 0.08339); gap -0.00484 (-0.00490 to -0.00478).** The interval is 0.00025, half of the others, so the difference quotient's own error is a quarter of theirs: a possible extra offset, so the range is a little wide.

## Build, measured (03:07 UTC; `run.out`, `nh31125_build.out`, `nh31125p_build.out`; hp rev b0688f8c)

Controls: sign rc 1, zero rc 1 (hit). Plain parabola rc 0 with |F| 6.926e+04 (1e9, 1e8 to 3e10: **missed**, 1400x below the bottom; still 1.7e7 times the held start). HOLD pass, Delta0
2.0841508190328557699248076125276069165839828875733 bit for bit the plain parabola's; 640 unknowns changed, all in m_h and a_h, max change 4.169e-03 (3.9e-3, 3.2e-3 to 4.8e-3: hit).
B1 and B2 pass, model margin 5.9479e-04 (5.96e-4, 5.85e-4 to 6.05e-4: hit) at xi 0.00967 (0.00964, 0.00958 to 0.00970: hit), theta index 72 (71 or 72: hit), min(c-x) -2.3411e-03 (-2.341e-3: hit); B2 difference 1.0e-9.
Start |F| 4.076e-03 (3.6e-3, 2.9e-3 to 5.2e-3: hit); K3 = 1.739e7 (1.54e7, 1.25e7 to 2.2e7: hit). Gate 1.5e-2: pass, at 27% of it.
Plan on the predicted state 1583 steps (1740, 1670 to 1800: **missed**, below; cost only; the own plan of 3.0115 is 1602, so the predicted state needs fewer steps than its parent).
The plain control scales as the hold change to a high power (6.9e4 at change 4.2e-3, 4.95e9 at 8.25e-3, 3.6e8 at 7.6e-3 of 3.0120): my linear scaling was the cause. First miss of the plain control (3.0120, 3.0115 hit); not a stop.
Pilot started 03:08 UTC (unit i1153nh12p, hard stop 09:08). Forecast for the next point from K3 1.294e7 (3.0115) and 1.739e7 (3.01125), +4.45e6 per 0.00025: half step 3.0110 (P3 1.25e-10) K3 2.18e7, start |F| 2.7e-3;
full step 3.01075 from 3.01125 (P3 4.69e-10) K3 2.63e7, start |F| 1.2e-2 (below the 1.5e-2 gate by a thin margin).

## Calls (measured as they land)

Call 1 (03:26:53): |F| 4.08e-03 -> 1.07e-03 (1.0e-5, 5e-6 to 2.7e-5: **missed**, above by 40x the top; cut 3.8), c1 = |F1|/|F0|^2 = 64 (0.74 at the last two points; predicted 0.8), max|dz| 1.83, dDelta -6.54e-7,
Delta 2.0841501654861649, call time 1095 s (1195, 1160 to 1240: **missed**, short; 1583 steps against 1765). A cut under 10 with max|dz| far above floor_dz 1e-12 is not a floor, the run goes on.
Delta0 - Delta after call 1 = 6.535e-7, K 2788 (4780): call 1 has taken 58% of the predicted total 1.12e-6, so Newton is not yet in its quadratic regime at this start.
Prediction 4b (after call 1): |F| after call 2 c2 |F1|^2 = 1.1e-6 c2, c2 not known (1.8e3 at 3.0115, and c1 was 64 here): **3e-4 (3e-5 to 1e-3)**, its original range 1e-7 to 5e-6 is out of reach unless c2 < 4.
Call 2 time 1100 s (1050 to 1150). The stop rule (call 2 above 5e-6 as well) will fire if call 2 ends above 5e-6; I read that as the stop at 03:45 UTC.

Call 2 (03:45:33): |F| 1.07e-03 -> 2.53e-05 (cut 42; max|dz| 6.16e-2), c2 = 22.1 (7e3, 1.5e3 to 3e4: **missed** below; 3.0115 had 1790). |F| after call 2 against the written prediction 7.6e-7 (1e-7 to 5e-6):
**missed above** (5x the top); against the revised 3e-4 (3e-5 to 1e-3) it is just below the bottom, in our favour. Delta 2.0841496857496713 (dDelta -4.80e-7): Delta0 - Delta = 1.1333e-6, K 4835
(1.12e-6, 1.106e-6 to 1.134e-6: hit, top of the range). Call time 1108 s (1100, 1050 to 1150: hit).
Stop rule (t5, 01:46 UTC): the half step missed |F| above its written range after call 1 and after call 2. The march stops here: no 3.0110 build. D 3.01125 itself is converging (c2 22, cut 42, quadratic regime), so its pilot goes on.
Prediction 4c (after call 2): |F| after call 3 c3 |F2|^2 = 6.4e-10 c3, c3 from 1 to 200: **5e-9 (6e-10 to 1e-7)**; call 3 ends 04:04 UTC. Converged at call 4 p 0.2 (|F4| < 1e-20 needs c4 < 1e-1 of..), call 5 p 0.65, 6 or more p 0.15.
