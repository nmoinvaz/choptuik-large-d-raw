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
