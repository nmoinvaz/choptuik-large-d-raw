# I1231-macm3f: two last failed lifts of #1231 (D 3.175 to M 320, D 3.125 M 384 record)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Order: coordinator t5, 2026-12-10 14:28 UTC (two points, predictions in `desk/` first, stop rules: a call above 1e-25 that cuts |F|
by less than 10x, 2x the wall prediction, 12 GB).

- `inputs/`: dh170's states from I1231-dh170 (copied unchanged): `lift1231_D3.1750_M256.npz` (start of point 1), `lift1231_p1_D3.1750_M320_ckpt.npz` and
  `_fail.npz` (its stalled lift), `lift1231_D3.1250_M320.npz`, `lift1231_p1_D3.1250_M384.npz` and `lift1231_D3.1250_M384_ckpt.npz` (point 2).
- `tools/run_point.py` (the stop rules), `tools/f_point.sh` (one lift, tag lift1231f), `tools/fp_check.py` (checkpoint fingerprint check).
- Code: worktree choptuik-i1153m3 (hp built 2026-12-05 03:04 UTC) with venv-macm3-i1153, as for the M 192 points.
