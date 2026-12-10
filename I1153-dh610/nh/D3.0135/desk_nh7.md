# desk: D 3.0135 at M 320 on the half-node chart, H0 predictor (t5's order 2026-12-10 17:40 UTC; predictions written 17:40 UTC, before the build and before any call)

Inputs: Z1 `../D3.0140/nh3140r_D3.0140_M320.npz` (Delta 2.1246572503242712250650592021318346075542395078334 before the replan, own plan 1596 steps),
Z2 `../D3.0145h/nh3145hr_D3.0145_M320.npz` (2.1316864635191638169623951109858125079623035563022), Z3 `../D3.015/nh3150r_D3.0150_M320.npz`
(2.1386203576293861000513361746711930661797215403357). `--delta0 quad --hold_k 60`: the harmonics k >= 60 of a_h and m_h held at Z1 (3.0140).
Scripts `run_nh7_build.sh`, `run_nh7_pilot.sh` (floor rule `--floor_cut 10` with the new `--floor_dz 1e-12` of main b81c5abaa, no c rule, hard stop
6 h after the pilot's start, then the replan). Gate: start |F| above 1.5e-2 stops the run before any call (per-block reading as for 3.0145).

## Predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) starts far above the held build: |F| 3e4 (3e3 to 1e6; 15.5 at 3.0145, 949 at 3.0140, same
   Delta0 digits). `floor_cut_check.py` and its three controls (off, on, nodz) pass or exit 1 as ordered, before the pilot.
