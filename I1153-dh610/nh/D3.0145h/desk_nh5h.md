# desk: D 3.0145 with the H0 predictor (t5's order 2026-12-10 14:33 UTC; written before the build runs and before any call)

The predictor holds the horizon data's harmonics k >= 60 (a_h, m_h) at the last state (rule for the next D, also in `../desk_nh.md`).
Code: `march_rn.py --hold_k 60` (branch `wip/i1153-nh-hold`, 09743221); the check HOLD in the build requires Delta0 to be the plain
parabola's bit for bit and every changed unknown to lie in m_h or a_h. Scripts `run_nh5h_build.sh`, `run_nh5h_pilot.sh`.
Predictions 2-8 of `../D3.0145/desk_nh5.md` stand for the solve (same recipe, rules and guard).

## Build predictions

1. Controls: sign and zero exit 1; the plain parabola (`--hold_k 0`) reproduces the start of 15.5 (kernel |F| 1.550e+01) and its Delta0.
2. HOLD passes: Delta0 2.1316892765082813598676521305669391167480997639201 (the plain parabola's), changed unknowns only in m_h, a_h,
   max change 3.8e-3 (the desk check's H0).
3. B1 and B2 pass; model margin 5.875e-04 (5.70e-04 to 5.90e-04): the design is made from the march of the held state, and the
   held harmonics sit at the horizon, far from the valley where the margin is set. The plan 1684 steps (1670 to 1700).
4. Start |F| 4.12e-3 (4.0e-3 to 4.3e-3), horizon block 4.12e-3 (m channel, k 160), block 6 3.84e-3: the desk check's H0 on the same plan.
   The bar 1.5e-2 passes.
5. Call 1: the cut is set by block 6 (3.8e-3) and the horizon m residual; 1.7 (1.2 to 4), |F| after call 1 2.4e-3 (1.0e-3 to 3.5e-3).
   Quadratic after: the sequence of prediction 3 of `desk_nh5.md`. A call-1 cut under 1.5 stops the run.

## Build, measured (14:37 UTC; `run.out`, `nh3145h_build.out`, `nh3145p_build.out`)

Controls: sign rc 1 (B1 -1.37e-02), zero rc 1 (B1 -2.00e-03), plain parabola rc 0 with |F| 1.550e+01 (as the 3.0145 build, Delta0 the same digits). Build: HOLD pass (Delta0 2.1316892765082813598676521305669391167480997639201, bit for bit the plain parabola's; 640 unknowns changed, all in m_h and a_h; max change 3.810e-03); B1 pass, model margin 5.8752e-04; B2 pass, kernel margin 5.8752e-04 (difference 2.1e-11); 1684 steps; start |F| 4.125e-03 (bar 1.5e-2: pass). Predictions 1-4 hit (margin inside the range, start |F| 4.125e-3 in 4.0e-3 to 4.3e-3).

## Solve, measured (15:36 UTC)

| call | \|F\| | cut | c_k = F_k / F_(k-1)^2 | Delta | \|dz\| |
|---|---|---|---|---|---|
| 0 | 4.12e-03 | | | 2.1316892765082813 | |
| 1 | 9.25e-06 | 445 | 0.545 | 2.1316861306531636 | 5.09e-01 |
| 2 | 1.54e-10 | 6.0e4 | 1.80 | 2.1316864635232080 | 1.74e-02 |
| 3 | 1.07e-17 | 1.4e7 | 451 | 2.1316864635191637 | 1.91e-06 |

The guard stopped the pilot at 15:35:33 (call 3: c = 451 above 10 c_1 = 5.45, |F| 1.07e-17 above 1e-20), killing call 4 at its start (checkpoint
`nh3145h_D3.0145_M320_ckpt.npz`, state 3). Not resumed: the order's rule says stop. Scores: call 1 cut (1.7 predicted, 445 measured) missed;
|F| after call 2 (1.4e-8, range 1e-9 to 6e-7; measured 1.5e-10) missed, better; Delta after call 1 in range (2.131684 to 2.131689).

## Resume predictions (written 15:37 UTC, before call 4 starts)

t5's order (15:36): resume from the checkpoint under the floor rule (cut < 10x ends the run), no c rule, hard stop 20:37 UTC, then the replan.
`run_nh5h_resume.sh`. I withdraw my "one call" estimate and the 5e-32 quadratic one as my number: the three cuts fit a linear floor better.

Fit: the ratio r_k = |F_k| / |F_(k-1)| as a + b |F_(k-1)|. Calls 2 and 3 (r 1.7e-5 at |F| 9.25e-6, r 7.0e-8 at 1.54e-10) give b = 1.8 (the quadratic
constant c) and a = 6.9e-8, a linear part of 1.4e7 per call. Two points, two parameters: the fit is exact and untested. It does say c_3 = 451
is a (7e-8)/(1.5e-10) artifact and not a quadratic constant.

1. Call 4: |F| 7e-25 (range 1e-25 to 1e-23), cut 1.4e7. A value near 5e-32 would mean the steps are quadratic and the linear part is not there.
2. Call 5: |F| 5e-32 (range 1e-33 to 1e-30), cut about 1.4e7, unless it is at the arithmetic's floor.
3. The run ends by the floor rule at call 5 or 6 (a cut under 10x), not at call 4. Total calls 5 or 6, probably 6.
4. Delta after call 4 changes by about 3e-19 (the call-3 step 4.0e-12 scaled by 7e-8): Delta 2.131686463519164 to 15 digits.
5. Call times 19.3 to 19.6 min (calls 1-3: 18.8, 19.6, 19.3). Call 4 ends near 15:58 UTC, call 5 near 16:17, call 6 near 16:37, then the replan.

## Call 4, measured (15:57 UTC)

State 4: |F| 7.96e-28 (call 3 -> 4 cut 1.34e10), Delta 2.1316864635191638169623951109866753245773890379644 (first 17 digits 2.1316864635191638),
4 calls, 1160 s for the last. The pilot ended at 15:56:45 with converged True (|F| below 1e-20: no further call). The converged state's own plan
is 1595 tilted steps vs 1684 used, so the last-D replan runs.

| call | cut | r = F_k / F_(k-1) | c = F_k / F_(k-1)^2 |
|---|---|---|---|
| 1 | 445 | 2.2e-3 | 0.545 |
| 2 | 6.0e4 | 1.7e-5 | 1.80 |
| 3 | 1.4e7 | 7.0e-8 | 451 |
| 4 | 1.34e10 | 7.4e-11 | 6.95e6 |

Neither reading held. Linear at 1.4e7 per call (t5, mine in the 15:37 prediction 1) would give 7e-25; quadratic at c 451 would give 5e-32. The
measurement, 7.96e-28, is 880x below the first and 1.5e4 above the second. Prediction 1 missed (7e-25, range 1e-25 to 1e-23); predictions 3
(ends by the floor at call 5 or 6) and 5 (call 4 ends near 15:58) are scored as: the run ended at call 4 by |F| < 1e-20 with no floor call needed
(3 missed), call 4 ended 15:56:38 (5 hit). The ratio r falls with |F| as about |F|^0.4 to 0.5 over calls 2 to 4: between linear and quadratic, so the
steps are quadratic with a growing error constant (c rises 0.545, 1.8, 451, 6.95e6), not a fixed linear step. The fit "a + b|F|" had no basis.

## Replan, measured (16:16 UTC)

`nh3145hr` (`--replan`, 1595 tilted steps, the converged state's own plan): 1 call, |F| 7.96e-28 -> 2.36e-29 (cut 34), dz 3.43e-25, Delta
2.1316864635191638169623951109858125079623035563022 (dDelta -8.63e-31 from the state on 1684 steps), margin 5.876e-4, plan 1595 used = 1595 own,
rc 0 at 16:15:52, 1147 s. The solve's Delta on its own plan differs from the 1684-step one at the 31st digit; the 17 quoted digits are the same.
Final state of D 3.0145: `nh3145hr_D3.0145_M320.npz`.
