# I1273-mac-walk: |F1| and beta of the 22-node walk and of the states the Delta tables cite, the 117-row table and its fits

Machine: mac (Apple M5 MacBook Air, the coordinator's). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1273
Code: choptuik-large-d branch `lowd/i1273-walk22` at f266f4a8 (solver/lowD_spectrum.py, solver/lowD_endgame.py,
solver/plot_lowD_endgame.py), venv-314 (Python 3.14.7, numpy 2.5.4, python-flint 0.9.0). States read from this
repository at 7cd233e49; each state's path and record are in sources.csv. Written 2026-12-17; the second part (the
cited states, the record and citation checks, panel c of the figure) the same day, on the coordinator's review.

## Files

First part (the walk added to main's 59 rows):

- `bar.md`: the consistency bar, committed before any 22-node state was read.
- `spectrum_base.jsonl`, `.log`: `lowD_spectrum.py --fit=21:63` on the 59 states of main's table (b9e24d62).
  `lowD_endgame.py table` on them reproduced main's hp/data/f1_beta_lowD.csv bit for bit (`table59.csv` is that file).
- `spectrum_walk.jsonl`, `.log`: the 58 walk states, W51 and W52 from their re-solves (`h22/R4/W51r`, `W52r`).
  `spectrum_w5152_orig.*`: the W51 and W52 solves the Delta table cites, equal to the re-solves in double precision.
- `make_sources.py`, `sources_walk.csv`: the walk's rows with each state's record.
- `spectrum_bar.jsonl`, `.log`, `bar_check.py`, `bar_check.log` (rc 1): bar.md's checks against main's table. At D 3.011
  |F1| of the 22-node solve differs from the 21-node row by 6.753e-5 against 3.75e-5 (the horizon series' error,
  notes/LOWD_FIGURES.md). bar_check.py later got a guard for equal Delta (it divided by the Delta difference); the bar
  is unchanged, and rerun on main's table it prints bar_check.log line for line.
- `spectrum_seed3135.jsonl`: the M 384 seed at D 3.0135 that main's row read, and the converged M 320 state it was
  resampled from: F1 and beta agree to 3e-14 and 1e-17.
- `prev.csv`: the first part's 117-row table (branch at f89bb74d).

Second part (every row reads the state the Delta tables cite, and every state needs a converged record):

- `make_sources_all.py`, `.log`, `sources.csv`, `cited.txt`: for each D of prev.csv the state
  hp/data/delta_tilted_lowD.csv marks best, else delta_dd_lowD.csv's (found by M and the exact Delta_hi, Delta_lo among
  its folder's states), and every state's record: its solve's json, or the points jsonl of its Delta-table row in its own
  folder. No record: the D 3.0135 seed and I1014-dh170's lowD1014b (D 3.0475). No cited state: D 3.3875 (none cited),
  D 4 (the cited M 192 lift kept no state). cited.txt: the 39 cited states prev.csv did not read.
- `spectrum_cited.jsonl`, `.log`: lowD_spectrum.py on those 39 states.
- `select_spectra.py`, `spectrum_table.jsonl`: one spectrum line per D, the cited state's where there is one.
- `f1_beta_lowD.csv`, `table.log` (rc 0): the table, equal to the branch's hp/data/f1_beta_lowD.csv.
- `changed_rows.py`, `changed_rows.txt`: the 39 rows whose state changed, with the change of |F1|, beta and
  beta/sqrt(e) at full precision; the other 78 rows are bit for bit prev.csv's.
- Controls, each rc 1 as it must be: `ctl_prev_states.log` (prev.csv's states: 39 rows off the Delta tables, two of
  them without a record), `ctl_norecord.log`, `ctl_unconverged.log`, `ctl_uncited.log`, `ctl_round6.log` (the
  `table --mutate=` of each name), and from the first part `ctl_layout.log` (`lowD_spectrum.py --mutate=layout`).
- `bar_changed.log` (rc 1): bar.md's bar, unchanged, on each changed row's new state against its prev.csv row. Fails at
  D 3.011 (the 21- to 22-node change, as before) and D 3.0155 (+4.537e-5, M 320 to M 384: Delta moves by -3.447e-7, the
  Delta table's change from the next lower M there). Every beta/sqrt(e) change passes.
- `rows15.py`, `table15_new.csv`, `bar_new15.log` (rc 0): the bar against the new table's rows at bar.md's 15 D. The
  walk's first state misses the quartic by -1.138e-5 in |F1| (bar 4.39e-4) and +1.243e-4 in beta/sqrt(e) (bar 1.81e-4).
  The four same-D checks compare a state with itself there and prove nothing.
- `smooth_rows.py`, `smooth_rows_old15.log`, `smooth_rows_new15.log`: rms about the quartic and cubic in ln e on those
  15 rows, main's (1.250e-5, 4.415e-5) and the new table's (1.206e-5, 5.162e-5).
- `fit_main.log` (rc 0): `lowD_endgame.py fit` on the 117 rows; reading L. `fit_mut.log` (rc 1): `--mutate=plant_P`.
- `sens.py`, `sens.log`: reported, not readings. The rule on the 59 D of the first table, all 117, the 59 with every
  8th walk row and the 59 with the lowest walk row; the walk rows about each beta line; the local slope
  -d|F1|/d ln e between the rule's neighbours; the first table's logarithm at the lowest D.
- `f1_beta_lowD.svg`, `plot.log`: `solver/plot_lowD_endgame.py` on the 117 rows.

## Commands (from the choptuik-large-d checkout; RAW is the absolute path of a clone of this repository, W=$RAW/I1273-mac-walk)

    python3 $W/make_sources_all.py . $RAW 7cd233e49 $W/prev.csv > $W/sources.csv
    python3 solver/lowD_spectrum.py $(sed "s#^#$RAW/#" $W/cited.txt) --fit=21:63 --json=$W/spectrum_cited.jsonl
    (cd $W && python3 select_spectra.py prev.csv spectrum_cited.jsonl spectrum_base.jsonl spectrum_walk.jsonl spectrum_w5152_orig.jsonl > spectrum_table.jsonl)
    python3 solver/lowD_endgame.py table hp/data/f1_beta_lowD.csv $W/sources.csv $W/spectrum_table.jsonl --raw=$RAW
    python3 solver/lowD_endgame.py table /tmp/x.csv $W/sources.csv $W/spectrum_base.jsonl $W/spectrum_walk.jsonl --raw=$RAW   # ctl_prev_states, rc 1
    python3 solver/lowD_endgame.py table /tmp/x.csv $W/sources.csv $W/spectrum_table.jsonl --raw=$RAW --mutate=norecord   # and unconverged, uncited, round6
    python3 $W/changed_rows.py $W/prev.csv hp/data/f1_beta_lowD.csv $W/spectrum_*.jsonl
    (cd $W && python3 bar_check.py prev.csv spectrum_cited.jsonl <checkout>/solver/proof)
    (cd $W && python3 rows15.py table59.csv f1_beta_lowD.csv > table15_new.csv && python3 bar_check.py table15_new.csv spectrum_bar.jsonl <checkout>/solver/proof)
    python3 solver/lowD_endgame.py fit;  python3 solver/plot_lowD_endgame.py
    python3 $W/sens.py solver hp/data/f1_beta_lowD.csv

The first part's commands (spectrum_base, spectrum_walk, sources_walk) are in this file's history at 53832673.
