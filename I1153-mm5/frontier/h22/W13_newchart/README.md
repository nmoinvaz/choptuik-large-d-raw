# W13_newchart: the first W13 run of lane B (D 3.0105, M 320), from the redesigned-chart build

Machine mm5, issue #1153 (the h22 walk). The start was built by `march_rn.py --build` at 6e2e7554 from points W11, W10, W9, W8 (`--delta0 quad --hold_k 0 --z4`),
which designs h on its own march and plans the segment again (2081 tilted steps, margin 5.928e-4). Pilot: main 6e2e7554, `--chord_from 1e-5 --chord_max 30`, 10 threads.

Converged 02:07:43 UTC 2026-12-15 (1 Newton call and 7 chord steps, max|F| 2.42e-27, pilot wall 2339 s, with the build 2475 s), but the walk check failed:
Delta - Delta0 = +8.587e-10 against -3.520200e-9 at W11, diff 4.379e-9 (bar 5e-11). It measures the chart's effect on Delta at M 320 (t5, 02:12).
`check.txt` is the walk check's line. `build/` holds the build and its two controls. The run log is `../run_W13_newchart.out`; W13 itself was rerun from a
`--keep_chart` build into `../W13/`.
