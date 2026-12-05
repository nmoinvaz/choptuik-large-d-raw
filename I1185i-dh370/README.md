# I1185i-dh370: the solver_limits kind S and three extrapolate_fits exclusions of the float64 audit, each with its probe

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(proposals from t5, 2026-12-05). Branch `wip/i1185-proposals` on main 0bdd0044: `264af331` (probe), `d624e581` (solver_limits kind S),
`a74a2630` (EXCLUDE of extrapolate_fits for kf21_rows, lam_gauge_errs, table_errs_all), `9f6c67ed` (tables).

| folder | what |
|---|---|
| `probe/before_main_tables.log` | `extrap_reach.py` (the new probe) on main's tables: FAIL, the control moves an item of solver_limits, whose path lacks extrapolate_fits (exit 1) |
| `probe/after.log` | the same at the head `9f6c67ed` (scratch tree at `6f25d6a9`, the same tree before a message-only amend): PASS (exit 0) |
| `probe/control_chain_dM_table.log` | `--check=chain_dM_table` names a check that moves as an excluded one: FAIL (exit 1) |
| `selftest_pre_tables/` | the table builder's `--selftest` and each of its 9 `--mutate` modes at `a74a2630` (each mutation exits 1) |
| `pilot/first`, `pilot/second`, `pilot/merged` | check_numbers.py under the audit at `a74a2630` (old tables), at `9f6c67ed`, and at the merge of `9f6c67ed` with origin/main af804d39 |
| `rebuild/rb1`, `rb2`, `rb_mg` | tables built from `pilot/first` (the committed ones), from `pilot/second` (reproduces both CSVs byte for byte), from `pilot/merged` (reproduces both byte for byte on the merge) and the `.log` of each |
| `checks/` | check_numbers.py (2608 of 2608), its selftest, the anchors selftest, the table selftest and its 9 mutations, check_la_sites.py at `9f6c67ed` |
| `rowdiff.txt` | the rows of data/float64_audit.csv that differ from main's, by check |
| `scripts/` | run_pilot.sh, rebuild2.sh, run_checks.sh, merge_test.sh, rowdiff.py |

The audit runs the rebuild reads are those of `I1177-dh370-audit/runs` (`~/Source/i1177f-dh370-work/runs` on the machine). The probe's scratch
tree is a second worktree at the head, because it rewrites hp/data/delta_replaced.csv there. python-flint and FLINT versions are the
venv-1169 ones, as for the earlier audit runs.
