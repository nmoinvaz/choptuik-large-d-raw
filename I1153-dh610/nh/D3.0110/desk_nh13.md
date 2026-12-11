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
