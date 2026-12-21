# I364-mac: reruns of Theorem B(1)'s M = 1 scripts and desk forecasts for the B(3) script map

Machine: a fanless MacBook Air (Apple M5, 10 cores, macOS 27.0.1), Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0,
under `nice -n 10`, at most two processes at once.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Written for `proof/B3_scope.md` of the main repository (branch `wip/i364-b3map`), its sections 4 and 5. Nothing here
is an M = 3 certificate.

- `checks/`: each M = 1 script of the map run once at main commit 5f1a6038 (2026-12-18, 11:01 to 11:08 UTC), with every
  output path pointed here so that no stored file in `solver/proof/` changed. `runs.tsv` lists name, start, end, wall
  time, exit status and command; each `<name>.out` starts with its command (`$P` the Python, `$S` the scripts' folder,
  `$OUT` this folder). `queues/` holds the runner and the four queues. `liprep/` is the output of `b8m_lc_liprep.py`.
- `desk/coeffs_t0.py` (`coeffs_t0.log`): t = 0 fast-row coefficients and the transport generator's eigenvalues at
  A(1)'s zero and A(3)'s centre, double precision.
- `desk/forecast_n0.py` (`forecast_n0.log`): the ln n0(3) forecast arithmetic of B3_scope.md section 4 (a conjecture).
- `zmax3/`: Z_max(3), the radius at which B5(1)'s sampled fixed point closes at M = 3, in double precision, with the
  planted M = 1 check, the controls and the forecast written before the M = 3 run (its README).
