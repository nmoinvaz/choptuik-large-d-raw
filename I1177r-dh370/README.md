# I1177r-dh370: float64 audit tables rebuilt on win2's wip/i1177-series (19 commits) rebased onto main 0ba3e99b

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issues:
https://github.com/nmoinvaz/choptuik-large-d/issues/1177 and https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1177-series-r` on main 0ba3e99b: win2's 19 commits of `wip/i1177-series` (`ed0d8e8d`)
and `60e801cb` (the rebuilt tables).

| folder | what |
|---|---|
| `runs/` | the audit runs behind the tables: the runs of I1185f-dh370 with the six below rerun at the branch head (`ladder_predict` in 7 parts); `specs.txt` has every spec line, `runs.txt` the reruns of this order, `rerun_log.txt` is the `rerun.txt` of the earlier orders (renamed: `RERUN.txt` is win2's, and the raw repository takes no two names that differ only by case) |
| `replaced/` | the old files of the six runs that were replaced (`raw_ladder_predict`, `raw_ladder_band`, `raw_export_delta_all`, `track_c_real`, `track_c_fold_run`, `chain_front_fits`) |
| `pilot/first` | check_numbers.py under the audit at `60e801cb` (the rebuild `rb1` reads it) |
| `pilot/second` | the same again, a fresh pilot at the head (`rb2` reads it and reproduces both committed CSVs byte for byte) |
| `rebuild/` | `rb1` (items, tables as committed), `rb2` (fresh pilot, byte-equal to the committed files), the `.log` of each |
| `checks/` | the gates at `60e801cb`: check_numbers.py (`--selftest`, `--full`), the table builder's selftest and each of its 9 `--mutate` modes (each exits 1), the anchors selftest, check_la_sites.py, err_classes.py (check, selftest, controls), export_delta_all.py `--verify` |
| `scripts/` | run_all.sh (the reruns), run_prod2.sh (a spec line under float64_audit.py), run_checks.sh (the gates), run_pilot.sh, rebuild2.sh (items, build, byte comparison) |
| `readme_phrases.txt` | the 8 README phrases check_numbers.py looks for and the branch does not have; `check_numbers_scratch_readme.log` is check_numbers.py (exit 0, 2590 of 2590) on a scratch worktree at `60e801cb` with them appended |

The pinned raw tree is built with `bash hp/pinned_raw.sh <raw clone> <dest>` from raw origin/main `c0996a055` (it holds the
newer `I1177-win2` folders, 2.0 GB). Run 5 of `ladder_fit_band` (D 1414, `raw_ladder_predict5`) exits 1 by design: its coverage
check fails and the planted controls fire. The builder counts it as a completed run (exit 1, no Traceback), and `float64_audit_runs.csv`
records exit 1, valid True.
