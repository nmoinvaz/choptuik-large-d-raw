# I1274-dh370/d300915625_a256_h22: gamma at D 3.00915625 on W56's stretched-grid state at M' 256 (#1302 stage 2 A256), 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m494, registration #1274 comment 7881942508. It is the M' 256 partner of dh170's M' 320 reading (`I1274-dh170/d300915625_a320_h22`) on the same stretched grid; their difference gives the M' error. It runs at the same time as dh170's.
Written 2026-12-20 by t2b, before any check line; `forecast.md` the same.

## Input

`I1302-dh610/stage2/a256w56_D3.009156_M256.npz` at raw 1cf330b14 (`git show 1cf330b14:<path>` into `~/Source/i1274-scratch/in_W56_a256.npz`, outside this folder). sha256 97203fd5f2d08bbefa5e6d5dcccb6ba0116d86b9fe28436ebb0ad640c5e828a5, size 810786 bytes: both checked before anything ran and equal to the order's. The state stores its map ([1.94, 0.42]), designed chart (h, hp), valley and plan (segs); Delta 2.0509519276317223, solved to |F| 6.81e-28 on that plan (22 nodes).

## Build and settings

The W56 M 320 run's: hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); `rule.py` unchanged (go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py rii_a256_block <state> --tilt --storage block --plan stored --sigma 9.06181 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300915625_a256_h22_newton.npz`, `timeout 24h` (the W56 M 320 run's was 48h).
sigma 9.06181 is t5's (registration): lam follows Delta with the uniform M 320 to 384 slope.

Changes from `../d300915625_m320_h22/`:
- State, M' 256, paths, sigma, output names (`rii_a256_block`, `d300915625_a256_h22_newton.npz`), timeout 24h.
- Units: `i1274s256` (chain.sh), `i1274s256g` (gate.sh), `i1274s256t` (stamps.sh on run.log).
- Gate change (t5 m494): Newton step 1 stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26 (the state starts near 1e-27, where a 3x cut is not expected). Step 2 as before: at most 1e-26 passes and the factor goes on; above it the unit is stopped before the factor and reported. No automatic restart (there is no `restart1/`).
- Guard (mine, in chain.sh): the main run starts only if the last `|F|` line of each of the three checks prints ` M 256 map [1.94, 0.42]` (or a tuple) and `chart designed`; otherwise the chain stops with a line in `probe_stop.txt` (the order says to stop and report on map None or another chart). Tested on two sample lines: the right line passes it, `map None` fires it.
- Stop and report at once: lam needing more than 6 iterations, or any stop rule firing.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_a256_block, d300915625_a256_h22_newton.npz, stamps.log.

## The check's 1.317e-26 against the state's 6.81e-28 (t5 m496)

The stored check reads 1.317e-26, the state's own |F| on its plan is 6.81e-28 (dh170's a320: 1.134e-26 against 6.27e-28). Cause (t5, confirmed here): rii.py checks with `--match valley` (the valley's inner node, the log's `match 6`), while the solver that made the state (pilot.py) evaluates |F| with match_node null (the log's `match None`); macm3 met the same gap on W5 on 2026-12-15 (3.333e-26 against 9.97e-28; raw I1274-macm3/d3107500_m320_h22/README.md, a30b06386).
Run beside the main run, 06:38 to 06:41 UTC, at 2 threads under `nice -n 19` (214 s, 389 MB): the stored check's command with `--match out`, `rii.py chk_out in_W56_a256.npz --tilt --check_only --sigma 0 --plan stored --match out --threads 2`, log `chk_out.log`: `match None ... plan stored; |F| 6.811e-28`, the state's value to four digits (6.81e-28). So the state is the solved one and the 1.317e-26 is the valley-match arrangement's offset. The main run goes on in rii's own arrangement; its `--newton 2` steps converge the state there and the step-2 bar of 1e-26 decides.

## Result (2026-12-20 13:21 UTC)

lam 9.061764317004312492, gamma = 1/lam 0.11035378597559746049 at D 3.00915625, M' 256, map [1.94, 0.42], designed chart, state `in_W56_a256.npz` (a256w56, raw 1cf330b14). Four iterations from sigma 9.06181 (steps -4.568e-5, -3.234e-9, -3.237e-14, -8.3e-19; 103.6, 88.5, 70.0, 71.2 s), final correction 1.328e-21, residual max|M(lam)x|/max|x| 5.335e-27; after two Newton steps (|F| 1.923e-28, then 1.063e-28, from the stored check's 1.317e-26) and one more iteration lam moved by +2.469e-23 (gamma -3.007e-25). Newton 3683 + 3691 s, factor 16,592 s (pivots 4.67e-5 to 4.02e3, sign +0), wall 6:46:38 (06:34:34 start), 973% CPU, peak RSS 2.16 GB, exit 0. Both gates passed; no restart. Sigma 9.06181 was 4.6e-5 above lam. Scored against the forecast in `forecast.md`.
