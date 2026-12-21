# I1274-dh370/d300884375_a320_h22: gamma at D 3.00884375 (W66) on the stretched grid at M' 320 (#1302 stage 3 seed), 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m504, queued behind W98. dh170 reads the same point at M' 256 (`I1274-dh170/d300884375_a256_h22`), so the pair gives W66's M' error.
Written 2026-12-21 by t2b, before any check line; `forecast.md` the same.

## Input

`I1302-dh610/stage3/seed/a320w66_D3.008844_M320.npz` at raw origin/main 2cd748abc (`git show origin/main:<path>` into `~/Source/i1274-scratch/in_W66_a320.npz`, outside this folder): the stage 3 seed's converged M' 320 solve on the arctan map s0 1.94, L 0.42. sha256 2d519bb1dc3e4cc4ca64f7bdb0203b281f51119d2183bc25c391615ed03b9d01, size 1,005,334 bytes. The state stores D 3.00884375, M 320, 22 nodes, map [1.94, 0.42], a designed chart and its plan (21 segments); Delta 2.045804111812896.

## Build and settings

The W98 a320 run's (`../d300784375_a320_h22/`): hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.1179 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300884375_a320_h22_newton.npz`, `timeout 30h`.
sigma 9.1179 is t5's (m504): the uniform M 320 lam at W66 (9.11774) plus the 1.68e-4 by which the stretched grid sat above uniform M 320 at W56.

Changes from `../d300784375_a320_h22/`: state, paths, sigma, output names (`d300884375_a320_h22_newton.npz`). Units: `i1274w66` (chain.sh), `i1274w66g` (gate.sh), `i1274w66t` (stamps.sh on run.log). Guard: every check line must print ` M 320 map [1.94, 0.42]` and `chart designed`. Gate as in m494: Newton step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26; step 2: at most 1e-26 passes to the factor, above it the unit is stopped before the factor and reported. No `--match out` check unless the stored check reads above 1e-26.

Stop and report at once: any stop rule or guard firing; lam needing more than 6 iterations; lam more than 0.01 from sigma.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_a320_block, d300884375_a320_h22_newton.npz, stamps.log.
