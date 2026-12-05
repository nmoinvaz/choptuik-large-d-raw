# I1185c-dh370: lam_fold_planted split from lam_fold, ring stage audited with its stored work removed

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1185
(order from t5, 2026-12-05). Branch `wip/i1181-split` on main e6b36bbc.

Commits: `d5a51068` the split (check_numbers.py, inventory, builder with `--mutate=pool`, check_la_sites.py text), `7a21305b` the tables
rebuilt for the split from the existing runs, `b98d37fc` the tables rebuilt with the four ring runs.

| folder | what |
|---|---|
| `predictions/` | the predictions of the split's rows, written 2026-12-05 11:17 UTC before any rebuild (predict.py, predictions.md, predictions_raw.txt) |
| `ring/` | the four ring stage runs of planted_k19..k22 with the stage's stored work removed (chainK.sh's output: kK/ring.{json,log,out}, chain_kK.log) |
| `runs/` | the final audit run dir: I1185b-dh370 `runs/` with the four `planted_kK_ring` runs replaced by ring/ (scripts/mkruns4.py); specs.txt unchanged |
| `pilot/` | check_numbers.py under the audit (pilot1 at the working tree, stale csv, exit 1; pilot2 at 7a21305b; pilot3 at b98d37fc; the three json are byte-equal) |
| `rebuild/` | rbA (split only, runs of I1185b-dh370), rbA_pool (`--mutate=pool`: the 5 BAD rows return), rbB (split + ring runs, pilot1), rbB3 (final, pilot3: byte-equal to the committed files), items.json, diffs |
| `checks/` | check_numbers (2507 of 2507, lam_fold 32 of 32, lam_fold_planted 2 of 2) and its selftest, the builder and anchors selftests, check_la_sites, `builder_selftests/` (every `--mutate=` fails) |
| `scripts/` | chainK.sh, mkruns4.py, run_pilot.sh, rebuild2.sh, diffcsv.py |

The ring runs: `bash scripts/chainK.sh TREE LABEL K ring` for K = 19..22, four at a time (TREE = main e6b36bbc, a detached worktree). Each copies the
stage's data to a scratch directory, drops the `C18-`/`C19-`/`C20-`/`C21-` records (14, 14, 15, 15) and the stage's key of planted_checks_kK.json, and
runs the stage under float64_audit.py. K = 19 takes `--nodes scan41J1250`, as its stored files do. Seconds 342, 431, 543, 627 (the registry has 298, 321,
420, 478 for one run alone; these ran four at once and beside a pilot). The calls (154, 168, 195, 210) equal the registry's.
The `.plain.{out,err}` files of `runs/planted_kK_ring.*` are the old unaudited run's.
