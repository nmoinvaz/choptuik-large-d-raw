# I361-361s4modes: mode counts of the fourth and fifth echoing solutions at D = infinity

Machine: surface-laptop-4 (Windows, one BLAS thread a process, at most 4 processes, below-normal priority). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch `wip/i361-modes-s4s5` of choptuik-large-d (`mode_second.py --prec=dd --lu=block`, `mode_hlu.py`,
`mode_hlu_dd.cpp`, `mode_walk_dd.py`, `center_ladder.py`). The ladder states come from `solver/inner_conv/ladder_newton.cpp` of branch `wip/i1326-rule`.

| path | what it holds |
|---|---|
| `states/` | the states of solutions 3, 4 and 5 (series in v = u/(u + a)) and their notes |
| `center/` | the centers: s3, s4 (stored earlier), l4 and l5 (from the states) |
| `res/sN_Jj_Mm/` | the mode runs of solution N on the block (j, m) |
| `starts/` | the earlier block's values that started a run |
| `logs/`, `runs.tsv` | every run's log; name, start, wall time, peak memory, exit and command |
| `runs_stopped.tsv` | the runs stopped by hand, with the reason |
| `forecast.md` | the forecasts, written before the runs, and their scores |
| `scripts/` | `runner.py`, `cmp.py` (two runs' eigenvalues) and the first versions of the measuring scripts |

## What to read

| run | what it gives |
|---|---|
| `res/s4_J96_M31/walk_J96_M31_re-0.1tonorm*` | the fourth's count, 9, from 48 and from 96 pieces a side (double-double) |
| `res/s4_J96_M31/walk_J96_M31_re-0.1to1.2*` | 2 between -0.1 and 1.2: the modes 0 and 1 |
| `res/s5_J116_M31/walk_J116_M31_re-0.1tonorm*` | the fifth's count, 11, from 48 and from 96 pieces a side |
| `res/s5_J116_M31/`, `res/s5_J124_M31/`, `res/s5_J120_M35/`, `res/s5_J116_M39/` | the fifth's eleven, refined with the double-double factorization |
| `res/s4_J96_M31/spectrum_J96_M31_dd.json`, `res/s4_J100_M35/` | the fourth's list on two blocks |
| `res/ctl_s3_walk_dd/`, `res/ctl_s3_refine_dd/` | the new factorization on the third solution: 2 between -0.1 and 1.2, and the dense run's 7 values |
| `res/ctl_walk_J30/`, `logs/ctl_walk_J30*.log` | the walk's mutations; from 4 pieces a side it takes every step and gives -2 for 2 |
| `res/s4_J96_M31/walk_J96_M31_line1.2.json`, the same in `res/s4_J100_M35/` | the earlier float64 counts right of Re 1.2 |
| `res/s5_J108_M35/`, `*_f64inv.json`, `logs/s5_walk_J116_M31.log` | the earlier runs with a float64 inverse, which do not hold 0, 1, 2 |
| `logs/det_noise_*.log`, `logs/noise_*.log` | the rounding of the float64 determinant by block and scaling |
| `logs/controls.log`, `logs/center_*mut*.log`, `logs/center_off*.log` | the mutation controls and their exit codes |
| `res/s3_J60_M31/`, `res/s3_block/`, `res/s1_dense*/`, `res/ctl_*/` | the controls on solutions 3 and 1 |
| `res/cut_J*/`, `center/l4_J*.json` | the fourth with its center cut at power 115 and 100 |
| `REPORT.md` | the run's report |

The other folders of `res/` and the logs of stopped runs are steps that did not count; `runs_stopped.tsv` says why.
`center/l4.json` came from a chain of `center_ladder.py` runs (`center_l4b`, then `center_l4c`).
