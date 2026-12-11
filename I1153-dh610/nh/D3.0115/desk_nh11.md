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

## Gate forecast for D 3.0110 (t5's 01:04 UTC rule: at each build, predict the next point's start |F| from the K3 trend of the last three points; a prediction above the 1.5e-2 gate halves the next step, and only a halved step still above the gate stops; written 01:05 UTC)

K3 = start |F| / P3 at the last three builds, 3.0125, 3.0120, 3.0115: 9.85e6, 1.0175e7, 1.294e7 (first differences 3.25e5, 2.765e6; second difference 2.44e6).
Fit: the quadratic through the three points, extrapolated one step (the rule's fit, exact through the three, no residual to report): K3(3.0110) = 1.8145e7, start |F| 1.36e-2, below the gate (1.5e-2, K3 2.0e7): **full step**.
For reference, the last-two linear extrapolation gives 1.5705e7 (1.18e-2) and the three-point least-squares line 1.4485e7 (1.09e-2). The quadratic is the highest and is the one that rules.
Prediction 10: start |F| at 3.0110 is 1.36e-2 (1.15e-2 to 1.75e-2); the range's top is above the gate, so the 3.0110 build's own start must be read against the gate before any call, as before.

## Calls (measured as they land)

Call 1 (01:24:28): |F| 6.98e-05 (3.7e-5, 2.4e-5 to 6e-5: **missed**, above; cut 139), Delta 2.0879696100 (dDelta -3.79e-6), call time 1196 s (1160 to 1235: hit). Call 2 has added 0.100 to 0.116 of call 1's step at the last
four points (+3.8e-7 to +4.4e-7), so the converged Delta will read 2.08796999 to 2.08797005, K 4546 to 4466, above the predicted Delta range 2.08796983 to 91 (K 4650 to 4760): expected miss, to be scored after call 2.

Correction (01:46 UTC): the call 1 note above (and my 01:24 post to t5) said call 2 would add +3.8e-7 to +4.4e-7 and put the converged Delta above its range. That was wrong. Call 2 added +2.56e-7,
0.0675 of call 1's step (3.0120: 0.100), not 0.100 to 0.116.

Call 2 (01:44:47): |F| 8.73e-06 (2e-8, 1e-9 to 1e-6: **missed**, above by 8.7x the top; cut 8 from 6.98e-5), Delta 2.0879698658100465 (dDelta +2.56e-7), call time 1206 s (hit). The cut of 8 is under 10, but
max|dz| 8.08e-2 is far above floor_dz 1e-12, so it is Newton's quadratic regime, not the floor; the run goes on. |F2|/|F1|^2 = 1.79e3 (3.0125 2.7; 3.0120 98; no carry-over). Delta now sits 4711.7 P3 below Delta0:
K 4711.7 after call 2, inside the predicted 4650 to 4760 and Delta inside 2.08796983 to 91, with call 3 still to move it (by well under call 2's 2.6e-7 if the series is converging).
Prediction 7b (after call 2): |F| after call 3: c3 |F2|^2 = 7.6e-11 c3; c3 was 56 and 0.91 at the last two points and the |F2|/|F1|^2 here is 1.8e3, so c3 spans 1 to 2e3: 3e-9 (1e-10 to 2e-7).
|F| after call 4: 1e-13 (1e-19 to 1e-9); 5 calls needed with p 0.60, 4 calls p 0.15, 6 or more p 0.25. Call 3 time 1200 s (1160 to 1235).
Two-in-a-row: |F| after call 1 and after call 2 both above their ranges, one cause (the quadratic constant of this start, whose |F| and K3 are also above the forecast).

Call 3 (02:05:16): |F| 2.29e-10 (3e-9, 1e-10 to 2e-7: hit, near the bottom; cut 3.8e4), Delta 2.0879698649911558 (dDelta -8.19e-10), call time 1216 s (1200, 1160 to 1235: hit). c3 = |F3|/|F2|^2 = 3.0
(c2 1790, so the constant fell by 600). K after call 3 4712.8 (predicted 4707, 4650 to 4760: hit). Prediction 7c (after call 3): |F| after call 4 c4 |F3|^2 = 5.2e-20 c4, c4 from 1 to 300 (c3 was 3.0, 0.91 and 56..223 before):
**5e-19 (5e-20 to 2e-17)**; call 4 ends 02:25 UTC. Call 5 reaches the floor (about 1e-26 to 1e-28), converged at call 5 with p 0.85, 6 calls p 0.12, 4 calls (|F4| < 1e-20) p 0.03.

Call 4 (02:25:37): |F| 3.07e-20 (5e-19, 5e-20 to 2e-17: **missed**, below the bottom by 1.6x, in our favour; cut 7.5e9), c4 = 0.585, Delta 2.0879698649911229 (dDelta -3.29e-14), call time ~1200 s.
Still above 1e-20, so call 5 runs. Prediction 7d: |F| after call 5 at the residual floor, 2e-25 (3e-26 to 2e-24) (call 4 of the last points: 3.48e-28, 8.6e-28, 9.3e-28, 2.97e-27, 3.28e-26; rising as D falls);
converged at call 5 p 0.90, a sixth call p 0.10. Call 5 ends 02:46 UTC.

Call 5 (02:46:01): |F| 7.93e-28 (2e-25, 3e-26 to 2e-24: **missed**, below the bottom by 38x, in our favour; cut 3.9e7), 1210.9 s. Converged (tol, |F| < 1e-20) at call 5 (p 0.90: hit), 5 calls in 6124 s.
Converged Delta 2.0879698649911227774777283732709437941096043528958 (2.08796987, 2.08796983 to 91: hit). K = (Delta0 - Delta) / P3 = 4712.83 (4707, 4650 to 4760: hit).
Own plan of the converged state 1602 steps (1607, 1575 to 1650: hit). Margin 5.958e-4 (5.90e-4, 5.80e-4 to 5.98e-4: hit).
L at the midpoint 3.01175 (between this Delta and the replanned 3.0120's 2.0955240729922207874689097376522706594420014477726): 0.084869 (0.08487, 0.08484 to 0.08489: hit); formula 0.089484; gap -0.004615
(-0.004614: hit); gap widening 286 on 266.
Summary of misses at 3.0115: start |F| (above), K3 (above), |F| after call 1 (above), after call 2 (above, 8.7x over the top), call 4 and call 5 (below, in our favour). Hits: HOLD, margin and its position,
controls, plan on the predicted state, Delta, K, call 3, own plan, L, call count. The start |F| and K3 rose off their trend; c2 jumped to 1790, then c3 fell to 3.0 and c4 to 0.585.
Prediction 8 (replan, redone): the replan on 1602 steps (163 fewer than used; 3.0120: 128) starts from |F| 7.9e-28, already below the floor of 3.0125's; 2 calls p 0.6, 1 call p 0.4; floor |F| 2e-28 (5e-29 to 2e-27);
Delta moves by 3e-28 (1e-29 to 2e-27) (3.0120: -1.65e-28 from a call 4 of 3.3e-26; 3.0125: -5.0e-30). The replan ends 03:07 UTC (1 call) or 03:27 (2 calls).

## Replan, measured (03:05 UTC; `replan.out`)

Replan 02:46:07 to 03:05:47 UTC on the 1602-step own plan: 1 call, 1180 s (1 call p 0.4: hit); |F| 7.93e-28 -> 6.40e-28, cut 1.2, the residual floor. Floor 6.40e-28 (2e-28, 5e-29 to 2e-27: hit).
Delta after the replan 2.0879698649911227774777283732712889207556385455607, moved by +3.4e-30 (3e-28, 1e-29 to 2e-27: **missed**, below the bottom; the standing expectation was under 1e-29, which it meets).
3.0115 closed: converged state 5 calls, replanned on its own plan (1602 steps).
