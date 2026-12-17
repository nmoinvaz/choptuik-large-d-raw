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

## Results (2026-12-17 19:43 UTC; run 12:42:07 to 19:42:51 UTC, exit 0; read from `rii_m320_block.log` at each predicted step)

**gamma 0.10967626187422281304 at D 3.00884375, M 320, 22 nodes, lam 9.117743282924832919** (gamma = 1/lam). Residual max|M(lam) x| / max|x| 1.145e-21. Converged in 3 iterations (tol 1e-15).

| step | lam | change | correction | evaluations | seconds |
|---|---|---|---|---|---|
| factor at sigma 9.11772 | pivots 2.37e-05 .. 1.55e+04, sign +0, ln\|det\| nan | | | | 19,136 |
| 1 | 9.1177432837387915114 | +2.328e-05 | 5.548e-06 | 6 | 395.1 |
| 2 | 9.1177432829248285611 | -8.140e-10 | 1.129e-12 | 5 | 341.0 |
| 3 | 9.117743282924832919 | +4.358e-15 | 1.118e-17 | 4 | 281.5 |
| compare (after the two Newton steps) | 9.117743282924832919 | -5.771e-20 (gamma -6.942e-22) | 1.997e-22 | 4 | 265.5 |

The compare step re-solves on the Newton-stepped state: lam moves by 5.8e-20, so gamma does not depend on the two Newton steps at this size.
`/usr/bin/time -l`: 25,244 s real, 238,821 s user, 267.7 s sys, 3,102,900,224 bytes maximum resident set (3.10 GB), 39,960,282 involuntary context switches. Load at the start: four venv-weil jobs of another project, one core each (`load_at_start.txt`).
The lam - sigma of the first iterate, +2.328e-05, is below the 1e-3 of t5's question (reported at 19:27 UTC).

### Forecast scored (rows of `forecast.md`; the checks and Newton rows were scored at the Newton gate above)

| quantity | forecast (range) | observed | in range |
|---|---|---|---|
| factor seconds | 20,650 (18,500..26,000) | 19,136 | yes |
| smallest pivot | 2e-5 (5e-6..1e-4) | 2.37e-05 | yes |
| largest pivot | 1.5e3 (5e2..5e3) | 1.55e4 | **no, 10x above** |
| iterations to 1e-15 | 5 (4..6) | 3 | **no, two fewer** |
| first iterate, lam - sigma | 1e-3 (1e-4..1e-2; P above 1e-3 0.5) | +2.328e-05 | **no, 4x below the range** |
| seconds per iteration | 300, 280, 280, 226, 224 (mean 262; 200..380) | 395.1, 341.0, 281.5 (mean 339) | the first is above 380; the mean is above 262 |
| residual check | 1e-24 (1e-27..1e-15) | 1.145e-21 | yes |
| compare step | 230 s (190..300) | 265.5 | yes |
| gamma | 0.1097 (0.1090..0.1105) | 0.10967626 | yes |
| total wall | 27,500 s (24,500..34,000) | 25,244 | yes |
| user cpu / sys | 257,000 s / 340 s (230,000..300,000 / 250..600) | 238,821 / 267.7 | yes |
| max resident set | 5.3 GB (4.8..6.0) | 3.10 GB | **no, 0.58x** |
| exit code | 0 (P 0.9) | 0 | yes |
| end of run | about 20:30 UTC (18:30..23:00) | 19:42:51 | yes |

Pass (t5): the control fires (4.162e-04), Newton |F| below 1e-26 after the steps (3.782e-28), the iterations reach 1e-15 within the 16-step cap (3): all three hold.
Misses: the largest pivot, the iteration count, the first iterate's size and the memory. The memory forecast scaled the reference's 4.002 GB by the step ratio 1.317; the run used 3.10 GB, so RSS does not scale with the number of steps here (not investigated).
