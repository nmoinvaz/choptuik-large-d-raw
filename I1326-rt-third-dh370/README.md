# I1326-rt-third-dh370: logs, scripts and mapped starts of solution 3 for the RT solver, no solved state

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 (task #1328).

The first solves and the walk were made on other machines by the coordinator, so this folder has no solved state.
- `low/`: series states (ser_, like_), M 96 and M 128 conversions (g96_, g128_, A96_, A128_), rt_shoot_map outputs (m96_, q96_, d96_, c21_/c31_ cuts), regrids (q48_, q32_) and the logs and scripts that made them. `cv/` is the fixed series_to_grid.
- `s3st/`, `work2/`: earlier starts from the grid states and the series states at M 48, with their refused Newton logs.
- `ctl/`: failed control attempts.
- `forecast.md`, `REPORT.md`, `RESUME.md`: forecasts, findings (|F| by block, D 10 conversion table) and handover.
