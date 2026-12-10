# desk: D 3.0145 at M 320 on the half-node chart (t5's order, 2026-12-10 14:22 UTC; predictions written 2026-12-10 14:25 UTC, before the build's result is read and before the first call)

Inputs: Z1 `../D3.015/nh3150r_D3.0150_M320.npz` (Delta 2.1386203576293861000513361746711930661797215403357), Z2 `../nhr_D3.0155_M320.npz`, Z3 `../nhr_D3.0160_M320.npz` (replanned at tol 1e-20, zero Newton calls). `--delta0 quad`, 21 nodes, the first at 7.85e-05. Scripts: `run_nh5_build.sh`, `run_nh5_pilot.sh`. Rules as ordered (the pilot's flags and the guard are described in the script's header).

## Gate (K3 x P3, written pass rule: predicted start |F| <= 1.5e-2, else stop and report before any call)

P3 = |(3.0145-3.0150)(3.0145-3.0155)(3.0145-3.0160)| = 7.5e-10. Measured K3 = start |F| / P3 at the last D: 1.59e6 (3.019), 2.34e6 (3.018), 2.35e6 (3.017), 3.53e6 (3.016), 4.68e6 (3.0155, old chart), 5.01e6 (3.0150, nh; the step per 0.0005 is +0.33e6). Predicted K3 5.5e6 (4.8e6 to 7e6), so predicted start |F| = 4.1e-3 (3.6e-3 to 5.3e-3). The bar needs K3 above 2.0e7: the gate passes. The build's measured start |F| is added below before the first call.

## Predictions

1. Build: sign and zero controls exit 1; B1 model margin 5.76e-04 (5.70e-04 to 5.82e-04; it fell 3.9e-06 per 0.0005 at 3.0155 to 3.0150), B2 passes (kernel margin within 5e-5 of the model), start |F| 4.1e-3 (3.6e-3 to 5.3e-3). Delta0 (quad) from the Newton-form extrapolation of 2.138620357629386, 2.145461869407545, 2.152213811842759: 2.131689276508 (the build's own digits decide).
2. First call: full step (lam 1) p 0.65; |dz| 0.35 (0.28 to 0.45) (|dz| / P3 was 4.4e8 at 3.0150); it cuts |F| by 1.7 (1.2 to 4): |F| after call 1 2.4e-3 (1.0e-3 to 3.5e-3), c_1 = F_1 / F_0^2 about 150 (80 to 400). A call-1 cut under 1.5 stops the run (p 0.12).
3. Quadratic regime from call 2 as at 3.0150 (c_2 2.35e-3, c_3 1.11): |F| after call 2 1.4e-8 (1e-9 to 6e-7), after call 3 2e-16 (1e-17 to 1e-14), after call 4 below 1e-20 (the floor, 1e-26 to 1e-28). Converged in 4 calls p 0.55, in 5 calls p 0.25, a guard or gate stop p 0.15, other 0.05.
4. Converged Delta 2.131686 5 (2.131684 to 2.131689): Delta0 plus the cubic correction, scaled from 3.0150's -3.55e-6 at signed P3 -1.0e-9 (3550 x P3) to -2.8e-6 at P3 -7.5e-10 with a 5% rise of the third difference. A straight extrapolation of the increments per 0.0005 (0.006842 at 3.01525, rising by 9e-5 per step) gives 2.131687, the same.
5. margin_min at convergence within 1e-5 of the start's.
6. Time: 1100 s per call alone, 1300 to 1800 s while the jac_diag (5 threads) runs beside it, so 4 to 5 calls end 1.6 to 2.4 h after the pilot starts (hard stop 6 h after the pilot's start).
7. Last-D replan: the converged state's own plan 1610 tilted steps (1595 to 1640) against about 1595 used; the replan ends at the floor within 2 calls (|F| 1e-28 to 3e-28) and moves Delta by under 1e-27.
8. Local exponent L = (D - 3) Delta' / Delta at the midpoint 3.01475 (lowD_logslope.table's definition, neighbouring points 3.0145 and 3.0150, the stored Delta_hi + Delta_lo):
   - the sqrt(D - 3) formula: 0.09897 (computed; this is `formula_L(3.01475)`; at 3.01525 it is 0.10040);
   - a straight line through the last three measured points (0.09741 at 3.01525, 0.09898 at 3.01575, 0.10124 at 3.01650; least squares, slope 3.06 per unit D): 0.09590;
   - mine, from prediction 4: 0.0958 (0.0950 to 0.0966), so 0.0032 below the formula (0.0027 to 0.0038; the gap was 0.00299 at 3.01525 and 0.00281 at 3.01575, so it widens by about 0.0003 per step down). The line is closer to this than the formula.

## Gate, measured (written 2026-12-10 14:27 UTC): FAILED, no call made

Controls: sign rc 1, zero rc 1 (both as required; the sign build's B1 reads -1.37e-02). The build (`nh3145_build.out`, 42 s): Delta0 (quad) 2.1316892765082813598676521305669391167480997639201 (predicted 2.131689276508, hit); B1 pass, model margin 5.8752e-04 (predicted 5.76e-04, 5.70e-04 to 5.82e-04: outside); the plan on the true chart is 1684 steps in xi (1601 in x), the 3.0150 build had 1589 from 1629; B2 pass, kernel margin 5.8752e-04, difference 2.14e-11.
Start |F| = 15.5 (kernel residual of the predicted state, `nh3145s_D3.0145_M320.json`). Predicted 4.1e-3 (3.6e-3 to 5.3e-3), bar 1.5e-2: it is 3800 times the prediction and 1000 times the bar. K3 = 15.5 / 7.5e-10 = 2.1e10 against 5.0e6 at 3.0150. By the written rule the run stops: no pilot call, no resume script started. Nothing else was changed.
