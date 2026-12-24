# I364-surface-link3: second-program check of the center-series link at three harmonics (#364, #361)

Machine: surface-laptop-4
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Raw output of `solver/inner_conv/stokes_link_check3.py`, run on 2026-12-24. The verdict, the commands and their exit codes
are in `REPORT_364m3.md`; the forecasts written before the runs, with their scores, are in `forecast.md`.

| file | what |
|---|---|
| `sol1.log`, `sol2.log` | the two solutions (`sol2` exits 1 on K3) |
| `compare.log` | `--mode=compare`, the 20 stored points of `stokes_link.py` |
| `mut_*.log` | the 11 mutations, each ending in exit 1 |
| `compare_first.log` | the first comparison, exit 1: the series was summed past the depth the zero is closed at |
| `k8c_cut.log` | that sum at several depths |

The commit hashes in the report are those of the task's branch, `wip/i364-link-m3`.
