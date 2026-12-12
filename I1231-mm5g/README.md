# I1231-mm5g: D 3.6 lifted from M 192 to M 256 and D 3.25 from M 320 to M 384

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, 48 GB, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Order (k14): t5, 2026-12-11 (hc relay), queued behind I1231-mm5f's D 3.11875. Lift D 3.6 (M 192 -> 256, table err 3.3e-18) and
D 3.25 (M 320 -> 384, err 1.6e-18) with `highm_check.py lift`, two passes, as in I1231-mm5f. Build and driver as there: main b9993291,
`~/Source/choptuik-main-lift2`; `tools/lowd_lift.sh` from I1231-mm5f with the per-M cap 28800 s (8 h as ordered).

## Inputs

The start of each row is the `source` of main's Delta table row (hp/data/raw_sources.csv), copied from the raw-data repository's
origin/main and compared (`git show origin/main:<path> | cmp`, identical; blob hashes in `inputs/SHA256SUMS` are of the files):

| D | M | start | from | table row |
|---|---|---|---|---|
| 3.6 | 192 | `inputs/lift1231e_D3.6000_M192.npz` | I1231-macm3e `states/lift1231e_D3.6000_M192.npz` (blob b8c176c38) | 3.4527209746078436 -1.1646096102e-16, \|F\| 2.7e-27 |
| 3.25 | 320 | `inputs/lift1231_D3.2500_M320.npz` | I1231-dh170 `states/lift1231_D3.2500_M320.npz` (blob b0588163f) | 3.1931538137721875 +1.389025460e-16, \|F\| 9.5e-29 |

Forecasts: `desk/pred_k14.md` (written before any start).

## Results (2026-12-11, mm5)

Both rows are stopped; neither lifted.

| row | outcome | files |
|---|---|---|
| D 3.6, M 192 -> 256 | run 1 stopped by the pilot after call 1 (23:02 UTC, `desk/stopped1_D3.6/`); run 2 under the AGENTS rule, 8 calls, not converged, 2-norm \|F\| 1.35e-10 (the log's 4.9e-11) | `out/lift_D3.6.log`, `states/lift1231_p1_D3.6000_M256_ckpt.npz` (it 8) |
| D 3.25, M 320 -> 384 | start \|F\| 9.8e-12 (max entry); call 1 (f64) lam 0.0039, call 2 (dd4 retry) lam 0.00098; stopped by TERM at 23:31:45 UTC | `out/lift_D3.25.log`, `desk/D3.25_stop_tail.txt`, `states/lift1231_p1_D3.2500_M384_ckpt.npz` |

Desk checks, no Newton (tools in `tools/`):

- `desk/start_diag.md`: residual per block, resample round trip, plans (not the cause).
- `desk/jac_check_D3.6_M256.log`: exact-jvp check of the f64 and dd4 steps at the D 3.6 start: 2.0e-4 and 9.3e-5.
- `desk/fail_tails.md`, `tails.jsonl`, `desk/block_table.txt`: kc 100..300 at both starts: not the centre series.
- `desk/noise_randomv_*`: random unit v is already nonlinear at h 1e-12 on the M 384 state; the converged M 320 control is linear at 1e-12 only. Uninformative.
- `desk/plan_check_D3.6_M256.*`, `desk/plan_check_D3.25_M384.*`: F under two plans differs by 3e-29 and 2e-28; merits fixed and re-planned agree. D 3.6: all of F is in block 0 and the Newton step is long (|dz| 2.6e-6). D 3.25: the f64 step's horizon block is wrong (|J dz + F|/|F| = 13.8).

## D 3.6 M 256 at kc 200 (2026-12-11)

Converged: |F| 4.7e-29, Delta 3.4527209746078436 (lo -1.1657e-16), tail_c 1.1e-65 (kc 200), tail_h 2.2e-220 (ks 600).
`out/lift_D3.6_kc200.{log,jsonl}` (the row's json; holds kc, ks, tail_c, tail_h), `states/lift1231kc200_D3.6000_M256.npz`
(final), `states/lift1231kc200_p1_D3.6000_M256.npz` (pass 1), start `inputs/start_D3.6000_M256_kc200.npz` (`tools/make_start_kc.py`
from the kc-150 end state `states/lift1231kc150_p1_D3.6000_M256_ckpt_call6.npz`). Earlier kc 100 and kc 150 runs:
`out/lift_D3.6.log`, `out/lift_D3.6_kc150.{log,jsonl}`; their tails are not small (kc 100 1.3e-10, kc 150 2.5e-12).