2. HOLD passes: Delta0 2.1175327180447083 (the plain parabola's, from the three Deltas above); changed unknowns only in m_h and a_h; max change 4.5e-3
   (3e-3 to 6e-3; 3.81e-3 at 3.0145, 4.61e-3 at 3.0140).
3. B1 and B2 pass; model margin 5.79e-04 (5.74e-04 to 5.84e-04; 5.8752e-4 at 3.0145 and 5.8323e-4 at 3.0140: -4.3e-6 per step).
4. Plan on the predicted state 1730 steps (1690 to 1790; 1684 and 1708); the converged state's own plan 1597 (1590 to 1605; 1595 and 1596).
5. Start |F| 5.9e-3 (5.1e-3 to 7.1e-3). P3 = 7.5e-10 (spacing 0.0005); K3 5.01e6 (3.0150), 5.50e6 (3.0145), 6.75e6 (3.0140); predicted K3
   7.8e6 (6.8e6 to 9.5e6). The gate (1.5e-2, K3 above 2.0e7) passes.
6. Converged Delta 2.1175297 (2.1175296 to 2.1175298): Delta0 plus the cubic correction -K P3, K = 3550 (3.0150), 3750 (3.0145), 3916 (3.0140),
   predicted 4060 (3980 to 4200), correction -3.05e-6: Delta 2.11752967 (2.11752957 to 2.11752980).
7. Solve: no c rule; the floor rule is on and does not fire (the cuts are far above 10x and each call's max|dz| is above 1e-12 until the last). |F| after call 1
   1.5e-5 (4e-6 to 1e-4; cut 400, 60 to 1500), after call 2 4e-10 (1e-11 to 1e-8), after call 3 3e-17 (1e-20 to 1e-15); converged (|F| < 1e-20) at call 4 p 0.65,
   call 5 p 0.20, call 3 p 0.05, a stop p 0.10. No floor_dz log line.
8. Time: 1160 s per call (1130 to 1180), so 4 calls end 78 min after the start; the replan 1 call ending at |F| 3e-29 (1e-30 to 1e-28), Delta moving by under 1e-29.
9. Local exponent L at the midpoint 3.01375 (neighbouring points 3.0140 and 3.0135): the formula `formula_L(3.01375)` = 0.095996 (computed); measured gaps (L minus
   formula) at 3.01475 and 3.01425: -0.003172, -0.003372; the widening per step 0.000200, so -0.00358 (-0.00356 to -0.00360) at 3.01375: **L 0.09241 (0.09239 to 0.09243)**.
   It follows from prediction 6's Delta (L from Delta 2.11752967: 0.092409; the gap trend gives 0.092421).

## Build, measured (17:59 UTC; `run.out`, `nh3135_build.out`, `nh3135p_build.out`; hp rev b0688f8c)

`floor_cut_check.py` (main b81c5abaa's pilot.py and check, kernel kept): rc 0, and `--mutate=off`, `on`, `nodz` each rc 1, before the pilot (prediction 1, the check part: hit).
Controls: sign rc 1 (B1 -1.41e-02), zero rc 1 (B1 -2.10e-03), plain parabola rc 0 with |F| 1.414e+04 (prediction 1: 3e4, range 3e3 to 1e6: hit). Build: HOLD pass, Delta0
2.1175327180447083243593284481080760735976978772213 bit for bit the plain parabola's (2.1175327180447083 predicted: hit; 640 unknowns changed, all in m_h and a_h, max change 5.285e-03:
prediction 2, 3e-3 to 6e-3: hit); B1 pass, model margin 5.8773e-04 (prediction 3: 5.79e-4, range 5.74e-4 to 5.84e-4: missed, it rose 4.5e-6 where I extended the fall of 4.3e-6);
B2 pass, kernel margin 5.8773e-04, difference 7.7e-10; 1721 tilted steps (prediction 4: 1730, 1690 to 1790: hit); start |F| 6.273e-03 (prediction 5: 5.9e-3, range 5.1e-3 to 7.1e-3: hit;
K3 8.36e6, in 6.8e6 to 9.5e6). Gate 1.5e-2: pass. Pilot started 18:00:07 UTC (unit i1153nh7p; hard stop 00:00 UTC).

## Call 1 (18:19:54 UTC; 1157 s)

|F| 6.27e-03 -> 1.70e-05, cut 369, dDelta -3.46e-06, Delta 2.1175292536490637, |dz| 9.98e-01 (prediction 7: |F| 1.5e-5, range 4e-6 to 1e-4: hit; cut 400, range 60 to 1500: hit;
time 1160 s, 1130 to 1180: hit). Delta after call 1 is already 4.4e-7 below prediction 6's low end (2.1175296): K = (Delta0 - Delta)/P3 = 4620 against the predicted 4060 (3980 to 4200):
**missed**; the later calls move Delta by about 1e-8 (call 1's dDelta / cut), so the converged K stays near 4.6e3. The K series 3550, 3750, 3916 rose by 200 and 166 per step: 4620 is 700 above the last.

## Call 2 (18:39:30 UTC; 1165 s), and a correction to the call 1 score

|F| 1.70e-05 -> 5.80e-10, cut 2.9e4, dDelta +4.01e-07, |dz| 2.65e-02, Delta 2.1175296551345388 (prediction 7: 4e-10, range 1e-11 to 1e-8: hit).
**Correction:** the call 1 note above (K 4620, prediction 6 missed, "later calls move Delta by about 1e-8") was wrong. Call 2 moves Delta by +4.0e-7, 
about 1/9 of call 1's step, not 1/369. With Delta 2.11752965513, K = (Delta0 - Delta)/P3 = 4084, inside prediction 6's 3980 to 4200 (4060), and Delta is inside 2.1175296 to
2.1175298 (2.11752967): **hit**. L at 3.01375 from this Delta (not yet converged) and D 3.0140's replanned Delta: 0.092409 (prediction 9: 0.09241, 0.09239 to 0.09243).

## Call 3 (18:59:05 UTC; 1163 s)

|F| 5.80e-10 -> 4.33e-17, cut 1.34e7, dDelta -1.28e-11, |dz| 3.32e-06, Delta 2.1175296551217175 (prediction 7: 3e-17, range 1e-20 to 1e-15: hit). Floor rule not fired (cut far above 10).
Call 4 due about 19:19 UTC: converged if |F| < 1e-20 (p 0.65 as predicted).

## Call 4 and the converged state (19:18:41 UTC; 4720 s in all)

|F| 4.33e-17 -> 8.60e-28 (cut 5.0e10; the call's |dz| 4.20e-13, dDelta +5.45e-21), converged True at |F| < 1e-20, Delta
2.1175296551217175751945947650777120137037986191924, margin 5.878e-4. Floor rule did not fire; no floor_dz line. `nh3135_D3.0135_M320.npz` (plan 1721 steps; own plan 1584).

Scores of the predictions:
- 1 controls and floor_cut_check: hit (plain 1.414e+4 in 3e3 to 1e6).
- 2 HOLD: Delta0 and changed unknowns hit; max change 5.285e-3 in 3e-3 to 6e-3: hit.
- 3 model margin 5.8773e-4 (predicted 5.79e-4, 5.74e-4 to 5.84e-4): missed, +4.5e-6 per step where I extended -4.3e-6.
- 4 plan on the predicted state 1721 (1690 to 1790): hit. Own plan 1584 (predicted 1597, 1590 to 1605): **missed**, 6 below the range.
- 5 start |F| 6.273e-3 (5.9e-3, 5.1e-3 to 7.1e-3): hit; K3 8.36e6 (7.8e6, 6.8e6 to 9.5e6): hit.
- 6 Delta 2.11752966 (2.11752957 to 2.11752980): hit (2.117529655); K 4083.9 (4060, 3980 to 4200): hit.
- 7 |F| after calls 1, 2, 3: 1.70e-5, 5.80e-10, 4.33e-17 (predicted 1.5e-5, 4e-10, 3e-17): all hit; converged at call 4 (p 0.65): hit; no floor_dz line: hit.
- 8 time 1157, 1165, 1163, 1163 s (1160, 1130 to 1180): hit. The replan prediction (1 call, |F| 3e-29) is scored below.
- 9 L at 3.01375 from the converged Delta and D 3.0140's replanned Delta: 0.0924094 (predicted 0.09241, 0.09239 to 0.09243): hit; formula_L 0.095996 beside it, gap -0.003587 (predicted -0.00358).

## Replan, measured (19:37:40 UTC)

`nh3135r` (`--replan`, 1584 tilted steps = the own plan; 1721 before): 1 call, |F| 8.60e-28 -> 5.44e-28 (a cut under 10x below 1e-20: the floor, converged True), |dz| 1.50e-24, dDelta +1.10e-30,
Delta 2.1175296551217175751945947650788151863759436278890, rc 0, 1133 s. Prediction 8: the replan ends at |F| 3e-29 (1e-30 to 1e-28): 5.44e-28 **missed** (above), the same miss as at 3.0140
(4.1e-28): two in a row for this prediction; Delta moved by under 1e-29: hit. Final state of D 3.0135: `nh3135r_D3.0135_M320.npz`. The 3.0130 desk file already predicts the floor at 5e-28.
