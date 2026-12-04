# I1180-win2: the f64 range of Delta_inf in float64, la.lstsq and exact arithmetic, and the callers' outputs before and after

Machine win2 (Windows 11, Python 3.14.10, numpy 2.5.4, scipy 1.18.1, the 6.8.0 build's venv `venv-i1169`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1180 (from #1175, the float64 audit).
Code: branch `wip/i1180-final-fit` of choptuik-large-d (from main 906de79c): `solver/final_fit_exact.py`, `solver/final_fit.py`, `solver/proof/check_la_sites.py`, `check_numbers.py`, `notes/CONSISTENCY_AUDIT.md`.

- `ffx_run1.txt`: `final_fit_exact.py` before the change (production = float64 route); `ffx_run2.txt`, `ffx_run3.txt` after it (production = la); `ffx_mut_c0.txt`, `ffx_mut_planted.txt`: the two controls (exit 1).
- `before/`, `after/`, `final/`: stdout, stderr and exit codes of `run_set.sh` (final_fit, --range, --plant, --plant --mutate, formula, highd_check, candidates, rational_fit, check_numbers) at main, with the la route, and at the branch head.
- `cn_after.txt`, `cn_selftest.txt`: `check_numbers.py` and its `--selftest` on the branch.
