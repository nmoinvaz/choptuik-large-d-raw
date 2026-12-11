# AC75-sprite3: radial unstable modes of the gamma = 7/5 Euler implosion profiles r^(3) and r^(5), by the winding of an entire E(lambda)

Machine: Fly sprite (Linux x86-64, python-flint, mpmath, sympy, numpy), 2026-12-11 10:40 to 12:12 UTC, code at main
50035c70 with `solver/harmony/implosion/euler_radial_derive.py`, `euler_radial_E.py`, `euler_radial_checks.py` and
`euler_radial_colloc.py` (new), merged into main afterwards.

- `derive_*.log`: the sympy derivation and its three mutations. `nlw_*.log`: the cubic NLW winding code's own checks
  (the proved count at d = 7), run first.
- `radial_check_*.log`: `euler_radial_checks.py check` clean, its mutations (coupling, lamshift, sign) and n = 5;
  `radial_selftest.log`.
- `radial_count_*.json`: the winding counts (one JSON line each; `_r1`, `_r2` the two resolutions); `radial_counts.csv`.
- `radial_numbers.csv`, `radial_numbers_n5.csv`, `radial_extra.csv`: the profile's sonic data, kappa, the real zeros of E,
  r from matching, sensitivities, far-field slopes, collocation (`collect_*.py`, `scripts/`, `extra_*.log`).
- `radial_colloc_*`: the Chebyshev collocation cross-check. `final_rerun.sh` reproduces every log.
- `before_fix/`: the outputs of the code before a NaN defect at |Im lambda| >= 12 was fixed; kept as evidence, not results.

Main's `solver/harmony/implosion/data/implosion_radial_counts.csv` is `euler_radial_tables.py counts` on this folder,
the same rows as `radial_counts.csv`.
