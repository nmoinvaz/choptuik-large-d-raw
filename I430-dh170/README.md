# I430-dh170: fits of Delta(D) and gamma(D) with the turning-point powers n^-1/3 and n^-2/3 added (#430)

Machine: dh170-fedora (Linux x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/430

Code: `hp/fractional_powers.py` and `hp/gamma_compare.py` of branch `wip/i430` of choptuik-large-d (commit hashes are
in each step's log and in the issue comments).

| folder | step | what it holds |
|---|---|---|
| (this folder) | gamma refactor | `gamma_compare_before.txt`, `gamma_compare_after.txt`, `check_gamma_refactor.sh` and its log: the `fit_lam` extraction prints byte-identical output; two mutation controls fire |
| `s1/` | 1 | planted Delta, held-out test with the added column: per-seed rows (jsonl), summary (json), logs, the driver `run_s1.sh` and its controls |
| `s2/` | 2 | real Delta with the added column (`real_delta.{json,log}`), the planted calibration of its reading (`planted_verdict.{jsonl,json,log}`, 16 cells x 10 seeds), three regrade controls (`planted_verdict_mutate-*`), the driver `run_s2.sh` and its output |
| `s3/` | 3, 3b | planted 48-fit grids with the column added: validation of the column-adding fitter against `dd_fits_mp.fit` and its exponent control (`grid_validate*`), 18 planted grids (`grid_planted.jsonl`, one row per grid with every fit's limit, residual, used flag and c; `grid_planted_summary.csv`), three regrade controls (`grid_planted_mutate-*`), driver `run_s3.sh` and `run_s3.out` (ran at code commit `51018d4e`); the diagnosis of criterion R: `run_r2.sh`, `run_r2.out`, `t1_*` (code commit `abef79ab`) |
| `s4/` | 4 | the 48-fit grid on the real points without and with n^-1/3 and n^-2/3 (`real_grid.jsonl`, one row per grid with every fit's limit, residual, used flag and c; `real_grid_fits.csv`), seven more with-term null seeds (`null_with.jsonl`, seeds 4 to 10), the graded reading (`grade_real.log`, `real_grid.json`, `real_grid_summary.csv`) and three regrade controls (`real_grid_mutate-*`, `grade_real_mutate-*.log`), driver `run_s4.sh` and `run_s4.out` (ran at code commit `cda6271c`) |
