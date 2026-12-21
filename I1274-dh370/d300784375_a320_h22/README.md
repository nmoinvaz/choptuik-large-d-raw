# I1274-dh370/d300784375_a320_h22: gamma at D 3.00784375 on W98's stretched-grid state at M' 320 (#1302 stage 3), 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m502. It extends gamma(D) below the lowest stored reading (D 3.00884375) and is the first stretched-grid reading at M' 320 beside `../d300915625_a256_h22/`.
Written 2026-12-20 by t2b, before any check line; `forecast.md` the same.

## Input

`I1302-dh610/stage3/walk/w98s3_D3.007844_M320.npz` at raw 58168bc41 (`git show 58168bc41:<path>` into `~/Source/i1274-scratch/in_W98_a320.npz`, outside this folder). sha256 0c9da9f2745b19c7e69537b11ed564535373b52221711451e581afa5201e4515, size 1,005,514 bytes: the sha256 was checked before anything ran and equals the order's. The state stores D 3.00784375, M 320, 22 nodes and its plan.

## Build and settings

The a256 run's: hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go when stored is at most 1e-14 and control above 1e-10; plain is information). Information beside them: the `--match out` check (2 threads, nice 19), which should give the state's own |F| 2.13e-27.
Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.3095 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300784375_a320_h22_newton.npz`, `timeout 30h`.
sigma 9.3095 is t5's (registration): lam against Delta fitted to the 16 uniform M 320 rows from D 3.00884375 to 3.0105 (`hp/data/gamma_tilted_lowD.csv`); degree 3 gives 9.30950, degree 2 gives 9.30808, so the error bar is ±0.002 (a spread over fit degree).

Changes from `../d300915625_a256_h22/`: state, M' 320, paths, sigma, output names (`rii_a320_block`, `d300784375_a320_h22_newton.npz`), timeout 30 h, guard text ` M 320 map [1.94, 0.42]` and `chart designed`. Units: `i1274w98` (chain.sh), `i1274w98g` (gate.sh), `i1274w98t` (stamps.sh on run.log). Gate as in m494: Newton step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26; step 2: at most 1e-26 passes to the factor, above it the unit is stopped before the factor and reported.

Stop and report at once: lam needing more than 10 iterations; |lam - 9.3095| above 0.01 (a different eigenvalue); any stop rule or guard firing.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_a320_block, d300784375_a320_h22_newton.npz, stamps.log.

## Result (2026-12-21 02:42 UTC)

lam 9.3097648933749613396, gamma = 1/lam 0.10741409814888263751 at D 3.00784375, M' 320, map [1.94, 0.42], designed chart, state `in_W98_a320.npz` (raw 58168bc41). Four iterations from sigma 9.3095 (changes +2.650e-4, -9.642e-8, +6.897e-12, -1.071e-15; 176.5, 145.5, 113.8, 113.2 s), final correction 1.683e-18, residual max|M(lam)x|/max|x| 3.476e-22; after the Newton steps (|F| 1.939e-27, then 8.835e-29, from the stored check's 2.132e-27) lam differs by -1.885e-19 (gamma +2.174e-21). The checks (plain, stored, `--match out`) all read 2.132e-27, the state's own value, so there was no valley-match offset here. Newton 7408 + 7287 s, factor 32,215 s (pivots 3.42e-5 to 6.85e4, sign +0), wall 13:13:42 (13:28:42 UTC start), 980% CPU, peak RSS 3.26 GB, exit 0. Both gates passed; no restart. |lam - sigma| 2.65e-4, so lam is 2.65e-4 above t5's registered 9.3095 (error bar ±0.002, the spread over fit degree). Scored against the forecast in `forecast.md`.
