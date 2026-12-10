# desk: D 3.0120 at M 320 on the half-node chart, H0 predictor (t5's standing order 2026-12-10 19:19, 19:38 and 21:20 UTC; predictions written 22:40 UTC, before the build and before any call)

Inputs: Z1 `../D3.0125/nh3125r_D3.0125_M320.npz` (Delta 2.1029664357727374573072108925630968095554543630206, own plan 1590 steps; the replan ends about 22:58 UTC and the build waits for it),
Z2 `../D3.0130/nh3130r_D3.0130_M320.npz` (2.1103004879529559464051412322951013054853867930231), Z3 `../D3.0135/nh3135r_D3.0135_M320.npz` (2.1175296551217175751945947650788151863759436278890).
`--delta0 quad --hold_k 60` (the harmonics k >= 60 of a_h and m_h held at Z1). Scripts `run_nh10_build.sh`, `run_nh10_pilot.sh` (floor rule `--floor_cut 10` with `--floor_dz 1e-12`, no c rule,
hard stop 6 h after the pilot's start, then the replan). Gate: start |F| above 1.5e-2 stops the run before any call.
Standing order as at 3.0125. t5's 21:20 order: predictions redone from the 3.0125 regime, not the older trend; stop after 3.0125 instead of building if the projected margin at 3.0120 is
below half of today's. The profile of the 3.0125 states (`../D3.0125/profile_note.md`): the margin is flat at 5.80e-4 to 5.90e-4 over six D, so the projection is 5.85e-4 (5.75e-4 to 5.95e-4),
twice the 2.9e-4 threshold: build. Misses carried from 3.0125 (each once): plain control, HOLD max change, model margin, plan on the predicted state, start |F|.
Because those five were all above or below their ranges together, every range below is centred on the 3.0125 value plus the trend of the last two points, and made wider than before.

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 3e8 (2e7 to 1e10; 1.21e5 then 1.647e7 at the last two, ratios 8.6, 136).
2. HOLD passes: Delta0 2.09552749858106211 (the plain parabola's, 3 d(3.0125) - 3 d(3.0130) + d(3.0135)); changed unknowns only in m_h and a_h; max change 7.4e-3
   (6.6e-3 to 8.4e-3; 5.285e-3, 5.542e-3, 6.616e-3 at the last three, steps 0.26e-3, 1.07e-3).
3. B1 and B2 pass; model margin 5.88e-04 (5.80e-04 to 5.95e-04; 5.8323e-4, 5.8773e-4, 5.9006e-4, 5.8546e-4), its xi 0.00982 (0.00975 to 0.00990; falls 1.0e-4 per step), theta index 70 or 71,
   min(c-x) -2.255e-3 (-2.24e-3 to -2.28e-3; -5.2e-5 per step).
4. Plan on the predicted state 1670 steps (1620 to 1730; 1708, 1721, 1724, 1676); the converged state's own plan 1590 (1572 to 1608; 1584, 1580, 1590).
5. Start |F| 7.6e-3 (6.8e-3 to 8.8e-3). P3 = 7.5e-10; K3 8.36e6, 9.58e6, 9.85e6 at the last three; predicted K3 1.01e7 (9.1e6 to 1.17e7). The gate (1.5e-2, K3 2.0e7) passes.
6. Converged Delta 2.09552406 (2.09552403 to 2.09552409): Delta0 minus K P3, K = 4084, 4253, 4417 at the last three (steps 169, 164), predicted 4579 (4540 to 4620), correction -3.43e-6.
7. Solve: no c rule; the floor rule is on and does not fire; no floor_dz log line. |F| after call 1 3.5e-5 (2.2e-5 to 6e-5; cuts 369, 356, 244), after call 2 3.3e-9
   (1e-9 to 1e-8; |F2| / |F1|^2 was 1.96, 3.5, 2.66), after call 3 6e-16 (1e-16 to 3e-15; |F3| / |F2|^2 was 104 planned, 56 measured); converged (|F| < 1e-20) at call 4 p 0.75, call 5 p 0.12, a stop p 0.10.
8. Time: 1162 s per call (1140 to 1195), so 4 calls end 78 min after the start. The replan: 1 call ending at the floor, |F| 5e-28 (1e-28 to 2e-27), Delta moving by under 1e-29.
9. Local exponent L at the midpoint 3.01225 (neighbouring points 3.0125 and 3.0120): formula_L(3.01225) = 0.091188 (computed); measured gaps (L minus formula) at 3.01375, 3.01325, 3.01275:
   -0.003587, -0.003816, -0.004063 (widening 229, 247), so -0.004327 (-0.00430 to -0.00435; widening 264) at 3.01225: **L 0.08686 (0.08684 to 0.08689)**.

## Build, measured (23:00 UTC; `run.out`, `nh3120_build.out`, `nh3120p_build.out`; hp rev b0688f8c)

Controls: sign rc 1, zero rc 1 (1: hit); plain parabola rc 0 with |F| 3.639e+08 (3e8, 2e7 to 1e10: hit). HOLD pass, Delta0 2.0955274985810621079008037458709687850078311608003 bit for bit the plain parabola's
(2.09552749858106211: hit); 640 unknowns changed, all in m_h and a_h, max change 7.627e-03 (7.4e-3, 6.6e-3 to 8.4e-3: hit). B1 and B2 pass, model margin 5.9177e-04 (5.88e-4, 5.80e-4 to 5.95e-4: hit)
at xi 0.00983 (0.00982, 0.00975 to 0.00990: hit), theta index 71 (70 or 71: hit), min(c-x) -2.2575e-03 (-2.255e-3, -2.24e-3 to -2.28e-3: hit); B2 difference 3.7e-11.
Plan on the predicted state 1751 steps (1670, 1620 to 1730: **missed**, 21 above the top; 3.0125 missed it too, at 1676 below 1710): the series 1708, 1721, 1724, 1676, 1751 is not monotone, and the 3.0125 range
(1710 to 1760) and the 3.0120 range were both centred on a trend the points do not follow. Start |F| 7.631e-03 (7.6e-3, 6.8e-3 to 8.8e-3: hit); K3 = 1.0175e7 (1.01e7, 9.1e6 to 1.17e7: hit). Gate 1.5e-2: pass.
The plain-parabola control's 3.639e8 at 3.0120 against 1.647e7 at 3.0125 (22x) is the growth of the k >= 60 content the hold removes.
Two-in-a-row check, by quantity: the plan on the predicted state missed at 3.0125 and at 3.0120 (the other four missed at 3.0125 hit now). The order's rule stops the march here; the pilot is **not started**, awaiting t5.
