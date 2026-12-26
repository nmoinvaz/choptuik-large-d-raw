
## 2026-12-26 03:45 UTC: series states D 9.4 to 12.5263 at --M=128
Convert with --M=128 (seconds to a minute each), s2a.py, rt_shoot_map.py --M=96 (or 64), regrid.
Forecast: |F| after the map 1e-8 to 1e-6 at M 96, 1e-7 to 1e-5 at M 64. Condition number at D 10 M 48 above 1e16 (D 16 M 32 was 2.5e22).

## 2026-12-26 04:43 UTC: first solve at D 10 (scored in REPORT.md)
Forecast: start |F| 9e-7 (M 48, default cut 13). Newton f64 at M 48: refused or solved within 20 min; condition at D 10 M 48 above 1e16.
Solve first at M 48 (--kc=400 --ks=1100), then M 64, 96.

## 2026-12-26 05:50 UTC: staged solves at M 32, D 12.5263 and D 9.4 (2 threads each, load ~21)
Forecast: stage with cut 1e-6 contracts |dz| to ~1e-7 as at D 10; whole solve 10-40 min each; D 12.5263 ends at floor, D 9.4 may stall at a later stage.
