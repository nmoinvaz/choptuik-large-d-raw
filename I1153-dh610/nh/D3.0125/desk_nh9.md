# desk: D 3.0125 at M 320 on the half-node chart, H0 predictor (t5's standing order 2026-12-10 19:19 and 19:38 UTC; predictions written 21:00 UTC, before the build and before any call)

Inputs: Z1 `../D3.0130/nh3130r_D3.0130_M320.npz` (Delta 2.1103004879529559464051412322951013054853867930231 before the replan, own plan 1580 steps; the replan ends about 21:18 UTC and this
build waits for it), Z2 `../D3.0135/nh3135r_D3.0135_M320.npz` (2.1175296551217175751945947650788151863759436278890), Z3 `../D3.0140/nh3140r_D3.0140_M320.npz`
(2.1246572503242712250650592021314401771016290019307). `--delta0 quad --hold_k 60` (the harmonics k >= 60 of a_h and m_h held at Z1). Scripts `run_nh9_build.sh`, `run_nh9_pilot.sh`
(floor rule `--floor_cut 10` with `--floor_dz 1e-12`, no c rule, hard stop 6 h after the pilot's start, then the replan). Gate: start |F| above 1.5e-2 stops the run before any call.
Standing order: continue down by 0.0005 per point while each point converges, its start passes the gate and the controls fire; stop and report if a start fails its gate, a run ends on a
stop rule, or a prediction misses by more than its stated range twice in a row (the replan floor counts as a miss only outside 1e-28 to 2e-27). Misses carried: none from 3.0130
(every prediction hit); 3.0135: model margin, own plan, each once.

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 6e5 (1e5 to 3e6; 15.5, 949, 1.4e4, 1.21e5 at the last four, ratios 61, 15, 8.6, 8.6).
2. HOLD passes: Delta0 2.10296974881798634 (the plain parabola's, 3 d(3.0130) - 3 d(3.0135) + d(3.0140)); changed unknowns only in m_h and a_h; max change 5.7e-3
   (5.3e-3 to 6.2e-3; 3.81e-3, 4.61e-3, 5.285e-3, 5.542e-3 at the last four).
3. B1 and B2 pass; model margin 5.92e-04 (5.88e-04 to 5.97e-04; 5.8752e-4, 5.8323e-4, 5.8773e-4, 5.9006e-4).
4. Plan on the predicted state 1730 steps (1710 to 1760; 1684, 1708, 1721, 1724); the converged state's own plan 1577 (1562 to 1592; 1595, 1596, 1584, 1580).
5. Start |F| 8.3e-3 (7.4e-3 to 9.8e-3). P3 = 7.5e-10; K3 6.75e6, 8.36e6, 9.58e6 at the last three (ratios 1.24, 1.15); predicted K3 1.10e7 (9.8e6 to 1.30e7). The gate (1.5e-2, K3 2.0e7) passes.
6. Converged Delta 2.1029664 (2.1029663 to 2.1029665): Delta0 minus K P3, K = 3916, 4084, 4253 at the last three (steps 168, 169), predicted 4423 (4350 to 4500), correction -3.32e-6:
   Delta 2.10296643 (2.10296637 to 2.10296649).
7. Solve: no c rule; the floor rule is on and does not fire; no floor_dz log line. |F| after call 1 2.4e-5 (1.2e-5 to 5e-5; cuts 445, 398, 369, 356 expected 345), after call 2 1.7e-9
   (4e-10 to 6e-9; |F2| / |F1|^2 was 2.0, 1.96, 3.5), after call 3 3e-16 (5e-17 to 1.5e-15); converged (|F| < 1e-20) at call 4 p 0.75, call 5 p 0.12, a stop p 0.10.
8. Time: 1165 s per call (1140 to 1195), so 4 calls end 79 min after the start. The replan: 1 call ending at the floor, |F| 5e-28 (1e-28 to 2e-27), Delta moving by under 1e-29.
9. Local exponent L at the midpoint 3.01275 (neighbouring points 3.0130 and 3.0125): formula_L(3.01275) = 0.092839 (computed); measured gaps (L minus formula) at 3.01475, 3.01425, 3.01375,
   3.01325: -0.003172, -0.003372, -0.003587, -0.003816 (widening 200, 215, 229), so -0.004059 (-0.00404 to -0.00408) at 3.01275: **L 0.08878 (0.08876 to 0.08880)**.
   From prediction 6's Delta: 0.088776.

## Build, measured (21:19 UTC; `run.out`, `nh3125_build.out`, `nh3125p_build.out`; hp rev b0688f8c)

Controls: sign rc 1 (B1 -1.45e-02), zero rc 1 (B1 -2.20e-03), plain parabola rc 0 with |F| 1.647e+07 (prediction 1: 6e5, range 1e5 to 3e6: **missed**, 27x above the range's top; 3.0140 missed it too, 3.0135 and
3.0130 hit). Build: HOLD pass, Delta0 2.1029697488179863386966986037771184389057862934924 bit for bit the plain parabola's (prediction 2: 2.10296974881798634: hit; 640 unknowns changed, all in m_h and
a_h, max change 6.616e-03 in 5.3e-3 to 6.2e-3: **missed**, above); B1 pass, model margin 5.8546e-04 (prediction 3: 5.92e-4, 5.88e-4 to 5.97e-4: **missed**, below; 5.9006e-4 at 3.0130); B2 pass, difference
3.8e-10; 1676 tilted steps (prediction 4: 1730, 1710 to 1760: **missed**, 48 below 3.0130's 1724, where the steps had risen at each of the last four points); start |F| 7.389e-03 (prediction 5: 8.3e-3, 7.4e-3 to
9.8e-3: **missed** by 1e-5 below the range's low end; K3 9.85e6 in 9.8e6 to 1.30e7: hit). Gate 1.5e-2: pass. Pilot started at the time in `pilot.out` (unit i1153nh9p, hard stop 6 h later).
Two-in-a-row check, by quantity: plain control (3.0130 hit, now missed), HOLD max change (hit, now missed), margin (hit at 3.0130; missed 3.0135, now), plan on the predicted state (hit, now missed), start |F| (hit, now
missed): no quantity misses at two consecutive points, so the march goes on. The step count, the margin and the plain control all moved together here: a change in the tilted structure between 3.0130 and 3.0125, not a trend.
