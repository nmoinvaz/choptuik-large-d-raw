# I1273-mac-walk: |F1| and beta of the 22-node walk (D 3.0109375-3.00915625), the 117-row table and its fits

Machine: mac (Apple M5 MacBook Air, the coordinator's). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1273
Code: choptuik-large-d branch `lowd/i1273-walk22` at f89bb74d (solver/lowD_spectrum.py, solver/lowD_endgame.py,
solver/plot_lowD_endgame.py), venv-314 (Python 3.14.7, numpy 2.5.4, python-flint 0.9.0). States read from this
repository at 7cd233e49; each row's path is in sources.csv. Written 2026-12-17.

## Files

- `bar.md`: the consistency bar, committed before any 22-node state was read.
- `spectrum_base.jsonl`, `.log`: `lowD_spectrum.py --fit=21:63` on the 59 states of main's table (b9e24d62).
  `lowD_endgame.py table` on them reproduces main's hp/data/f1_beta_lowD.csv bit for bit (`table59.csv` is that file).
  I1273-mac's spectra predate the 12-12 correction and do not hold its five re-read rows; these do.
- `spectrum_walk.jsonl`, `.log`: the 58 walk states, one per D, each the state hp/data/delta_tilted_lowD.csv cites, except
  W51 and W52, read from their re-solves `I1153-mm5/frontier/h22/R4/W51r`, `W52r`. `spectrum_w5152_orig.*`: the cited
  W51 and W52 solves, whose F1, beta and Delta equal the re-solves' in double precision.
- `make_sources.py`, `sources_walk.csv`: the walk's rows with each state's record (converged, reason tol, F <= 1e-26, D,
  M 320, 22 nodes); it exits 1 if any fails. `sources.csv`: main's 59 sources and these 58.
- `spectrum_bar.jsonl`, `.log`, `bar_check.py`, `bar_check.log` (rc 1): the bar of bar.md. The 22-node solves at D
  3.01125, 3.0115 and 3.012 and the walk's first state (D 3.0109375) pass; at D 3.011 |F1| differs from the table's
  21-node row by 6.753e-5 against 3.75e-5. The two solves' Delta differ by -3.840e-7 there, and at the four D the |F1|
  difference is -93 to -237 times the Delta difference: the 21-node row's horizon series error
  (notes/LOWD_FIGURES.md), not the reader.
- `spectrum_seed3135.jsonl`: the converged M 320 state at D 3.0135 (I1153-dh610/nh/D3.0135/nh3135r) and the M 384 seed
  the table's row reads (I1153-mm5/states/seed_D3.0135_M384.npz, resampled from it, no record): F1 and beta agree to
  3e-14 and 1e-17.
- `f1_beta_lowD.csv`, `table.log` (rc 0): the 117-row table, equal to the branch's hp/data/f1_beta_lowD.csv.
- Controls, each rc 1 as it must be: `ctl_layout.log` (`lowD_spectrum.py --mutate=layout`, a state read with one node
  fewer), `ctl_round6.log` (`table --mutate=round6`, every D at six decimals: 44 walk rows would not read back as their
  state's D), `ctl_unconverged.log` (`table --mutate=unconverged`).
- `fit_main.log` (rc 0): `lowD_endgame.py fit` on the 117 rows; reading L. `fit_mut.log` (rc 1): `--mutate=plant_P`.
- `sens.py`, `sens.log`: reported, not readings. The rule on the 59 rows, all 117, the 59 with every 8th walk row
  (the first table's spacing at its low end) and the 59 with the lowest walk row; the walk rows about each beta line;
  the local slope -d|F1|/d ln e between the rule's neighbours; the 59 rows' logarithm at the lowest D.
- `f1_beta_lowD.svg`, `plot.log`: `solver/plot_lowD_endgame.py` on the 117 rows.

## Commands (from the choptuik-large-d checkout; RAW is a clone of this repository, W = RAW/I1273-mac-walk)

    python3 solver/lowD_spectrum.py <the 59 paths of table59.csv's source column> --fit=21:63 --json=$W/spectrum_base.jsonl
    python3 $W/make_sources.py . RAW 7cd233e49 > $W/sources_walk.csv
    python3 solver/lowD_spectrum.py <the 58 npz of sources_walk.csv> --fit=21:63 --json=$W/spectrum_walk.jsonl
    python3 solver/lowD_endgame.py table hp/data/f1_beta_lowD.csv $W/sources.csv $W/spectrum_base.jsonl $W/spectrum_walk.jsonl
    python3 solver/lowD_endgame.py fit;  python3 solver/plot_lowD_endgame.py
    (cd $W && python3 bar_check.py table59.csv spectrum_bar.jsonl <checkout>/solver/proof)
    python3 $W/sens.py solver hp/data/f1_beta_lowD.csv
