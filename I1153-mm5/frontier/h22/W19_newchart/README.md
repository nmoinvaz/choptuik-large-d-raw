# W19_newchart: W19 (D 3.0103125, M 320) solved from a freshly designed chart, the comparison to the kept-chart W19

Machine mm5, issue #1153 (the h22 walk). The start was built by `march_rn.py --build` at d069412f without `--keep_chart`, from points W17, W16, W15, W14
(the recipe of `../W13_newchart/`): h designed afresh on the predicted state, the plan made again (2068 tilted steps, margin 5.940e-4, state 0 max|F| 5.183e-4).
`build/` holds the build and its sign and zero controls (both exit 1 with B1: FAIL). Pilot: main d069412f, `--chord_from 1e-5 --chord_max 30`, 10 threads, from `../chain7.sh`.

Converged 06:42:07 UTC 2026-12-15 (1 Newton call and 8 chord steps, max|F| 1.14e-27, pilot wall 2263 s). Delta 2.0695591713740210514011875230281032309104344640568.
`diff_to_W19.txt`: W19_newchart minus W19 = +4.472497e-9 (W13_newchart minus W13 was +4.375e-9), Delta - Delta0 = +9.310e-10. `check.txt` is the walk check's line; it reads no
by construction (it compares to W18's kept chart) and measures the chart, not the walk. The value lies outside t5's band 4.30e-9 to 4.45e-9, which released `../W16_newchart/`
(`../W19_newchart_outside_band.txt`). The run log is `../run_W19_newchart.out`; the forecast and its scoring are in `../forecast.md`.
