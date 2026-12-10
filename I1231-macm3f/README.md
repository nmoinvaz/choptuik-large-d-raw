# I1231-macm3f: two last failed lifts of #1231 (D 3.175 to M 320, D 3.125 M 384 record)

Machine: macm3 (MacBook Air M3, 8 cores, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Order: coordinator t5, 2026-12-10 14:28 UTC (two points, predictions in `desk/` first, stop rules: a call above 1e-25 that cuts |F|
by less than 10x, 2x the wall prediction, 12 GB).

- `inputs/`: dh170's states from I1231-dh170 (copied unchanged): `lift1231_D3.1750_M256.npz` (start of point 1), `lift1231_p1_D3.1750_M320_ckpt.npz` and
  `_fail.npz` (its stalled lift), `lift1231_D3.1250_M320.npz`, `lift1231_p1_D3.1250_M384.npz` and `lift1231_D3.1250_M384_ckpt.npz` (point 2).
- `tools/run_point.py` (the stop rules), `tools/f_point.sh` (one lift, tag lift1231f), `tools/fp_check.py` (checkpoint fingerprint check).
- Code: worktree choptuik-i1153m3 (hp built 2026-12-05 03:04 UTC) with venv-macm3-i1153, as for the M 192 points.

## Results

| Point | Result | |F| | Wall | Peak RSS | Step vs lower M |
|---|---|---|---|---|---|
| D 3.175 M 320, nodes kept (0.9 last), ks 600 | stopped by the 10x rule (call 1 lam 0.125) | 2.1e-8 | 1587 s | 2.62 GB | none |
| D 3.175 M 320, node 0.95 added | converged, Delta 3.0333229496269682 + -1.533679e-16 | 8.98e-29 | 3524 s | 2.90 GB | -1.946e-15 |
| D 3.125 M 384 | not run: the driver would not resume dh170's checkpoint (plan differs, multidouble 6.4.0 against 6.9.0); dh170 resumes it | | | | |

Measured call times, for later predictions (M 320, f64 block storage, 8 threads alone, ks 600, kc 100, nice 10):
pass 1 Newton call 697-876 s (1072-1189 steps), pass 2 call 373-384 s (541 steps); M 160 f64 about 50 s a call (4 threads).
dh170's ks 250, 4 threads: 3707 s a call at M 320.
The node at 0.95 cured the D 3.175 stall: the Newton step was the same, the line search took lam 1 instead of 0.125.
Posts: #1231 comments 7590197286 (stopped), 7592028784 (converged). Tools: `tools/block_content.py` (block content, `--selftest`, `--selftest --mutate=1` must fail), `tools/g_point.sh`.
