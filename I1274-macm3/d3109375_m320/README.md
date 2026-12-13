# d3109375_m320: gamma at D 3.0109375, M 320, by residual inverse iteration (rii.py) on mm5's fresh-plan state

Machine macm3 (M-series Mac, 24 GB, 8 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5, 18:18 UTC 2026-12-13 (hc), as job 2 of D 3.022 (`d3022_m320/`): the same `rii.py` path and Newton polish, the
chart control first.

Input: `I1153-mm5/frontier/D3.0109375c/nh3109375cf_D3.010937_M320.npz` of the raw-data repository (copied to
`scratch-1274/inputs/`, sha256 74e087caf9fb951b8c66b87b4820a80e8bfe8efb0767d5006b4d53a5a37c5f13). D 3.0109375, M 320, 21 nodes,
20 segments of 5239 steps in all, Delta 2.0793340200047195, designed chart (valley [0.005, 0.02]). mm5 reports |F| 1.27e-28 on
its own plan and on a 2013-step plan.

Tool: `hp/i1274/rii.py` at 8259d1c4 (worktree `choptuik-1274`, branch `feat/tilt-inward`), venv-1274, `--tilt --storage block`.
sigma 8.7694 (t5: the parabola of the table's lambda at D 3.011, 3.015 and 3.02, extrapolated).

Stop rule (t5): chart |F| above 1e-14 before the Newton steps, or a control that does not fire (|F| not above 1e-10): stop and
report.

Run plan: the chart checks (`checks.log`: plain, `--mutate=chart`, `--plan stored`, each `--check_only`), then the main run
`rii_m320_block` with `--tol 1e-15 --max_it 16 --newton 2 --compare --save nh3109375cf_D3.010937_M320_newton.npz`.

Files: `forecast.md` (written before the run, scored after), `checks.log`, the `rii_*` rows and logs, the saved Newton state.
