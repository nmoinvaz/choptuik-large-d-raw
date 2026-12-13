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
