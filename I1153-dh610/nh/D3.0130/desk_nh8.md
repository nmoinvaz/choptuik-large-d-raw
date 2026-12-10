# desk: D 3.0130 at M 320 on the half-node chart, H0 predictor (t5's order 2026-12-10 19:19 UTC; predictions written 19:20 UTC, before the build and before any call)

Inputs: Z1 `../D3.0135/nh3135r_D3.0135_M320.npz` (Delta 2.1175296551217175751945947650777120137037986191924, own plan 1584 steps; the replan of D 3.0135 ends about 19:38 UTC and this
build waits for it), Z2 `../D3.0140/nh3140r_D3.0140_M320.npz` (2.1246572503242712250650592021314401771016290019307), Z3 `../D3.0145h/nh3145hr_D3.0145_M320.npz`
(2.1316864635191638169623951109858125079623035563022). `--delta0 quad --hold_k 60` (the harmonics k >= 60 of a_h and m_h held at Z1). Scripts `run_nh8_build.sh`, `run_nh8_pilot.sh`
(floor rule `--floor_cut 10` with `--floor_dz 1e-12`, no c rule, hard stop 6 h after the pilot's start, then the replan). Gate: start |F| above 1.5e-2 stops the run before any call.
Standing order (t5, 19:19 UTC): continue down by 0.0005 per point while each point converges, its start passes the gate and the controls fire; stop and report if a start fails its gate,
a run ends on a stop rule, or a prediction misses by more than its stated range twice in a row. Misses so far, by prediction: 3.0140: plain control start, replan |F|; 3.0135: model
margin, own plan (the 3.0135 replan's |F| is scored at its end).

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 2e5 (3e4 to 3e6; 15.5, 949, 1.414e4 at 3.0145, 3.0140, 3.0135, ratio about 15).
2. HOLD passes: Delta0 2.1103036779115028673510017998246280177 (the plain parabola's, 3 d(3.0135) - 3 d(3.0140) + d(3.0145)); changed unknowns only in m_h and a_h; max change 5.9e-3
   (5.2e-3 to 6.8e-3; 3.81e-3, 4.61e-3, 5.285e-3 at the last three).
3. B1 and B2 pass; model margin 5.88e-04 (5.84e-04 to 5.93e-04; 5.8752e-4, 5.8323e-4, 5.8773e-4 at the last three, not monotone).
4. Plan on the predicted state 1735 steps (1710 to 1770; 1684, 1708, 1721); the converged state's own plan 1585 (1570 to 1600; 1595, 1596, 1584).
5. Start |F| 7.9e-3 (7.0e-3 to 9.4e-3). P3 = 7.5e-10; K3 5.50e6, 6.75e6, 8.36e6 at the last three (ratios 1.23, 1.24); predicted K3 1.05e7 (9.3e6 to 1.25e7). The gate (1.5e-2, K3 2.0e7) passes.
6. Converged Delta 2.1103005 (2.1103004 to 2.1103006): Delta0 minus K P3, K = 3750, 3916, 4084 at the last three (steps 166, 168), predicted 4255 (4180 to 4350), correction -3.19e-6: Delta
   2.11030049 (2.11030042 to 2.11030054).
7. Solve: no c rule; the floor rule is on and does not fire; no floor_dz log line. |F| after call 1 2.3e-5 (1.0e-5 to 6e-5; cuts 445, 398, 369, 345 expected), after call 2 1.1e-9 (3e-10 to 5e-9),
   after call 3 1e-16 (2e-17 to 5e-16); converged (|F| < 1e-20) at call 4 p 0.70, call 5 p 0.15, call 3 p 0.05, a stop p 0.10.
8. Time: 1163 s per call (1135 to 1190), so 4 calls end 78 min after the start. The replan: 1 call ending at the floor, |F| 5e-28 (1e-28 to 2e-27; 4.1e-28 at 3.0140, which I mispredicted as
   3e-29), Delta moving by under 1e-29.
9. Local exponent L at the midpoint 3.01325 (neighbouring points 3.0135 and 3.0130): formula_L(3.01325) = 0.094441 (computed); measured gaps (L minus formula) at 3.01475, 3.01425, 3.01375:
   -0.003172, -0.003372, -0.003587 (widening 200, 215 per step), so -0.003817 (-0.00380 to -0.00384) at 3.01325: **L 0.09062 (0.09060 to 0.09064)**. From prediction 6's Delta: 0.090625.

## Build, measured (19:39 UTC; `run.out`, `nh3130_build.out`, `nh3130p_build.out`; hp rev b0688f8c)

t5's 19:38 ruling: the replan floor counts as a miss only outside 1e-28 to 2e-27; two misses of one quantity whose cause is corrected in the next desk file do not stop the march; any other second miss does.
Controls: sign rc 1 (B1 -1.43e-02), zero rc 1 (B1 -2.15e-03), plain parabola rc 0 with |F| 1.211e+05 (prediction 1: 2e5, range 3e4 to 3e6: hit). Build: HOLD pass, Delta0
2.1103036779115028673510017998279252098336033558676 bit for bit the plain parabola's (prediction 2: 2.11030367791150287: hit; 640 unknowns changed, all in m_h and a_h, max change 5.542e-03 in 5.2e-3 to 6.8e-3: hit);
B1 pass, model margin 5.9006e-04 (prediction 3: 5.88e-4, 5.84e-4 to 5.93e-4: hit); B2 pass, difference 4.8e-10; 1724 tilted steps (prediction 4: 1735, 1710 to 1770: hit); start |F| 7.187e-03 (prediction 5: 7.9e-3,
7.0e-3 to 9.4e-3: hit, near the low end; K3 9.58e6 in 9.3e6 to 1.25e7). Gate 1.5e-2: pass. Pilot started 19:39:58 UTC (unit i1153nh8p, hard stop 01:39 UTC).

## Call 1 (19:59:47 UTC; 1159 s)

|F| 7.19e-03 -> 2.02e-05, cut 356, dDelta -3.59e-06, |dz| 1.41, Delta 2.1103000850558065 (prediction 7: |F| 2.3e-5, range 1e-5 to 6e-5: hit; cut 345 expected; time 1163 s, 1135 to 1190: hit).
Delta is not scored here: at 3.0135 call 2 moved it by +4.0e-7 (0.116 of call 1's step), so the converged Delta is read after call 2 (prediction 6: 2.11030049, 2.11030042 to 2.11030054).

## Call 2 (20:19:28 UTC; 1169 s)

|F| 2.02e-05 -> 1.41e-09, cut 1.4e4, dDelta +4.03e-07, |dz| 3.48e-02, Delta 2.1103004879764704 (prediction 7: 1.1e-9, range 3e-10 to 5e-9: hit; prediction 6: Delta 2.11030049, 2.11030042 to 2.11030054: hit).
K = (Delta0 - Delta)/P3 = 4253 (predicted 4255, 4180 to 4350: hit). L at 3.01325 from this Delta (not yet converged) and D 3.0135's replanned Delta: 0.090625 (prediction 9: 0.09062, 0.09060 to 0.09064: hit).

## Call 3 (20:39:11 UTC; 1171 s)

|F| 1.41e-09 -> 1.37e-16, cut 1.03e7, dDelta -2.35e-11, |dz| 3.56e-06, Delta 2.1103004879529559 (prediction 7: 1e-16, range 2e-17 to 5e-16: hit). Floor rule not fired. Call 4 due about 20:58 UTC.

## Call 4 and the converged state (20:59:01 UTC; 4749 s in all)

|F| 1.37e-16 -> 9.30e-28 (cut 1.5e11), converged True at |F| < 1e-20, Delta 2.1103004879529559464051412322951013054853867930231, margin 5.901e-4. Floor rule did not fire; no floor_dz line.
`nh3130_D3.0130_M320.npz` (plan 1724 steps; own plan 1580).

Scores of the predictions:
- 1 plain control 1.211e+5 (2e5; 3e4 to 3e6): hit. 2 HOLD: Delta0 and max change 5.542e-3 (5.2e-3 to 6.8e-3): hit. 3 margin 5.9006e-4 (5.88e-4; 5.84e-4 to 5.93e-4): hit.
- 4 plan on the predicted state 1724 (1735; 1710 to 1770): hit; own plan 1580 (1585; 1570 to 1600): hit.
- 5 start |F| 7.187e-3 (7.9e-3; 7.0e-3 to 9.4e-3): hit; K3 9.58e6 (1.05e7; 9.3e6 to 1.25e7): hit.
- 6 Delta 2.1103004880 (2.11030049; 2.11030042 to 2.11030054): hit; K 4253.3 (4255; 4180 to 4350): hit.
- 7 |F| after calls 1, 2, 3: 2.02e-5, 1.41e-9, 1.37e-16 (2.3e-5, 1.1e-9, 1e-16): all hit; converged at call 4 (p 0.70): hit; no floor_dz line: hit.
- 8 call times 1159, 1169, 1171, 1171 s (1163; 1135 to 1190): hit. The replan is scored below.
- 9 L at 3.01325 from the converged Delta and D 3.0135's replanned Delta: 0.0906247 (0.09062; 0.09060 to 0.09064): hit; formula_L 0.094441, gap -0.0038164 (predicted -0.003817).
Every prediction of D 3.0130 hit; no misses to carry.

## Replan, measured (21:18:07 UTC)

`nh3130r` (`--replan`, 1580 tilted steps = the own plan; 1724 before): 1 call, |F| 9.30e-28 -> 1.82e-27 (floor, converged True), Delta 2.1103004879529559464051412322940412736439960584096
(dDelta -1.06e-30), rc 0, 1140 s. Prediction 8: |F| 5e-28 (1e-28 to 2e-27): hit; Delta moved by under 1e-29: hit. Final state of D 3.0130: `nh3130r_D3.0130_M320.npz`.
