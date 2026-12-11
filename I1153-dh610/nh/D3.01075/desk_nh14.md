# D 3.01075 (M 320, nh chart, half step 2.5e-4): forecasts, written before the build (08:44 UTC 11 Dec 2026)

Order (t5, 08:43 UTC): the same step and recipe (H0 predictor, `--delta0 quad --hold_k 60`) and stop rules (gate 1.5e-2; it_max 8; floor_cut 10; 6 h; halve the step if the start's forecast exceeds the gate; the 3.01125 rule of calls 1 and 2 both above range), seeded from the parabola through Z1 3.0110r, Z2 3.01125r, Z3 3.0115r;
the exponent extrapolation's Delta beside the parabola's; the last-D replan on its own plan after convergence.
Spacings 0.00025, 0.0005, 0.00075: P3 = 9.375e-11 (3.0110: 1.25e-10). The 3.0110 replan (running) is scored in `../D3.0110/desk_nh13.md`; this build waits for its state nh3110r.

## The two Delta extrapolations (computed from the converged Deltas of 3.0115r, 3.01125 and 3.0110; `formula_L` of hp/lowD_logslope.py, mpmath at 40 digits)

Deltas: 3.0115r 2.08796986499112277747772837327129, 3.01125 2.0841496731755452006721038117838680, 3.0110 2.0803005935357233670897420272472879847810803787544.
1. The parabola through the three: Delta0 = **2.0764226260717** (Delta0 - Delta(3.0110) = -3.877967e-3).
2. The exponent extrapolation: L = (Dm - 3)(Db - Da)/(b - a)/mean(Da, Db). The gap L - formula_L(Dm) by midpoint: -0.004615 (3.01175), -0.004846 (3.011375), **-0.005016 (3.011125)** (the forecast for the last was -0.005011, range -0.00506 to -0.00496: hit; L 0.082260 against 0.08227 (0.08222 to 0.08232): hit).
   Widening per interval: 231e-6 over 0.000375, then 170e-6 over 0.00025 (680e-6 per 0.001 against 616e-6): next 0.00025 widens by 184e-6 (178e-6 to 192e-6): gap(3.010875) = **-0.005200 (-0.005190 to -0.005210)**; formula_L(3.010875) = 0.086367; L = 0.081167.
   Solving L for Delta(3.01075) given Delta(3.0110): **2.0764225578** (gap -0.00519: 2.0764220805; gap -0.00521: 2.0764230351). It differs from the parabola's Delta0 by -6.8e-8.
3. Today's errors: the parabola's Delta0 was +1.63e-7 (3.0110) and +1.14e-6 (3.01125) above the converged value, the exponent forecast -2.3e-7 (3.0110). Forecast for the converged Delta: **2.0764225 (2.0764215 to 2.0764235)**, which covers both. The comparison afterwards: which of the two is nearer.
   Delta0 - Delta: 4e-7 (-3e-7 to 1.3e-6).

## Build and start (kernel on the new chart, max over all blocks)

K3 = start |F| / own P3: 9.85e6, 1.0175e7, 1.294e7, 1.739e7, 5.41e7 (3.0125 to 3.0110). The last step grew x3.1; next 8.5e7 (4.3e7 to 1.7e8).
4. Start |F| = 8.5e7 * 9.375e-11 = **8e-3 (4e-3 to 1.6e-2)**; p(above the gate 1.5e-2) = 0.12. The full step stands by the rule (the forecast is under the gate); if the build comes out above 1.5e-2 there is no call and the step is halved.
5. Plain parabola control (`--hold_k 0`): 1e11 to 1e12 (3.0110: 1.55e11). HOLD max change 7e-3 (5e-3 to 1.1e-2) (3.0110: 7.07e-3). Margin 5.87e-4 (5.84e-4 to 5.91e-4), min(c-x) -2.37e-3 (-2.35e-3 to -2.39e-3). Plan on the predicted state 1900 (1750 to 2100) (3.0110: 1868).
6. The horizon block 21 (m, k about 159) holds the maximum, p 0.8.

## Solve (calls: |F| after each, with range)

3.0110 went 6.76e-3 -> 2.07e-2 (rise 3.06x), 2.12e-3, 4.80e-5, 1.51e-6, 7.56e-10, 1.02e-15, 5.64e-27; 3.01125 went 4.08e-3 -> 1.07e-3, 2.53e-5, 1.42e-8, 4.70e-12, 1.83e-22. The call-1 cut fell from 3.8 to 0.33 as the start rose: next about 0.12.
7. Call 1: **6e-2 (1.5e-2 to 3e-1)** (a rise of 7x; the 3.0110 rise was 3.06x). Call 2: **1.5e-2 (1.5e-3 to 1e-1)**. Call 3: **1e-3 (3e-5 to 2e-2)**. Call 4: **1e-5 (1e-8 to 1e-3)**. Call 5: **1e-9 (1e-14 to 1e-6)**. Calls 6 and 7 follow the quadratic regime; after the first sub-1e-3 call c is 5 to 2e3.
8. Calls to |F| < 1e-20: 7 calls p 0.25, 8 calls p 0.35, 9 or more p 0.4 (it_max 8 ends the run at call 8: then resumed under the same floor rule). Per call 1290 s (1210 to 1380) on about 1900 steps.
9. Stop rules as in 3.01125: if calls 1 and 2 both end above their ranges the run stops and t5 decides. The gate (|F| < 1e-3 within 3 calls) passes with p 0.45.
10. Delta after call 1 (not the converged one) differs from Delta0 by about +4e-6 (3.0110: +3.66e-6): the unconverged call-1 Delta is not a forecast.
11. Own plan of the converged state: **1850 (1650 to 2100)** (3.0110: 1766, 3.01125: 1804). The replan: 2 calls p 0.55, 1 call p 0.35; floor **5e-29 (1e-29 to 1e-27)** counts as a hit, otherwise a miss.

## Build, measured (09:03 to 09:05 UTC; `run.out`, `nh31075*_build.out`, `diag/nhb_a.out`; hp rev 50a92af3)

Controls: sign rc 1, zero rc 1 (pass); plain parabola (`--hold_k 0`) start |F| 1.361e+14. The held build: Delta0 2.0764226260716572767306430196674653243250448697856 (bit for bit the plain parabola's; 640 unknowns changed, all in m_h and a_h; max change 9.886e-3).
Start |F| **9.805e-3**, 1965 tilted steps (plan on the predicted state), margin 5.9788e-4, min(c-x) -2.3988e-3, <c-x> 0.0193. Gate 1.5e-2: passes. The horizon block 21 holds it (m, k 160: 9.81e-3), next the node 5->6 block 1.87e-3 (p, k 64) and the valley 1.55e-3.
Scores: 4 start |F| 9.805e-3 vs 8e-3 (4e-3 to 1.6e-2): **hit** (K3 = 9.805e-3 / 9.375e-11 = 1.05e8; forecast 8.5e7). 5 plain control 1.36e14 vs 1e11 to 1e12: **missed above**; HOLD change 9.886e-3 vs 7e-3 (5e-3 to 1.1e-2): hit; margin 5.979e-4 vs 5.87e-4 (5.84e-4 to 5.91e-4): **missed above**; min(c-x) -2.3988e-3 vs -2.37e-3 (-2.35e-3 to -2.39e-3): **missed below by 1e-5**; plan 1965 vs 1900 (1750 to 2100): hit. 6 horizon block holds the maximum: hit.
Pilot unit i1153nh14p started 09:05 UTC (`run_nh14_pilot.sh`, same flags as 3.0110).

## Scores, pilot

Call 1 (09:05:51 to 09:28:11 UTC, 1340 s; forecast 1290 s (1210 to 1380): hit): |F| 9.81e-3 -> **1.83e-2** (forecast 6e-2, range 1.5e-2 to 3e-1: **hit at the bottom**; a rise of 1.87x against 3.06x at 3.0110 and the forecast's 7x). max|dz| 2.17, dDelta -4.07e-6 (Delta 2.0764185531). c1 = 1.83e-2 / (9.81e-3)^2 = 190 (3.0110: 453). Not a floor. The stop rule needs calls 1 and 2 both above range: call 1 is inside.
Call 2 forecast refined at 09:29 UTC from c2 (3.0110: 4.9; 3.01125: 22): c 5 to 22 gives 1.7e-3 to 7.4e-3: **3e-3 (8e-4 to 2e-2)**, inside the first range 1.5e-3 to 1e-1 except its lower end; the stop rule's range stays the first one. Call 2 ends ~09:50.

Call 2 (09:28:11 to 09:50:31 UTC, 1340 s): |F| 1.83e-2 -> **9.15e-3** (first forecast 1.5e-2, range 1.5e-3 to 1e-1: **hit**; refined forecast 3e-3, range 8e-4 to 2e-2: **hit**, 3.1x above the central value). Cut 2.0, max|dz| 1.10, dDelta -1.98e-7 (Delta 2.0764183550). c2 = 9.15e-3 / (1.83e-2)^2 = 27 (c: 190, 27; 3.0110: 453, 4.9). Not a floor. Stop rule (calls 1 and 2 both above range): call 1 and call 2 both inside: **not triggered**.
The cut of 2 is the smallest of any call 2 so far (3.0110: 9.8; 3.01125: 4.2): the run is still in the nonlinear regime (|dz| 1.1). Call 3 forecast, written 09:52 UTC (ends ~10:12): c 10 to 50 gives 8e-4 to 4e-3: **1.5e-3 (1e-4 to 6e-3)**; the gate (|F| < 1e-3 at the end of call 3) passes with p 0.35. If it fails, the pilot's gate stops the run at call 3 and t5 decides (halve the step, per the rule).

Call 3 (09:50:31 to 10:12:52 UTC, 1341 s): |F| 9.15e-3 -> **5.33e-3** (forecast 1.5e-3, range 1e-4 to 6e-3: **hit at the top**), cut 1.72, max|dz| 0.641, Delta 2.0764186114 (dDelta +5.8e-8). c3 = 5.33e-3 / (9.15e-3)^2 = 64 (c: 190, 27, 64). The pilot's gate stopped it (|F| not below 1e-3 after 3 calls; rc 1), as forecast p 0.65. Written `nh31075_D3.010750_M320.npz` (|F| 5.33e-3, not converged), kept with the log and the three builds.
t5's rule (09:51 UTC): call 3 cut |F| by less than 3x: halve at once to D 3.010875, parabola seed, same recipe. Done below (`../D3.010875/`).
Delta after three calls (2.0764186114) is 4.1e-6 below the parabola's Delta0 and 3.9e-6 below the exponent forecast, both seeds (the bottom of the converged range 2.0764215 is 2.9e-6 above it); the iterates 2.07641855, 2.07641836, 2.07641861 have stayed within 3e-7 of each other since call 1. At 3.0110 the call-1 Delta was +3.7e-6 off the final and came back, so this Delta is not yet a converged value.
