# I89-dh370: bordering the horizon series of the M = 3 join at D 50

Machine: dh370-fedora (i7-8700), venv-1274 (python-flint), one process, 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

- `border/`: the output of `solver/factored_s/join2_border.py` (notes/FACTORED_FORM_S.md 13.9): the checks and their
  controls (`check_*.log`), the columns of the Green function (`measure*`), Newton at D 50.27, 50.2759 and 50.28
  (`newton*`), the divisors (`diag*`), the response per order (`profile*`), the scan of weights (`rho_scan*`), the
  drivers (`run_*.sh`), `forecast.md`, `border_system.md` and `REPORT.md`. `measure_24_30.log` is the runner's
  `measure_24:30.log`, renamed for Windows.
- `border/in/`: the states and the unbordered columns the runs read.
