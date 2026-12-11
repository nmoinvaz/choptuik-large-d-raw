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
