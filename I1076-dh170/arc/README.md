# I1076-dh170/arc: arclength continuation of S_3's roots through the folds, and the signed count over the SW and SE quarters (#1076)

Machine dh170-fedora (session choptuik-dh170-i1076-me2). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1076.
Code: `solver/inner_stokes/sheetarc.py` on branch wip/i1076-arc. Report: `REPORT.md`. Forecasts and their scores: `forecast.md`.

| file or folder | what |
|---|---|
| `check/`, `check.log`, `check_shift/`, `check_shift.log` | the control on the row wf 0.24404321 (PASS, 1.62e-12) and its shift mutation (FAIL, 1.00e-08, exit 1) |
| `pilot/`, `pilot_hiA.log`, `pilot_loA.log` | the pilot from both ends of the gap on the row wf 0.20654321; one record per point (x, F_3, R, det J_3, tangent, fold flag) |
| `loops/` | `pieces.jsonl` (110 pieces), `roots.json`, `loops.json`: the discovery of SW and SE, stopped at 10:34 UTC before its end |
| `loops.log`, `assemble.log` | the discovery log and the partial assembly of the curves that close |
| `interior/`, `interior.log`, `interior.json` | 3 interior points of SW, 33 roots, 6 not on a listed piece |
| `interior_ctl/`, `interior_ctl.log` | the `--mutate=droppieces` control (10 of 12 roots on no piece, exit 1); `interior_ctl/` holds a copy of the pieces it read |
