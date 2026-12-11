# I1231-mm5f: D 3.1125 and 3.11875 lifted from M 384 to M 512

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Order (k13): t5, 2026-12-11 (lane started 17:48:16 UTC). Lift D 3.1125 and D 3.11875 from M 384 to M 512 with `highm_check.py lift` (two passes), the two weakest rows
between D 3.1 and 3.2 at M 384 (err 5.5e-16 and 3.6e-16). Build and driver as round 3 (`I1231-mm5c/`): main b9993291,
`~/Source/choptuik-main-lift2` (its own hpkernel, no PYTHONPATH), `tools/lowd_lift.sh` from `I1231-mm5c/tools/` with one change:
the M 512 cap is 36000 s per D (10 h, as ordered) instead of 144000 s. Final pass accepts 1e-25 and stops at its floor
(`--accept=1e-25 --floor_ratio=0.1`, the script's defaults).

## Inputs

- `inputs/lift1231_D3.1125_M384.npz` (blob 1b9b08f9e, from I1231-macm3/states), `inputs/lift1231_D3.118750_M384.npz` (blob f186f9ab9, from I1231-dh370b/states),
  copied from origin/main (`git hash-object` equals the blob ids).
- `inputs/list.txt`: the queue of `lowd_lift.sh`. D 3.1125 first (the pilot); D 3.11875 is added after the pilot.

## Order's gate

Pilot: D 3.1125 alone. The order reads "if pass 1 converges below 1e-25, run the rest". Pass 1 of `lift` solves to `--tol1 1e-14`
and lands where its last step puts it (earlier pass 1 at M 512: 4e-22 at D 3.1, 1.4e-20 at D 3.0875), so 1e-25 is pass 2's bar.
Reading used: pass 1 converged (`ok`, |F| below tol1, in the band of earlier pass 1s) opens the second D; the 1e-25 bar applies to pass 2.

## Files

- `out/lift_D<D>.jsonl`, `_points.jsonl` (pass 2 row is what `export_lowD.py` reads), `.log`; `states/`: converged states; `run.log`, `push.log`; `desk/pred_k13.md`.

## Results (2026-12-11, both D ended 22:07 and 22:55 UTC)

| D | pass 1 | pass 2 | lift total | final \|F\| | Delta(512) hi + lo | Delta(512) - Delta(384) | err of the 512 row | M 384 row's err |
|---|---|---|---|---|---|---|---|---|
| 3.1125 | 3453 s, 2 steps, 4.1e-19 | 10006 s, 4 calls | 15538 s | 2.36e-28 | 2.8271466675333254 -8.060044041996301e-17 | -6.82e-19 | 6.8e-19 | 5.5e-16 |
| 3.11875 | 5138 s, 2 steps, 1.15e-19 | 8549 s, 4 calls | 14965 s | 3.44e-28 | 2.852146502872247 +2.1619287120136916e-16 | -4.27e-19 | 4.3e-19 | 3.6e-16 |

Pass 2 of both ended by the floor rule (`|F|` below 1e-25 and a step cut it by less than 10x). `out/lift_D<D>_points.jsonl` holds the pass 2 rows
as export_lowD reads them; `states/lift1231_D<D>_M512.npz` is the pass 2 state, `lift1231_p1_...` the pass 1 state. Both lanes together peaked at 9.82 GB
RSS and 1600% CPU (`out/mem.log`). Forecasts and their scores: `desk/pred_k13.md`.
