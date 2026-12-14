# I1274-dh370/D3.03_M320_f/rii: growth rate gamma at D 3.03, M 320, on the fresh-plan state after pilot call 2

Machine: dh370. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b, order of t5 2026-12-13 19:25 UTC).
Code: worktree `~/Source/choptuik-1274m` at origin/main 5936ee3b, python `~/Source/venv-1274m`.
Input: `../p5yf_D3.0300_M320_ckpt.npz` (pilot p5yf's checkpoint after call 2: state 2, |F| 7.74e-13 on the pilot's plan, 4922 tilted steps, 6344 in all; sha256 820b90057e8e7b4bd162865080f8e039e2bc295826affc5f7227d3adf7d1f051; copied to the work dir as p5yf_call2.npz). The pilot (D3.03_M320_f/pilot.log) was stopped by order at 19:25:56 UTC, in call 3.
Stored 3.03 row: lam 7.01982603124736 (sigma here).
Command (rii.sh): rii.py OUT STATE --sigma 7.01982603124736 --tilt --storage block --plan stored --tol 1e-15 --max_it 16 --newton 1 --compare --save p5yf_call2_newton.npz --threads 6, under nice 10, timeout 48h;
first the chart check (--check_only) and its --mutate=chart control. Stop rule: chart |F| not within 10x of 7.7e-13, or a control not above 1e-10.
Files: forecast.md (before the check), rii.sh, check.log, check_control.log, run.jsonl, run.log, p5yf_call2_newton.npz, stamps.log.

## Result (2026-12-13 19:28 UTC): stopped at the gate, no main run

| check | max abs F | control (--mutate=chart) |
|---|---|---|
| valley layout (--match valley, match node 6), the layout rii factors | 8.566e-10 | 2.369e-06 (fires) |
| pilot's own layout (--match out; diagnostic, not the order's) | 7.739e-13 | 3.585e-08 (fires) |

The state reads 7.739e-13 on its stored plan on the layout it was solved on (the pilot's, all segments outward). On the valley-matched layout, with the segments from node 6 on
run inward, it reads 8.566e-10, 1.1e3 above 7.74e-13, outside the order's 10x bar. Nothing was factored. The gate is in rii.sh; check*.log and check_out*.log are the four readings.

## Result of the one-Newton-step run (ended 2026-12-14 12:08 UTC)

Order of t5 19:30 UTC: one Newton step. Files: run.log (with /usr/bin/time -v), run.jsonl, p5yf_call2_newton.npz, forecast.md (scored), main.sh, gate.sh, gate.out, stamps.log.

| quantity | value |
|---|---|
| Newton step (valley layout) | max abs F 8.566e-10 -> 4.313e-13, dDelta -2.075e-14, 8567 s |
| factor | pivots 5.79e-18 .. 1.73e+08 (39065 s) |
| lam (after the step, 16 steps) | 7.0198260315385690592, NOT converged |
| gamma = 1/lam | 0.14245367271314346045 |
| residual max abs M(lam)x / max abs x | 8.000e-15 (bar 1e-15: fails) |
| last abs dlam | 1.19e-13 (1.7e-14 relative; bar 1e-15: fails) |
| --compare, lam at the pre-Newton state, same factors | 7.0198263281441803584 (converged to 6.8e-15 in 16 steps) |
| lam(after) - lam(before) | -2.966e-07 (relative 4.225e-8); gamma +6.019e-09 |
| gamma minus the stored row's (1/7.01982603124736 = 0.14245367271905298) | -5.910e-12 (relative -4.148e-11); lam +2.912e-10 |

The iteration after the step does not converge: from step 2 on, dlam is -1.18e-13 per step, growing slowly to -1.19e-13, and the correction stays 2.3e-4; steps 2-16 move lam by -1.9e-12 (2.7e-13 relative) in all.
Digits of lam past about 1e-12 are not determined. The comparison run's corrections are 1.05 at every step while its dlam shrinks to 6.8e-15.
