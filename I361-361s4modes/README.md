# I361-361s4modes: mode counts of the fourth and fifth echoing solutions at D = infinity

Machine: surface-laptop-4 (Windows, one BLAS thread, below-normal priority). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch `wip/i361-modes-s4s5` of choptuik-large-d (`mode_second.py --prec=dd --lu=block`, `mode_hlu.py`,
`center_ladder.py`). The ladder states come from `solver/inner_conv/ladder_newton.cpp` of branch `wip/i1326-rule`.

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
| `res/s4_J96_M31/spectrum_J96_M31_dd.json`, `res/s4_J100_M35/` | the fourth's list on two blocks: 0, 1, 2 and three pairs right of -0.1 |
| `res/s4_J96_M31/walk_J96_M31_line1.2.json`, the same in `res/s4_J100_M35/` | the count right of Re 1.2 |
| `res/s5_J108_M35/`, `res/s5_J116_M31/` | three pairs of the fifth; 0, 1, 2 do not converge |
| `logs/s5_walk_J116_M31.log` | the fifth's walk along Re 1.5, which does not settle |
| `logs/det_noise_*.log`, `logs/noise_*.log` | the rounding of the float64 determinant by block and scaling |
| `logs/controls.log`, `logs/center_*mut*.log`, `logs/center_off*.log` | the mutation controls and their exit codes |
| `res/s3_J60_M31/`, `res/s3_block/`, `res/s1_dense*/`, `res/ctl_*/` | the controls on solutions 3 and 1 |
| `res/cut_J*/`, `center/l4_J*.json` | the fourth with its center cut at power 115 and 100 |
| `REPORT.md` | the run's report |

The other folders of `res/` and the logs of stopped runs are steps that did not count; `runs_stopped.tsv` says why.
`center/l4.json` came from a chain of `center_ladder.py` runs (`center_l4b`, then `center_l4c`).
