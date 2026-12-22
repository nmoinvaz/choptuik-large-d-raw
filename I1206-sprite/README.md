# I1206-sprite: the low-D refit of the cut formula, its scan, plants and predictions (#1206)

Machine: a Fly sprite (x86-64 Linux, 8 cores; at most 4 processes at nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1206.
python-flint 0.9.0, FLINT 3.6.0. Code: branch `wip/i1206-lowd` of the code repository (from main 972dbf4b), `hp/formula_cut_lowD.py`.

- `criteria.md`: the rules, committed before the scan ran, with one amendment (a timing run printed results first).
- `logs/`: each run's log.
- `forecast.md`: the forecasts written before the runs (the first one was written after the first scan started; the scan took 3 minutes, not the 6 forecast).
- `logs/final1.log`, `plants2.log`, `exponent2.log`: the runs before Amendments 4 and 5 (`final1.log` is of the code with n_s -8 to -24, 40 cells, no retrodiction); `logs/final2.log`,
  `plants3.log`, `exponent3.log`: the runs of the committed code that wrote the CSVs in the code repository's `hp/data/formula_cut_lowD_*`.
- `logs/mut_coef.log` (exit 1) and `logs/mut_row20.log` (exit 1): the two controls.
- `logs/score_verify_at_main.log`: `formula_cut_score.py --verify` at main 972dbf4b; step 0 reproduces P's stored numbers and the rebuilt table has 178 rows against 167 stored (exit 1).
- `logs/repro_P.log`: P's 57 coefficient strings reproduced from its 1411 rows (57 of 57).
- `logs/rerun/`: the committed code run again from a clean tree at the end (final, plants, exponent, step0, reader, plot, score verify) with the exit codes in `*.exit`:
  every command exits 0 except `formula_cut_score.py --verify` (1), and the rerun rewrote every `hp/data/formula_cut_lowD_*` file byte for byte (git status clean).

`score/points.csv` is the walk of #1302 stage 5 (dh610) as it stood at 2026-12-22 05:14 UTC, W127 to W138. The coordinator copied it here to score the predictions (`hp/formula_cut_lowD_score.py --walk=score/points.csv`). The live table is that of `I1302-dh610/stage5`.
