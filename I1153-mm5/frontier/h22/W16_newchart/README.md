# W16_newchart: W16 (D 3.01040625, M 320) solved from a freshly designed chart, the comparison to the kept-chart W16

Machine mm5, issue #1153 (the h22 walk). The start was built by `march_rn.py --build` at d069412f without `--keep_chart`, from points W14, W13, W12, W11
(the recipe of `../W13_newchart/` and `../W19_newchart/`): h designed afresh on the predicted state, the plan made again (2058 tilted steps, margin 5.924e-4,
state 0 max|F| 3.954e-4). `build/` holds the build and its sign and zero controls (both exit 1 with B1: FAIL). Pilot: main d069412f, `--chord_from 1e-5 --chord_max 30`,
10 threads, from `../chain8.sh`.

Converged 07:25:09 UTC 2026-12-15 (1 Newton call, 2046 s, and 8 chord steps, max|F| 2.91e-28, pilot wall 2328 s).
Delta 2.0710374667898630647398462395606019423905835604461.
`diff_to_W16.txt`: W16_newchart minus W16 = +4.579718e-9, Delta - Delta0 = +1.0602e-9. `check.txt` is the walk check's line; it reads no by construction (it compares to
the kept chart's W15) and measures the chart, not the walk.

The offsets (fresh chart minus kept chart) at n14, n17 and n20 are +4.375e-9, +4.580e-9 and +4.4725e-9: not monotone, so the offset does not grow steadily as D leaves 3.0109.
The forecast of +4.41e-9 (+4.38e-9 to +4.48e-9) and the four reading rules written beforehand are scored in `../forecast.md`; the value lies above all four.
The run log is `../run_W16_newchart.out`.
