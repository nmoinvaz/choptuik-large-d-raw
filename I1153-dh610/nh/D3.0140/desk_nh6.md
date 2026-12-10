# desk: D 3.0140 at M 320 on the half-node chart, H0 predictor (t5's order 2026-12-10 16:16 UTC; predictions written 16:18 UTC, before the build and before any call)

Inputs: Z1 `../D3.0145h/nh3145hr_D3.0145_M320.npz` (Delta 2.1316864635191638169623951109858125079623035563022, own plan 1595 steps), Z2
`../D3.015/nh3150r_D3.0150_M320.npz` (2.1386203576293861000513361746711930661797215403357), Z3 `../nhr_D3.0155_M320.npz`
(2.1454618694075452934858403907064776637135935260534). `--delta0 quad --hold_k 60`: the harmonics k >= 60 of a_h and m_h held at Z1 (3.0145).
Scripts `run_nh6_build.sh`, `run_nh6_pilot.sh` (floor rule `--floor_cut 10`, no c rule, hard stop 6 h after the pilot's start, then the replan).
Gate: start |F| above 1.5e-2 stops the run before any call (per-block reading as for 3.0145).

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 15 (0.5 to 50), same Delta0 digits.
2. HOLD passes: Delta0 2.124660187076884479676139840934635536732 (the plain parabola's, computed from the three Deltas above, not from the
   build); changed unknowns only in m_h and a_h; max change 4e-3 (2e-3 to 6e-3).
3. B1 and B2 pass; model margin 5.88e-04 (5.78e-04 to 5.98e-04; 5.7995e-4 at 3.0150, 5.8752e-4 at 3.0145: the trend is not steady, so wide).
4. Plan on the predicted state 1730 steps (1660 to 1800; 1684 at 3.0145, 1589 at 3.0150); the converged state's own plan 1590 (1580 to 1600;
   1601 at 3.0150, 1595 at 3.0145).
5. Start |F| 4.6e-3 (4.3e-3 to 5.3e-3). P3 = 7.5e-10 again (spacing 0.0005); K3 = start |F| / P3 was 4.68e6 (3.0155), 5.01e6 (3.0150), 5.50e6
   (3.0145); predicted K3 6.1e6 (5.8e6 to 7.0e6). The gate (1.5e-2, K3 above 2.0e7) passes.
6. Converged Delta 2.1246572 (2.1246570 to 2.1246574): Delta0 plus the cubic correction -K P3 with K = 3550 (3.0150), 3750 (3.0145), predicted
   3970 (3900 to 4200), correction -2.98e-6 (-2.9e-6 to -3.15e-6): Delta 2.124657210 (2.124657037 to 2.124657375).
7. Solve: no guard but the floor rule. |F| after call 1 1.1e-5 (3e-6 to 1e-4; cut 420, 50 to 1500); after call 2 2e-10 (1e-12 to 1e-8); after call 3
   1e-17 (1e-20 to 1e-15); converged (|F| < 1e-20) at call 4 p 0.55, call 5 p 0.30, call 3 p 0.05, a floor or gate stop p 0.10. The cuts grow
   from call to call as at 3.0145 (445, 6.0e4, 1.4e7, 1.34e10).
8. Time: 1150 s per call (3.0145: 1130, 1167, 1154, 1160), so 4 calls end 78 min after the start; replan 1 call ending at the floor |F| 3e-29 (1e-30 to
   1e-28), moving Delta by under 1e-29.
9. Local exponent L = (D - 3) Delta' / Delta at the midpoint 3.01425 (lowD_logslope.table's definition, neighbouring points 3.0140 and 3.0145,
   Delta_hi + Delta_lo): the sqrt(D - 3) formula `formula_L(3.01425)` = 0.097506 (computed); measured gaps (L measured minus formula) at the three
   midpoints 3.01575, 3.01525, 3.01475: -0.002811, -0.002986, -0.003172 (and L 0.09898, 0.09741, 0.09580; the last was predicted 0.0958, hit);
   the gap widens by 0.00018 then 0.00019 per step, so -0.00337 (-0.00334 to -0.00341) at 3.01425: **L 0.09414 (0.09410 to 0.09417)**, 0.00337 below
   the formula. It follows from prediction 6's Delta (L from Delta 2.124657210: 0.094134; sensitivity 13 per unit of Delta, so 1e-7 of Delta
   moves L by 1.3e-6). A straight line through the three measured L values would give 0.0941 as well (slope -0.00161 per step: 0.09419).

