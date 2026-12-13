# D 3.010875 at M 320 from three fully replanned seeds: forecasts, written 2026-12-13 07:29 UTC before the build

Order (t5, hc 07:28 UTC): start the build and the pilot now on venv-1153 (the seeds' kernel) at 16 threads, beside the nice-10 main build (ends about 07:30; its 4-thread plan-only acceptance follows). The main kernel goes in from the next point, after its acceptance passes and t5 gives the word. One heavy job at a time on dh610.
Seeds: Z1 = my nh3110f (D 3.0110, sha 6c773147...), Z2 = mm5's nh31125f (D 3.01125, sha 9bc2cb0d...), Z3 = mm5's nh3115f (D 3.0115, sha fac27e73...). Start by `march_rn.py --build ... --delta0 quad --hold_k 60` (the parabola's Delta0 in quad, harmonics at or above 60 held at Z1's). Scripts `nh/frontier/build_point.sh` and `pilot_point.sh` (rev 82a1c9cf).

## Build (controls sign and zero, the plain parabola, then the build; the earlier D3.010875 build took 100 s in all at 10 threads)
1. Controls `sign` and `zero` exit 1: P 0.97. The plain parabola prints a start (`kernel on the new chart`): P 0.95.
2. Build exit 0, HOLD passes (Delta0 bit for bit the plain parabola's), B1 and B2 pass (margin at least 0.8 eps0 = 4e-4): P 0.9. The earlier build's margin was 5.9e-4.
3. Start |F| 4e-3 (1e-3 to 1e-2) and below the gate 1.5e-2: P 0.9. The earlier build read 4.14e-3 from the old seeds. The three seeds have the full replan's plans (4584, 4619 and 4158 steps), so the start is built on the newest seed's plan.
4. Whole build 3 min (1.5 to 8).
5. The parabola's Delta0 near 2.0784 (the earlier 2.07836522; the new seeds' Deltas are 2.08030059, 2.08414967, 2.08796986).

## Pilot (`--it_max 8 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 --start_max 0.4`, 16 threads, 6 h cap), then the full replan
6. Time per call at 16 threads: 1900 s (1300 to 2600). Basis: 1969 s at 10 threads for seed 1's call 3 (nice-10 build beside it), 1246 s at 10 threads for the earlier D3.010875's calls on the 1766-step plan. Whether 16 threads beat 10 is unmeasured: J and LU seconds per call are logged.
7. |F| after call 1: 1e-5 (1e-7 to 1e-3) with lam 1: P 0.6. The earlier attempt cut only 1.11 at call 1 (lam 0.125, max|dz| 1.16) on stale-plan seeds; mm5's seeds nh31125f and nh3115f converged in 3 and 2 calls.
8. Converged (|F| < 1e-20 or the floor rule) within 5 calls: P 0.6. A gate stop (call 3 cuts under 3x, then the step halves to 6.25e-5 from 3.0110): P 0.3. Other: 0.1.
9. After convergence the full replan re-converges in 2 calls: P 0.7 (it took 3 calls for seed 1, from 6.4e-7).

## Build scored (07:31 UTC; build 07:28:57 to 07:30:55, 118 s at 16 threads beside the main build)
1. Controls sign and zero exit 1: **hit** (07:29:09, 07:29:20). The plain parabola prints a start: **hit**, with |F| 1.095e+07 against the held start's 4.141e-03 (the control is far above, as it must be).
2. Build exit 0, HOLD pass (Delta0 bit for bit the plain parabola's), B1 and B2 pass, margin 5.9231e-04 (1.18 eps0): **hit**.
3. Start |F| 4.141e-03 (forecast 4e-3): **hit**, below the 1.5e-2 gate. It is the earlier build's 4.141e-03 to four digits, from different seeds (Delta0 differs in the 10th digit: 2.0783652205595286 against 2.0783652207817208).
4. Whole build 118 s (3 min, 1.5 to 8): **hit**. Delta0 2.07836522: **hit**.
5. The plan: 2013 steps in x on the true chart -> 1861 in xi. The seeds' plans are Z1's (the newest seed), as the build replaces a plan that is not within a factor of two.
The pilot (`pilot_point.sh`, unit i1153nhf2, 16 threads) started 07:31 UTC.

## Call 1 scored, call 2 forecast (read from the log at 08:16 UTC 13 Dec; call 1 07:31:28 to 08:15:04)
Call 1 (16 threads, venv-1153; the main build ran beside it until 08:00:44 and the 4-thread acceptance and control from 08:01 to 08:13, so not a clean timing): |F| 4.14e-03 -> **3.74e-03** (cut 1.11), lam **0.125**, max|dz| 1.179, dDelta -1.14e-07, Delta 2.0783651066605167. t_call 2572 s (J 2562 s, LU 1.2 s, residual 8 s).
Same as the earlier attempt on the old seeds (`D3.010875/`, 11 Dec, 10 threads, stale plan): |F| 3.7395e-03 in both to five digits, lam 0.125 in both, max|dz| 1.163, dDelta -1.126e-07. The fresh seeds' full replan did not change this call.
Forecast 6 (1900 s, 1300 to 2600): 2572 s, inside at the top but unclean. Forecast 7 (|F| 1e-5 (1e-7 to 1e-3), lam 1, P 0.6): **miss**. Start gate hit as scored above.
The earlier attempt's call 2 went 3.74e-03 -> 6.08e-03 (cut 0.615, lam 1.0, max|dz| 0.543, dDelta -3.39e-06); its call 1 took 1246 s at 10 threads. Call 3 was not run there.
Call 2 forecast (nothing beside it, 16 threads; the first clean timing): |F| 6e-03 (2e-03 to 1e-02), a cut below 1 P 0.6, lam 1 P 0.6. J + LU 1900 s (1200 to 2700), ends 08:48 (08:35 to 09:05). The gate stop at call 3 (cut under 3x halves the step) P 0.85.
