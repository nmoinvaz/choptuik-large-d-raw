# I1185a-dh370: the float64 audit tables cited by function (anchors), their staleness check, and the rebuild on main 43e6751f

Machine: dh370-fedora (Fedora 45, i7-8700, 6 cores / 12 threads), `~/Source/venv-1169`: Python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0. Every run at `nice -n 10`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185

Branch `wip/i1185-anchors` on main `43e6751f`, head `8e5dec22`: `21951b63` float64_audit.py records each site's function, `cc688964` the builder cites path:function and reads the registry, `eea33473` both tables rebuilt, `8e5dec22` the group `float64_audit_fresh` in check_numbers.py and the CI selftests.

| Path | What it holds |
|---|---|
| `pilot/` | `float64_audit.py --json=pilotN.json check_numbers.py` from the repository root: `pilot1` (rebuilt tree before the wiring commit), `pilot2` (after the commits of the builder), `pilot3` (at head `8e5dec22`); the three JSON files are byte for byte equal; `.log` has check_numbers' own output under the audit (pilot1 and 2 against the old tables: 2504 of 2507, the control) |
| `rebuild/rb1..rb4/` | `items.json` and the two tables of `rebuild2.sh TREE audit/runs3 PILOT OUT` (runs of `I1191-dh370/audit/runs3`): rb1 pilot1, rb2 pilot1 again, rb3 pilot2, rb4 pilot3 at head; all four equal byte for byte, and rb4 equals the committed `data/float64_audit.csv` and `float64_audit_runs.csv` |
| `diff/` | the tables of main `43e6751f` and `diff_audit_old_vs_new.txt` (`scripts/diffcsv.py`): which rows moved |
| `logs/` | `cn_oldcsv.log` check_numbers with the old tables (the control: 3 of 4 items of the new group fail), `cn_new.log` with the rebuilt (2507 of 2507), `cn_selftest.log` (2507 of 2507 reject a shift, 17 of 17 mutations), `selftests2.log` and `fa_*`, `fat_*`, `faa_*` (the audit, table and anchors selftests and each mutation's output), `la_sites*.log`, `final.log` |
| `scripts/` | `selftests.sh`, `final.sh`, `diffcsv.py` |

The registry `data/float64_audit_anchors.json` (161 anchors) is in the code repository: `float64_audit_anchors.py --resolve` with `--tree=RERUN1_names.txt:85eff963 --tree=RERUN2_names.txt:5f6039a5 --default=906de79c` over `I1191-dh370/audit/runs3`.
