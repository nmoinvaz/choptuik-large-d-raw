# I361-modes3-surface: growing modes of the second echoing solution at D = infinity, every harmonic

Machine: surface-laptop-4 (Windows 11, 8 cores, 32 GB), 2026-12-24, at most 2 processes of one thread, below normal
priority. https://github.com/nmoinvaz/choptuik-large-d/issues/361 (also #1326).

Program: `solver/inner_conv/mode_second.py` of branch `wip/i361-modes-s2` (395932622 for `--cond` and `--tj`, d087453d4
for `--ulp`), Python 3.14.10, numpy 2.5.4, scipy 1.18.1. Table: `solver/inner_conv/second_modes_csv.py`. Note:
`proof/A_all_modes_second.md`, "The second solution".

Centres, not copied here (read from this repository with `git show origin/main:PATH`):

| name in the runs | path | sha256 |
|---|---|---|
| `centre_36_big.json` | `I361-second-dh370/s2/centre_36_big.json` | 2ca8109cb8fe0b59da2e63b7ebf6954edbed2abba58bc4799b661f3795928a7d |
| `centre_36.json` | `I361-second-dh370/s2/centre_36.json` | fc930f42c8562bbfaac66ecc90ccaa50593577f9c72f16aca28f2ed8da16491b |
| `inf130.json` | `I361-modes/center/inf130.json` | b8c874d4107d8b16498572377d7937be303d8d53cc7095019ad769ebd2dceac6 |

- `runs.tsv`: one line a run: name, start UTC, wall seconds, a memory column that is wrong (0.00: it read the venv's
  launcher), exit code, command. `peaks.tsv` has the peak working set in GB of the runs of `laneA.txt` and `laneB.txt`.
- `REPORT.md`: the verdict, commands and exit codes. `SECOND_SOLUTION.proposed.diff`: the change proposed for
  `notes/SECOND_SOLUTION.md` section 5.
- `logs/NAME.log`, `res/NAME/*.json`: each run's output. `second_J_M_t` has `--tj=0.7`, `_u` has none; `first_*` is the
  control; `mut_*` are the mutations (each exit 1); `round_*` are the other `t` and the 1-ulp variants; `floquet_*` end
  in a traceback from the certificate part, after the multipliers.
- `runner.py`, `lane*.txt`, `start.ps1`, `peaks.ps1`, `startpeaks.ps1`: how the runs were started.
- `pilot/`: the first four runs, before `--tj` existed (program of 2f93a182b with `--cond` not yet committed).
- `forecast.md`: the three forecasts and their scores. `decay.py`, `decay.log`: how the centres fall in j and mu.
- `diag/`: the scripts behind forecast F2's cause (condition numbers against the scaling); their console output was not
  kept. `rounding.py`, `rounding.log`, `rounding_mut.log`: a first pass of the `round_*` runs, same numbers.
- `second_modes_limit.log`: `hp/second_modes_limit.py` rerun. `check_numbers.log`: `check_numbers.py --selftest` on the
  branch (one failure, in `solver/quadform/data/cut_compare.json`, which the branch does not touch).
