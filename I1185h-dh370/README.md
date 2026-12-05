# I1185h-dh370: float64 audit tables rebuilt with export_delta_all.py as a producer of ten checks

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1185-inventory` on main 652d97d4: `b5a619c5` (inventory), `4b273ad4` (tables).

| folder | what |
|---|---|
| `pilot/first` | check_numbers.py under the audit at `b5a619c5` (before the tables changed); `rebuild/rb1` reads it |
| `pilot/second` | the same at the head `4b273ad4`; `rebuild/rb2` reads it and reproduces both committed CSVs byte for byte |
| `rebuild/` | `rb1` (items, tables), `rb2` (fresh pilot at the head, byte-equal to the committed files), `rbA_trial` (trial before the notes were added, same tables), the `.log` of each |
| `checks/first`, `checks/second` | check_numbers.py, its selftest, the table builder's selftest and each of its 9 `--mutate` modes (each exits 1), the anchors selftest and check_la_sites.py, at `b5a619c5` and at `4b273ad4` |
| `scripts/` | rebuild2.sh (items, build, byte comparison), run.sh (pilot, then checks), run_checks.sh |

The audit runs the rebuild reads are those of `I1185f-dh370/runs` (the same files; its `rerun.txt` is `rerun_log.txt` there).
