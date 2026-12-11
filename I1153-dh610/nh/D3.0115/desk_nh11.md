# desk: D 3.0115 at M 320 on the half-node chart, H0 predictor (t5's standing order 2026-12-10 19:19, 19:38, 21:20 and 23:01 UTC; predictions written 00:23 UTC, before the build and before any call)

Inputs: Z1 `../D3.0120/nh3120r_D3.0120_M320.npz` (Delta 2.0955240729922207874689097378173398038594981680550 before the replan, own plan 1623 steps; the replan ends about 00:42 UTC and the build waits for it),
Z2 `../D3.0125/nh3125r_D3.0125_M320.npz` (2.1029664357727374573072108925580924731879585693800), Z3 `../D3.0130/nh3130r_D3.0130_M320.npz` (2.1103004879529559464051412322951013054853867930231).
`--delta0 quad --hold_k 60` (k >= 60 of a_h and m_h held at Z1). Scripts `run_nh11_build.sh`, `run_nh11_pilot.sh` (floor rule `--floor_cut 10` with `--floor_dz 1e-12`, no c rule, hard stop 6 h after the pilot's start, then the replan).
Gate: start |F| above 1.5e-2 stops the run before any call. Standing order as at 3.0120. Ranges are centred on the last two points (t5, 23:01: not a trend); the step counts are cost only (range 1620 to 1780 held there),
the stop rule stays for the margin, start |F|, HOLD change, plain control, predicted Delta and L. 3.0120's scores: `../D3.0120/desk_nh10.md`. Misses carried from 3.0120, each once: |F| after call 2 (above) and call 3 (below, one cause),
call time (calls 2, 3), own plan; its build quantities all hit.

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 3e9 (2e8 to 1e11; 1.647e7 then 3.639e8, ratios 136, 22).
2. HOLD passes: Delta0 2.08797339961140594 (the plain parabola's, 3 d(3.0120) - 3 d(3.0125) + d(3.0130)); changed unknowns only in m_h and a_h; max change 8.6e-3
   (7.6e-3 to 9.6e-3; 5.542e-3, 6.616e-3, 7.627e-3 at the last three, steps 1.07e-3, 1.01e-3).
3. B1 and B2 pass; model margin 5.90e-04 (5.80e-04 to 5.98e-04; 5.8546e-4, 5.9177e-4), its xi 0.00973 (0.00965 to 0.00982; 0.009925, 0.00983), theta index 71 or 72,
   min(c-x) -2.311e-3 (-2.29e-3 to -2.33e-3; -2.204e-3, -2.2575e-3).
4. Plan on the predicted state 1714 steps (1620 to 1780; 1676, 1751, centred on the two); the converged state's own plan 1607 (1575 to 1650; 1590, 1623).
5. Start |F| 7.9e-3 (7.3e-3 to 8.7e-3). P3 = 7.5e-10; K3 9.85e6, 1.0175e7 at the last two; predicted K3 1.05e7 (9.7e6 to 1.15e7). The gate (1.5e-2, K3 2.0e7) passes.
6. Converged Delta 2.08796987 (2.08796983 to 2.08796991): Delta0 minus K P3, K = 4253, 4417, 4567 at the last three (steps 164, 150), predicted 4707 (4650 to 4760; step 140), correction -3.53e-6.
7. Solve: no c rule; the floor rule is on and does not fire; no floor_dz log line. |F| after call 1 3.7e-5 (2.4e-5 to 6e-5; 3.03e-5, 4.31e-5), after call 2 2e-8 (1e-9 to 1e-6; 2.44e-9, 1.82e-7: the quadratic
   constant moved by 40x between the points), after call 3 3e-15 (3e-16 to 3e-13; 3.34e-16, 3.02e-14); converged (|F| < 1e-20) at call 4 p 0.75, call 5 p 0.15, a stop p 0.10.
8. Time: 1195 s per call (1160 to 1235; 1184, 1222, 1202, 1199 at 3.0120), so 4 calls end 80 min after the start. The replan: 1 call ending at the floor, |F| 5e-28 (1e-28 to 2e-27), Delta moving by under 1e-29.
9. Local exponent L at the midpoint 3.01175 (neighbouring points 3.0120 and 3.0115): formula_L(3.01175) = 0.089484 (computed); measured gaps (L minus formula) at 3.01275, 3.01225: -0.004063, -0.004329
   (widening 247, 266; 3.0120's L at 3.01225 0.086859, predicted 0.08686: hit), so -0.004614 (-0.00459 to -0.00464; widening 285) at 3.01175: **L 0.08487 (0.08484 to 0.08489)**.

## Build, measured (01:03 UTC; `run.out`, `nh3115_build.out`, `nh3115p_build.out`; hp rev b0688f8c)

Controls: sign rc 1, zero rc 1 (1: hit); plain parabola rc 0 with |F| 4.954e+09 (3e9, 2e8 to 1e11: hit). HOLD pass, Delta0 2.0879733996114059368902377675765758324061246935873 bit for bit the plain parabola's
(2.08797339961140594: hit); 640 unknowns changed, all in m_h and a_h, max change 8.253e-03 (8.6e-3, 7.6e-3 to 9.6e-3: hit). B1 and B2 pass, model margin 5.9574e-04 (5.90e-4, 5.80e-4 to 5.98e-4: hit)
at xi 0.00970 (0.00973, 0.00965 to 0.00982: hit), theta index 71 (71 or 72: hit), min(c-x) -2.3130e-03 (-2.311e-3, -2.29e-3 to -2.33e-3: hit); B2 difference 7.5e-10.
Plan on the predicted state 1765 steps (1714, 1620 to 1780: hit, near the top; the own plan of the converged state follows the replan). Start |F| 9.708e-03 (7.9e-3, 7.3e-3 to 8.7e-3: **missed**, 1.0e-3 above the top;
3.0125 missed it by 1e-5 below, 3.0120 hit); K3 = 1.294e7 (1.05e7, 9.7e6 to 1.15e7: **missed**, same quantity; 9.85e6, 1.0175e7 before, +27% now). Gate 1.5e-2: pass, at 65% of it.
Two-in-a-row check: start |F| hit at 3.0120, so this is one miss; not a stop. Pilot started 01:04 UTC (unit i1153nh11p, hard stop 07:04 UTC).
