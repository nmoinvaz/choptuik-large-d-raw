# I430-dh170: fits of Delta(D) and gamma(D) with the turning-point powers n^-1/3 and n^-2/3 added (#430)

Machine: dh170-fedora (Linux x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/430

Code: `hp/fractional_powers.py` and `hp/gamma_compare.py` of branch `wip/i430` of choptuik-large-d (commit hashes are
in each step's log and in the issue comments).

| folder | step | what it holds |
|---|---|---|
| (this folder) | gamma refactor | `gamma_compare_before.txt`, `gamma_compare_after.txt`, `check_gamma_refactor.sh` and its log: the `fit_lam` extraction prints byte-identical output; two mutation controls fire |
| `s1/` | 1 | planted Delta, held-out test with the added column: per-seed rows (jsonl), summary (json), logs, the driver `run_s1.sh` and its controls |
| `s2/` | 2 | real Delta with the added column (`real_delta.{json,log}`), the planted calibration of its reading (`planted_verdict.{jsonl,json,log}`, 16 cells x 10 seeds), three regrade controls (`planted_verdict_mutate-*`), the driver `run_s2.sh` and its output |
