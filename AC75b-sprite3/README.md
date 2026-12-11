# AC75b-sprite3: non-radial unstable modes of the gamma = 7/5 Euler implosion profile r^(3), l = 1-16 and the axial sector

Machine: Fly sprite (Linux x86-64, python-flint 0.9.0, sympy, scipy), 2026-12-11 13:34 to 14:57 UTC, code at main dc8bc520
with step 1's `solver/harmony/implosion/euler_radial_*.py` and the new `euler_nonradial_{derive,E,checks,vorticity}.py`,
merged into main afterwards. Numerical evidence.

- `nonradial_derive_*.log`: the sympy checks (clean and the three mutations `L`, `coupling`, `boost`).
- `nonradial_check_*.log`, `nonradial_selftest.log`: `euler_nonradial_checks.py check` (exact l = 1 modes, planted
  counts) and its mutations `L`, `coupling`, `lamshift`.
- `counts/`: one `count` run per box (`NAME.json`, `.exit`, `.err`); main's
  `solver/harmony/implosion/data/implosion_nonradial_counts.csv` is `euler_nonradial_tables.py counts/`.
- `nonradial_scan_l{1,2,3}.json`: sign changes of E_l on the real axis, -0.5 < lam < 6.
- `nonradial_numbers.csv` (main's `data/implosion_nonradial_numbers.csv`): q, v0, the l = 1 modes, the roots for
  l = 1-8, the axial eigenvalues and the sonic resonances; the roots come from `roots_two_res.log`,
  `complex_root_l2.log` and `complex_roots_l3to8.log` (`scripts/roots_two_res.py`, `scripts/complex_roots.py`).
- `nonradial_vorticity.log`: the axial sector.
- `rk_vc_check.log`, `rk_sonic_check.log`: the float64 integrations of the original variables (`scripts/rk_*.py`).
- `track_L.log`, `track_pair_large_L.log`, `sensitivity_to_r.log`: the l = 1 root continued in L, the pair at larger
  l, and the roots' sensitivity to r.
- `pilot*.py`, `pilot3.log`, `count_job*.sh`, `count_jobs*.txt`, `final_rerun.sh`, `run.log`: pilots, batches, run log.
