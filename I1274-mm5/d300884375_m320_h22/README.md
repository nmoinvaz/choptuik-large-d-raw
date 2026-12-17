# I1274-mm5/d300884375_m320_h22: gamma at D 3.00884375 on the walk state W66r, M 320, 22 nodes

Machine: mm5 (macmini-m5-pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), m455: the run of `../d31090625_m320_h22/` on the walk state W66r. Written 2026-12-17 12:39 UTC, before any check line; `forecast.md` at the same time.

## Input

`I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz` (W66's valley-replanned re-solve of R5, in main as the walk's point 67; raw commit f02bedab16).

- sha256 c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281 (1174082 bytes), checked against the order's c44820ac6ae2c656
- D 3.00884375, M 320, tilted chart, 22 nodes.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-1274m` (main 23a065f8, sha256 ac056b7dbf1750a3...), venv-1274 (kernel built 2026-12-12 00:59, as for the d31090625 runs), `nice -n 10`, `timeout 48h`, through `jobm3.sh` with `HPDIR` set to the worktree; no code changed. `rii.py` at 23a065f8 differs from 449a5924 (the worktree of the d31090625 run) by commit 63f23238: `main()`'s state set-up moved into a function `build()`, no change of the flags or the arithmetic.
Settings as in `../d31090625_m320_h22/`: `--tilt --storage block --plan stored --sigma 9.11772 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save`. sigma is t5's quadratic fit.

## Checks and the stop rule

`chain.sh` runs the three checks `plain` (own plan), `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py`: go when stored is at most 1e-14, control above 1e-10, and plain and stored within a factor 10 of each other (t5's rule, new here). Otherwise it logs "stop" in `probe_stop.txt` and the main run does not start. `rule_test.log`: go on t5's expected values (1.651e-27, 2.745e-28, ratio 6.01) and stop on four broken inputs (plain 10x high, control 2.3e-12, stored 2.7e-9, plain 10x low).

## Newton gate (read 2026-12-17 14:01 UTC, clock-checked; reported to t5 and posted on #1274, comment 7808394095)

| item | read | forecast (range) | in range |
|---|---|---|---|
| plain check, max abs F | 1.651e-27 | 1.65e-27 (5e-28..1e-26) | yes |
| stored check | 2.745e-28 | 2.7e-28 (1e-28..2e-27) | yes |
| control | 4.162e-04 | 2.3e-4 (1e-4..1e-3) | yes |
| stop rule | go, plain/stored 6.01 | go | yes |
| Newton 1, max abs F, dDelta, seconds | 1.992e-28, +2.109e-31, 2353 | 3e-28, ~3e-32 magnitude, 2630 (2300..3200) | yes |
| Newton 2, max abs F, dDelta, seconds | 3.782e-28, +7.114e-32, 2377 | 5e-28 (1.5e-28..3e-27), ~3e-32, 2560 | yes |

Newton |F| is below 1e-26 after both steps (t5's bar). Step 2 raised |F| 1.9x, the floor. The first iterate's lam - sigma is printed after the factor (forecast about 19:45 UTC).
