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

## Amendment 8 (2026-12-05): the full solves of D 100 to 206 in the fit

| file | what |
|---|---|
| `a8/final_K48.out`, `a8/final_K56.out`, `a8/formula_cut_refit_ns-18.2_K{48,56}_a8.json` | the final fits on the tables at main 36a689988 (1292 rows: A7's 1285 and the full solves of D 100, 150, 179.5, 180, 187.5, 196 and 206), by `scripts/final_a7.py` unchanged |
| `scripts/loo_a8.py`, `a8/loo_a8.out` | each of those seven left out in turn and predicted from the other 1291 rows, K 48 and K 56 |
| `predict_a8.py`, `a8/predict_a8.out` | A8's K 48 and K 56 at D 125 and 80 (win2's next full solves) and at D 3.030, 3.026 and 3.024, beside A7's K 48, written before those solves end |
| `a8/predict_a8_design.out` | the same at D 74, 78, 92 and 120 (#1228's recommended solves), `predict_a8.py <main> a8 74.0 78.0 92.0 120.0`, written before any of them is solved |

Run: `cd scripts && HP_ROOT=<main> HP_DIR=<main>/hp python3 loo_a8.py --tilted ../step1/tilted_points_a7.csv --commit 36a689988`, and
`python3 predict_a8.py <main> a8`.
