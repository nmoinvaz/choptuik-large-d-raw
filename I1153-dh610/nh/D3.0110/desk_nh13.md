# D 3.0110 (M 320, nh chart, half step, two starts): predictions, written before the builds (06:08 UTC 11 Dec 2026)

Order (t5, 06:05 UTC): build the start (a) with the parabola of the last three points and (b) one order higher; evaluate |F| (max, and in the horizon block 21) of each, one residual each, no Newton; launch from the smaller max|F| and say which;
report when the build is chosen and when the point closes. Same half step (0.00025), same stop rules (gate 1.5e-2; halve to 0.000125 if a forecast exceeds it; stop if the forecast of a halved step does too).
States: (a) Z1 3.01125r, Z2 3.0115r, Z3 3.0120r; P3 = 0.00025 * 0.0005 * 0.001 = 1.25e-10. (b) adds Z4 3.0125r; P4 = P3 * 0.0015 = 1.875e-13.
Cubic = what t5's "one order higher" needs: t5's quadratic through 3.0115r, 3.01125 and the next point above is (a)'s own parabola (flagged to t5 at 06:06).

## Start |F| (kernel on each build's own chart; max over all blocks)

K3 = start |F| / P3 of the last points: 9.85e6 (3.0125), 1.0175e7 (3.0120), 1.294e7 (3.0115), 1.739e7 (3.01125). Slope of K3 per unit D at the interval midpoints: 6.6e8, 5.5e9, 1.78e10 (growing by x8.4, x3.2); next x1.9, 3.4e10.
K3(3.0110) = 1.739e7 + 0.00025 * (1.78e10 + 3.4e10) / 2 = 2.4e7.
1. (a) start |F| = 2.4e7 * 1.25e-10 = **3.0e-3 (2.4e-3 to 4.0e-3)**. Gate 1.5e-2 passes with p 0.97.
2. (b) the cubic's error is the fourth-derivative term: ratio to (a) = (z''''/z''') / 4 * 0.0015, with z''''/z''' about d ln K3/dD = 1.2e3 (3.0115 to 3.01125; 4.8e2 before), so 0.45: **1.4e-3 (0.5e-3 to 4e-3)**. p(b smaller than a) = 0.7.
3. Plain parabola control `--hold_k 0` on (a): **3e5 (1e4 to 3e6)** (3.01125: 6.9e4 against 4.2e-3 held; scales as a high power of the hold's change).
4. HOLD max change (a): 4.2e-3 (3.4e-3 to 5.0e-3) (3.01125: 4.17e-3); (b): 4e-3 (3e-3 to 7e-3).
5. Margin on the new chart 5.94e-4 (5.9e-4 to 6.0e-4), min(c-x) -2.34e-3 (-2.32e-3 to -2.37e-3), for both.
6. Plan on the predicted state (cost only): (a) 1650 (1550 to 1900), (b) the same within 50 steps.
7. Horizon block 21 holds the maximum of (a): **p 0.7** (3.01125: m, k 160, 4.08e-3 of 4.08e-3). If (b)'s maximum is elsewhere, it is the node 5->6 block (p, k about 50).
8. (b)'s state evaluated on (a)'s chart and plan (one residual): within a factor 1.5 of (b)'s own-chart |F|.

## Solve, from the chosen start (value, range)

9. |F| after call 1: c1 = 64 (3.01125) at the start squared: **(a) 6e-4 (2e-4 to 2e-3)**; c2 22 -> after call 2 7e-6 (1e-6 to 1e-4); c3 22 -> after call 3 1e-9 (1e-10 to 1e-7).
10. Converged (|F| < 1e-20): 5 calls p 0.5, 4 calls p 0.15, 6 or more p 0.35. Call time 1190 s (1130 to 1260) (3.01125: 1143 to 1196 on 1583 steps).
11. Own plan of the converged state 1850 (1650 to 2100) (3.01125: 1804). The replan: 2 calls p 0.6; floor **5e-29 (1e-29 to 1e-27)** (3.01125: 2.05e-29, 3.0115: 6.4e-28).
12. Delta(3.0110) from the local exponent: L at the midpoint 3.011125 = formula_L 0.087276 + gap; the gaps -0.004615 (3.01175), -0.004846 (3.011375) widen by 231e-6 over 0.000375, i.e. 308 per 0.0005 (ratio 1.075 per 0.0005 before),
    so 165e-6 more over 0.00025: gap -0.005011 (-0.00506 to -0.00496); **L 0.08227 (0.08222 to 0.08232)**; **Delta(3.0110) = 2.08030036 (2.08029798 to 2.08030265)** (Delta(3.01125) - Delta = 3.849e-3).
    K = (Delta0 - Delta)/P3 = 5080 (4980 to 5200) (4417, 4567, 4713 at 3.0115, 4889 at 3.01125), so Delta0 - Delta = **6.35e-7 (6.2e-7 to 6.5e-7)**.

## Build, measured (06:10 UTC; `run.out`, `nh3110*_build.out`, `diag/nhb_*.out`; hp rev 50a92af3 + the cubic option, committed)

Controls on (a): sign rc 1, zero rc 1 (both must be 1: pass); plain parabola (`--hold_k 0`) start |F| 1.550e+11. Planted-cubic selftest `extrap_check.py` passes; `--mutate=weights` and `--mutate=order` exit 1.

| | (a) parabola + hold | (b) cubic + hold |
|---|---|---|
| Delta0 | 2.0803007561499485759931233307651644936759313291984 | 2.0803001450260496057250146370351790343418232929677 |
| start max \|F\|, own chart and plan | 6.759e-3 | 1.073e-2 |
| \|F\| in the horizon block 21 (m, k 159/160) | 6.759e-3 | 1.073e-2 |
| \|F\| of the next blocks | node 5->6 2.37e-3 (p, k 60); valley 1.48e-3 | valley 2.15e-3; node 16->17 2.06e-3 |
| (b) on (a)'s chart and plan (1868 steps) | | 1.073e-2 (the same to 4 digits) |
| tilted steps, own plan | 1868 | 1888 |
| HOLD max change | 7.07e-3 | 1.108e-2 |
| margin / min(c-x) | 5.8723e-4 / -2.3698e-3 | 5.8723e-4 / -2.3697e-3 |

Control of the cross-evaluation: (a) written onto (a)'s chart reproduces 6.759e-3 and every block (`diag/nhb_aA`). The cubic is not better: **(a) has the smaller max|F|; launch from (a)**. Gate 1.5e-2: both pass.
Implied K3 (a) = 6.759e-3 / 1.25e-10 = 5.41e7 (trend 1.04e7, 1.29e7, 1.74e7), (b) K4 = 1.073e-2 / 1.875e-13 = 5.7e10 (an order that did not improve the start: the start's error is not a smooth low-order function of D at this step).

Scores: 1 (a) |F| 6.76e-3 vs 3.0e-3 (2.4e-3 to 4.0e-3): **missed above** (2.3x; K3 jumped to 5.4e7 from 1.74e7). 2 (b) 1.07e-2 vs 1.4e-3 (0.5e-3 to 4e-3): **missed above** (7.7x); (b) smaller than (a), p 0.7: **false**.
3 plain control 1.55e11 vs 3e5 (1e4 to 3e6): **missed above** (5e5x). 4 HOLD change (a) 7.07e-3 vs 4.2e-3 (3.4e-3 to 5.0e-3): missed above; (b) 1.108e-2 vs 4e-3 (3e-3 to 7e-3): missed above.
5 margin 5.872e-4 vs 5.94e-4 (5.9e-4 to 6.0e-4): missed below by 2.8e-6; min(c-x) -2.370e-3 (-2.32e-3 to -2.37e-3): at the edge, hit. 6 plan (a) 1868 (1550 to 1900): hit; (b) 1888 within 50: hit. 7 horizon block 21 holds (a)'s maximum: hit (p 0.7). 8 (b) on (a)'s chart within 1.5x of its own: hit (equal).

## Pilot predictions from start (a), written 06:14 UTC before call 1 (start 6.759e-3; the earlier items 9 to 11 stand, rewritten for this start)

c1 at 3.01125 was 64 (|F| 4.08e-3 -> 1.07e-3; call 1 is nonlinear, |dz| 1.8). 9a. |F| after call 1: **3e-3 (1e-3 to 5e-3)**; after call 2 (c2 22 to 1800): **1.5e-4 (1e-5 to 5e-3)**; after call 3 (c3 22): **5e-7 (1e-9 to 1e-3)**.
9b. The gate (|F| < 1e-3 within 3 calls, each cutting 2x): passes p 0.75; fails p 0.25 (a stop, reported). 10a. Converged in 6 calls p 0.4, 5 calls p 0.25, 7 or more p 0.35. Call time 1220 s (1150 to 1290) on 1868 steps.
12a. Delta(3.0110) as item 12: 2.08030036 (2.08029798 to 2.08030265); Delta0 - Delta then 4.0e-7 (2.0e-7 to 6.0e-7) from Delta0 2.08030076 (a).

## Scores, pilot from (a)

Call 1 (06:12:57 to 06:33:52 UTC, 1240 s; predicted 1220 s (1150 to 1290): hit): |F| 6.759e-3 -> **2.07e-2** (predicted 3e-3, range 1e-3 to 5e-3: **missed above**, 4x past the top). Cut 0.327 (|F| rose 3.06x), max|dz| 1.32, dDelta +3.66e-6 (Delta 2.0803044198, 4.0e-6 above the exponent forecast 2.08030036; the call-1 Delta is not the converged one). Not a floor (|dz| > 1e-12); the run goes on to call 2.
c1 = 2.07e-2 / (6.76e-3)^2 = 453 (3.01125: 64). The linear model's prediction of the cut is the 0.263 of 3.01125; here the start is further out, as K3 (5.4e7) said.
Stop rule of t5 (01:46 UTC, 3.01125 half step): call 1 above range; call 2 decides.

Call 2 (06:33:52 to 06:55:05 UTC, 1259 s; predicted 1220 s: hit): |F| 2.07e-2 -> **2.12e-3** (predicted 1.5e-4, range 1e-5 to 5e-3: **hit at the top**, 14x above the central value). Cut 9.76, max|dz| 0.694, dDelta -3.12e-6 (Delta 2.0803012991, 8.9e-7 above the exponent forecast 2.08030036, forecast range 2.08029798 to 2.08030265: the call-2 Delta is still moving).
c2 = 2.12e-3 / (2.07e-2)^2 = 4.9 (3.01125: 22). Stop rule (t5 01:46 UTC, call 1 and call 2 both above range): call 1 above, call 2 inside: **not triggered**; the point runs on (t5 06:34 UTC: the 3.011125 build only if the rule stops the point).
Forecast for call 3, written 06:57 UTC before it ends (~07:16): c 4.9 to 22 gives |F| = 2.2e-5 to 1.0e-4: **4e-5 (5e-6 to 2e-4)**, replacing the earlier 5e-7 (1e-9 to 1e-3). The gate (|F| < 1e-3 within 3 calls) then passes, p 0.9.

Call 3 (06:55:05 to 07:16:17 UTC, 1272 s): |F| 2.12e-3 -> **4.80e-5** (forecast 4e-5, range 5e-6 to 2e-4: **hit**; cut 44). c3 = 4.80e-5 / (2.12e-3)^2 = 10.7 (c: 453, 4.9, 10.7). Delta 2.0803005836 (forecast 2.08030036, range 2.08029798 to 2.08030265: **hit**, +2.2e-7 above the central value; dDelta -7.2e-7 from call 2). Gate (|F| < 1e-3 within 3 calls): passed.
Forecast for call 4, written 07:18 UTC: c 5 to 22 gives 1.1e-8 to 5e-8; 3.01125's call 4 had c 2.3e4 (4.7e-12 from 1.42e-8), so the upper range is wide: **3e-8 (1e-9 to 1e-5)**; call 5 about 1e-15 (1e-18 to 1e-9); converged in 5 calls p 0.3, 6 calls p 0.4, 7 or more p 0.3. Call 4 ends ~07:37.

Call 4 (07:16:17 to 07:37:30 UTC, 1260 s): |F| 4.80e-5 -> **1.51e-6** (forecast 3e-8, range 1e-9 to 1e-5: **hit inside the range, 50x above the central value**). Cut 32, max|dz| 7.8e-3, dDelta +1.09e-8 (Delta 2.0803005945). c4 = 1.51e-6 / (4.80e-5)^2 = 655 (c: 453, 4.9, 10.7, 655). Not a floor; the run goes on.
Forecast for call 5, written 07:39 UTC (call 5 ends ~07:58): c from 10 to 2e4 gives 2e-11 to 5e-8, c 655 gives 1.5e-9: **1e-9 (2e-11 to 5e-8)**; call 6 then 1e-15 (1e-19 to 1e-9). Converged in 6 calls p 0.35, 7 p 0.35, 8 (the limit) or not p 0.3.

Call 5 (07:37:30 to 07:58:45 UTC, 1275 s): |F| 1.51e-6 -> **7.56e-10** (forecast 1e-9, range 2e-11 to 5e-8: **hit**; cut 2.0e3). c5 = 7.56e-10 / (1.51e-6)^2 = 332 (c: 453, 4.9, 10.7, 655, 332). Delta 2.0803005935 (dDelta -9.3e-10; forecast range of the converged value 2.08029798 to 2.08030265: inside, +2.4e-7 above central).
Forecast for call 6, written 08:00 UTC (ends ~08:20): c 332 gives 1.9e-16; c 10 to 2e4 gives 6e-18 to 1e-14: **2e-16 (6e-18 to 1e-14)**, so 1e-20 is not met at call 6 (p 0.9); call 7 then ~1e-30 or the floor (the 3.01125 floor was 1.8e-22 at call 5). Converged at call 7 p 0.8, at call 6 p 0.1, later p 0.1.

Call 6 (07:58:45 to 08:20:22 UTC, 1297 s): |F| 7.56e-10 -> **1.02e-15** (forecast 2e-16, range 6e-18 to 1e-14: **hit**; cut 7.4e5). c6 = 1.02e-15 / (7.56e-10)^2 = 1.8e3 (c: 453, 4.9, 10.7, 655, 332, 1.8e3). Delta 2.0803005935357 (dDelta +4.0e-13). Not below 1e-20: call 7 runs.
Forecast for call 7, written 08:21 UTC (ends ~08:42): c 332 to 2e4 gives 3.5e-28 to 2e-26, the residual floor of the replans being 2e-29 to 6e-28: **2e-27 (1e-29 to 1e-25)**, converged (|F| < 1e-20) p 0.9. Then the replan on the converged state's own plan (2 calls p 0.6; floor 5e-29, 1e-29 to 1e-27 as item 11).

Call 7 (08:20:22 to 08:41:49 UTC, 1287 s): |F| 1.02e-15 -> **5.64e-27** (forecast 2e-27, range 1e-29 to 1e-25: **hit**; cut 1.8e11, max|dz| 8.2e-14 below 1e-12 so at the floor of the arithmetic). Converged (|F| < 1e-20) at call 7, 8957 s from the start: item 10a bucket "7 or more" (p 0.35): hit. Calls 1 to 7 take 1240, 1259, 1272, 1260, 1275, 1297, 1287 s: predicted 1220 s (1150 to 1290): 6 of 7 hit (call 6 above by 7 s).
Delta(3.0110) = **2.0803005935357233670897420272472879847810803787544** (forecast 2.08030036, range 2.08029798 to 2.08030265: **hit**, +2.3e-7 above the central value). Delta0 - Delta = 1.626e-7 from the start's 2.0803007561499486, against the forecast 4.0e-7 (2.0e-7 to 6.0e-7): **missed below**; the call-1 Delta (2.0803044198) overshot by 3.7e-6 and came back.
K = (Delta0 - Delta)/P3 = 1.626e-7 / 1.25e-10 = **1301** (forecast 5080, range 4980 to 5200: **missed below**): the series 3916, 4084, 4253, 4417 (3.0125 to 3.01125 with the 3.0115 value 4713 and 4889) breaks. The gap L - formula widened less than the 308 per 0.0005 trend: Delta is 2.3e-7 above the exponent forecast, a discrepancy to be read at the report, not corrected here.
c over the calls 453, 4.9, 10.7, 655, 332, 1.8e3 (3.01125: 64, 22, 22, 2.3e4, 8.3). Converged state's own plan: 1766 steps against 1868 used (predicted 1850, 1650 to 2100: **hit**).
Replan (own plan 1766 steps): started 08:41:57 UTC. Forecast (items 11): 2 calls p 0.6, floor 5e-29 (1e-29 to 1e-27), 1 call p 0.3; each call ~1200 s on 1766 steps (ends ~09:02, ~09:23).

Replan (08:41:57 to 09:03:27 UTC on the converged state's own 1766 steps, 1 call, 1290 s): |F| 5.64e-27 -> **8.76e-28**, the residual floor (cut 6.4 below 10 and below 1e-20). Forecast floor 5e-29 (1e-29 to 1e-27): **hit** (inside the rule's 1e-28 to 2e-27 too, so not a miss). Calls: 1 (p 0.3; the forecast was 2 calls p 0.6): the less likely branch. Delta change by the replan: +1.97e-30 (Delta 2.0803005935357233670897420272492601370441329082679; forecast: far below the range's 1e-15). Margin 5.872e-4, min(c-x) -2.370e-3, 1766 steps used = own plan.
Both states stored: `nh3110_D3.0110_M320.npz` (7 calls, |F| 5.64e-27) and `nh3110r_D3.0110_M320.npz` (replanned).