## Build, measured (16:20 UTC; `run.out`, `nh3140_build.out`, `nh3140p_build.out`)

Controls: sign rc 1 (B1 -1.39e-02), zero rc 1 (B1 -2.05e-03), plain parabola rc 0 with |F| 9.486e+02 (prediction 1: 15, range 0.5 to 50: missed, 60x
higher; the same Delta0). Build: HOLD pass, Delta0 2.1246601870768784442190171996503113371580514173339 bit for bit the plain parabola's (640
unknowns changed, all in m_h and a_h, max change 4.612e-03: prediction 2 hit; my 2.124660187076884 differs from it at 6e-15 because my
Lagrange used float D, not the exact decimals); B1 pass, model margin 5.8323e-04 (prediction 3: 5.78e-4 to 5.98e-4, hit); B2 pass, kernel
margin 5.8323e-04, difference 6.7e-10; 1708 tilted steps (prediction 4: 1730, 1660 to 1800, hit); start |F| 5.059e-03 (prediction 5: 4.6e-3, 4.3e-3
to 5.3e-3, hit; K3 6.75e6, in 5.8e6 to 7.0e6). Gate 1.5e-2: pass. Pilot started 16:20 UTC (unit i1153nh6p, hard stop 22:20 UTC).

## Solve, measured (17:39 UTC)

| call | \|F\| | cut | c = F_k / F_(k-1)^2 | Delta | \|dz\| | s |
|---|---|---|---|---|---|---|
| 0 | 5.06e-03 | | | 2.1246601870768784 | | |
| 1 | 1.27e-05 | 398 | 0.496 | 2.1246568865939528 | 7.33e-01 | 1153 |
| 2 | 3.16e-10 | 4.0e4 | 1.96 | 2.1246572503312287 | 2.13e-02 | 1158 |
| 3 | 2.23e-17 | 1.4e7 | 223 | 2.1246572503242711 | 2.86e-06 | 1176 |
| 4 | 3.48e-28 | 6.4e10 | 7.0e5 | 2.1246572503242711 | | 4716 total |

Converged at call 4 (17:38:48, rc 0, no stop rule fired): Delta 2.1246572503242712250650592021318346075542395078334 (17 digits 2.1246572503242712),
|F| 3.48e-28, margin 5.833e-4, 1708 steps; the converged state's own plan 1596 steps, so the replan runs (17:38:53).

Scores. Prediction 5 start |F| hit (4.6e-3 predicted, 5.06e-3). 6: Delta 2.1246572 (range 2.1246570 to 2.1246574) hit; Delta0 - Delta = 2.937e-6,
K = 3916 (3970; 3900 to 4200), the correction -2.94e-6 inside -2.9e-6 to -3.15e-6: hit. 7: |F| after call 1 1.27e-5 (1.1e-5) hit, call 2 3.16e-10 (2e-10)
hit, call 3 2.23e-17 (1e-17) hit, converged at call 4 (p 0.55) hit; the cuts grew call to call (398, 4.0e4, 1.4e7, 6.4e10) as at 3.0145. 8: call times
1153, 1158, 1176 s (1150 predicted) hit. 4: own plan 1596 (1580 to 1600) hit.
9: L at 3.01425 = (D - 3)(Delta(3.0145) - Delta(3.0140)) / 0.0005 / mean Delta = 0.094134 (predicted 0.09414, range 0.09410 to 0.09417: hit); the
formula's `formula_L(3.01425)` 0.097506; the gap -0.003372 (predicted -0.00337). The widening per step is 0.000200 (0.000199 predicted by the 0.00018, 0.00019 trend).

## Replan, measured (17:58 UTC)

`nh3140r` (`--replan`, 1596 tilted steps = the own plan): 1 call, |F| 3.48e-28 -> 4.10e-28 (a cut under 10x at |F| below 1e-20: the floor, converged True), dz 4.35e-25,
Delta 2.1246572503242712250650592021314401771016290019307 (dDelta -4.05e-31 from the 1708-step state), margin 5.833e-4, rc 0, 1135 s.
Prediction 8: the replan ends at |F| 3e-29 (1e-30 to 1e-28): 4.1e-28 missed (above); Delta moved by under 1e-29: hit (4e-31). Final state of D 3.0140: `nh3140r_D3.0140_M320.npz`.
