# I1206-mac: #1206 Amendment 7, the cut formula refitted on every row (K 48), and its predictions

Machine: the coordinator's Mac (t5). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1206 (Amendment 7,
issuecomment-7443856278, written before the runs). Code: main b540c8c9e (`hp/formula_cut_refit.py`) as `HP_DIR`, and the
scripts of `I1206-dh170/scripts`, copied to `scripts/` with these changes: `scan_lib.py` assigns H_d by the registered list
of nine D; `plants.py` and `scan_real.py` read `KS`, `DATA_COMMIT` and `TILTED` from the environment; `eval_check.py`
reads `HP_ROOT`; `final_a7.py` is new (the final fit with every row, through `formula_cut_refit.main`).

| file | what |
|---|---|
| `predict_new.py`, (output in the #1206 comment) | the stored exact-D K 40 and K 48 fits at four solves they never saw |
| `repro_primary.out` | the copied scripts at fae52d9b reproduce `I1206-dh170/exactD/real_primary.out` apart from the timing line |
| `step1/tilted_points_a7.csv` | `tilted_points.csv` plus D 3.032, M 384 (raw I1153-macm3), byte-equal elsewhere |
| `a7_scan.out`, `a7/scan_a7.json` | the registered scan at main b540c8c9e, every row in, K up to 56 |
| `a7_plants.out`, `a7_plants/` | the plants on the same rows |
| `final/` | the final fits K 48 and K 56 (1285 rows), and `eval_check.py`'s independent mpmath evaluation of each |
| `predict_a7.py`, `predict_a7.out` | the K 48 fit's predictions at D 187.5, 179.5, 150 and 100, written before those solves end |

Environment: `HP_DIR=<main>/hp D_READER=exact OPENBLAS_NUM_THREADS=1`, `~/venv-314` (python-flint 0.9.0, numpy 2.5.4).
