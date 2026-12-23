# I89-weight-sprite: binomial and log-concave weights for the horizon series at D 50, M = 3 (#89)

Machine: Fly sprites (x86-64 Linux, 8 vCPUs), Python 3.14, python-flint 0.9.0, FLINT 3.6.0, at most 4 processes under `nice -n 10`, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Written by `solver/factored_s/join2_weight.py`; the note is notes/FACTORED_FORM_S.md 13.10. Numerical evidence, no bound. The input state is
`I89-dh370/border/in/Z.json`.

- `point.npz`: `--point`'s output (midpoints as float64). `forecast.md`: the forecasts, written before the runs, and their scores.
- `commands.log`, `last_*.out`: the checks and controls with their exit codes. `d2*.log`, `arbcheck.log`, `opt*.log`, `convex*.log`: the long runs.
- `rerun/`: `--point`, `--resp`, `--check`, `--d2check`, `--profile`, a part of `--grid` and six controls run again from the merged code on another
  sprite (`r89.sh`, `summary.txt`): all 11 end as expected, and the profile and grid tables equal the stored ones to the digit.
- Not here: the response file (128 MB; `--resp` makes it in two minutes) and the curvature scan (148 MB; `--d2`, 55 minutes on four processes).
