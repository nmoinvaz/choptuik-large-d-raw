# AC75d-dh370: non-radial counts of r^(3) and r^(5) at gamma = 7/5, l = 17 to 64

Machine: dh370 (x86-64 Linux, 12 threads shared with the #1236 S13 run). Issue: task from t5, 2026-12-11 (hc), beside https://github.com/nmoinvaz/choptuik-large-d/issues/1236.
Code: `solver/harmony/implosion/euler_nonradial_checks.py` at main 01131fd3 (python-flint 0.9.0, venv-s13).
counts/NAME.json, .err, .exit per box; NAME = n<n>_l<ell>_<A or B>_r<1 or 2>. scripts/ has the job script and queue.

## Result (2026-12-12 00:05 UTC)
Cap 23:44 UTC 2026-12-11 (t5's order); the scheduler was stopped at the cap, the boxes in flight finished (last end 00:03:10). 156 of the 204 queued boxes ran, all exit 0 and ok true; tables.csv from `euler_nonradial_tables.py counts tables.csv`: "156 rows, 0 bad".
- ell 26 to 64 for n = 3 (all A and B boxes) and n = 5; every count is 0, every |winding| < 1e-28 (printed 0.0), max phase step 0.60.
- 52 A boxes have the pair r1/r2 (K 60 / 80, xi_m 0.5 / 0.6): no pair differs. The B boxes ran r1 only (queue as made).
- Not run: 48 boxes, n = 3 with ell 17-19, 21-23, 25 and n = 5 with ell 17-25 (the queue ran from high ell down). 38.2 core-hours used.
