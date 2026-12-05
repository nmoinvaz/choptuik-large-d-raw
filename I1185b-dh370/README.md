# I1185b-dh370: lam_fold search scaled by powers of two, the audit runs, rebuilt tables and controls

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1181-scale` at 056a432b on main d3b90313.

Commits: `cbcd73e2` lin() scales its columns by powers of two, `170b9570` regenerated hp/data/lam_fold*.json,
`ae273d05` the lam_fold resolution text in float64_audit_table.py, `056a432b` the rebuilt tables and registry.

| folder | what |
|---|---|
| `runs/` | the final audit runs (specs.txt, NAME.{json,log,out,err,exit,time}): the 39 pre-routing stage runs and the two lam_fold runs rerun on the current code (rerun_log.txt), every other run unchanged from I1191-dh370/runs3 |
| `control/` | `lam_fold_fit.py real --mutate=noscale` under the audit (columns left unscaled): err 1.05 at cond 3.6e28 |
| `earlier/c3c90254/` | the real run and its control (`ctl/`) of the version that returned (y - A c) / sigma; its planted run was stopped after the unaudited run warned of an overflow in a wild beta's coefficient (the planted files there are v1's) |
| `earlier/v1/` | the first version (columns scaled only when their exponent is at most 500): planted cond 5.5e153 |
| `earlier/before_reruns/`, `earlier/before_lam_fold/` | the 39 stage runs and the two lam_fold runs as they were before |
| `pilot/` | check_numbers.py under the audit at 170b9570 (pilot1 equals pilot2 byte for byte) |
| `rebuild/` | rb2 (tables), rb3 (second rebuild, byte-equal to the committed files), rb_ctl (tables with the control run), rb1_diff.txt (rows that moved against main's tables) |
| `json/` | the regenerated lam_fold.json and lam_fold_planted.json, and the stored ones (`stored/`, made before the double-double fits) |
| `probes/` | the search's cond before and after scaling (cond_probe*.log) |
| `checks/` | check_numbers (2507 of 2507, lam_fold 34 of 34), cmp34 (the 34 items, stored against regenerated), check_la_sites, the selftests |
| `scripts/` | rerun.sh, cmpjson.py, cond_probe*.py, cmp34.py, diffcsv.py |

The lam_fold runs rerun with `bash scripts/rerun.sh RUNDIR TREE NAME`, which reads NAME's line of RUNDIR/specs.txt (the planted run's timeout is
5400 s: 1658 s now, was 586 s before the scaling; the real run takes 570 s, was 153 s).
