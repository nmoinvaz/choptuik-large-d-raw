# I1205-dh370: where Delta's cut ends, read from the large-D 1/n coefficients (criteria, plants, real fits)

Machine: dh370 (dh370-fedora, i7-8700, 6 cores / 12 threads, Fedora 45). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1205 (order from t5, 2026-12-05). Code: `hp/delta_end.py` on branch
`wip/i1205-delta-end` (from main 0ba3e99b; plants and real run at e3283d6e, `sens` at fd9d2c5c). Data pinned at main
0ba3e99b, `hp/data/delta_all.csv` blob `90aeee3b71a52b64724783c2dee923ff2906d3ea`. Interpreter: python-flint 0.9.0,
numpy, scipy 1.18.1 (`~/Source/venv-1169`). Every command is run from `hp/` of the checkout under `nice -n 10`.

| file | what | command |
|---|---|---|
| `criteria.md` | planted truths, estimators, pass rules, amendments A1 and A2 (both before the real rows) | written by hand |
| `plants_{A,B}_1-10.jsonl` | calibration seeds, K <= 30 | `delta_end.py plants --set A --seeds 1-10 --out <folder> --procs 5` |
| `plants_{A,B}_41-60.jsonl` | rate seeds | `delta_end.py plants --set B --seeds 41-60 --out <folder> --procs 5` |
| `summary_{A,B}.txt/.json` | rates, D_s bands, resolution | `delta_end.py summary --set A plants_A_1-10.jsonl plants_A_41-60.jsonl --json summary_A.json` |
| `controls_{A,B}/` | the four mutation controls, all fire | `delta_end.py controls --set A --out controls_A --plants_files plants_A_41-60.jsonl` |
| `real.json`, `real.log` | the real rows, registered levels, plants matched | `delta_end.py real --out <folder> --plants_files plants_A_41-60.jsonl plants_B_41-60.jsonl` |
| `real_sens_{A,B}_drop{0,7}.*` | post hoc: D_min scan, with and without the seven lowest direct rows | `delta_end.py sens --set A --drop 7 --out <folder>` |
| `diag/chi2_per_K.*`, `diag/worst_rows.*`, `diag/prec_vs_1024.*` | chi2/dof per K and level, rows with the largest residuals, precision against a 1024-bit fit | `python3 diag/<name>.py` (paths in the scripts are those of the checkout `~/Source/choptuik-1205`) |
| `kmax36/` | the first runs with K <= 36 (seeds 1-10, 21-40), superseded by A2 | as above, `KMAX` 36 |

Times: set A plants 6 s (seeds 1-10) and 9 s (41-60), set B 28 s and 51 s at 5 processes; controls 2 s and 6 s; real
rows 4 s. Left out of both sets as in criteria.md section 2.
