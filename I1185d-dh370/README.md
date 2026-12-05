# I1185d-dh370: audit runs of the 11 stage entries that saw no calls, the ladder band's producers, rebuilt tables

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1185-stages` at aba8acbc on main 0f24c713.

Commits: `dc6cd559` the 11 stage entries audited and the tables rebuilt, `aba8acbc` `ladder_fit_band` moved from `--full` into CHECKS with its
inventory entry, its two audited producer runs and the rebuilt tables.

| folder | what |
|---|---|
| `predictions.md` | the predictions for the 11 stage entries, written before they ran |
| `stages/run/` | the 11 stage runs with their stored work removed (`k19` recomplete; `k20`-`k22` plants, real, recomplete; `pfull_k19` plants with all 51 plant records dropped): NAME.{json,log,out} and the scratch data copies; `stages/chain_*.log` are the chain logs |
| `runs/` | the final run dir (specs.txt, NAME.{json,log,out,err,exit,time}): the I1185c-dh370 runs with the 11 stage runs replaced (runs5) and `raw_ladder_predict`, `raw_ladder_band` added (runs6) |
| `ladder/` | the producers of `hp/data/ladder_fit_band.csv`: `pt/` audited runs of `hp/i1087/predict.py` and `ladder_band.py`, `plain.{csv,json,log}` and `band_plain.csv` unaudited (205 s), `run_prod.sh`, `plain.sh`, `targets.txt` (143 targets) |
| `base/` | the tables rebuilt at main 0f24c713 before any change (`rb/`), the coverage simulation (`rb/sim.csv`, `stages_sim.json`), items and pilot |
| `rebuild/` | `rb1/` tables of commit dc6cd559 (runs5), `rb6/` tables of aba8acbc (runs6, items.json), `rb6b/` second rebuild and `rb6b.log` (byte-equal to the committed files) |
| `pilot/` | check_numbers.py under the audit at the branch tree (item 2) |
| `checks/` | check_numbers (2536 of 2536), `--selftest` (2536 of 2536 shifts, 18 of 18 input mutations), the table selftest and its nine mutations (each fails as it must), anchors selftest, check_la_sites |
| `scripts/` | mkruns5.py, stagesK.sh, pfull.sh, summ.py (what moved between two tables), run_checks.sh, rebuild2.sh, run_pilot.sh |

A stage run is `stagesK.sh` / `pfull.sh` (the registry's recipe: the stage's scratch copy with its stored work removed, under `float64_audit.py`).
The tables are rebuilt with `rebuild2.sh TREE RUNDIR PILOT OUT` (the `--items` pass, the 7-argument build, a byte comparison with the tree's `data/` CSVs).
