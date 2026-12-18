# I1274-dh370/d300915625_m320_h22: gamma at D 3.00915625 on the walk state W56, M 320, 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc 2026-12-17 ~13:20 UTC (clock of the machine's `date -u`), after the run at D 3.0095 (`../d3009500_m320_h22/`): its recipe unchanged (checks, `rule.py`, the gate with the restart branch, `--newton 2 --compare`, block storage, stored plan, 10 threads, `nice -n 10`, `timeout 48h`, venv-55e8acb2) except the state, D, paths and sigma, and the main run's output prefix, now `rii_m320_block` (the previous folder's was `run`).
The point lies in the gap between W47 (D 3.0094375, dh170) and W66r (D 3.00884375, mm5), both running.
Written 2026-12-17 by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W56/nh30915625h22w_D3.009156_M320.npz` (raw 498ee1c62, in main's history; read with `git show origin/main:<path>` into the work dir, no checkout of the live clone). Converged, |F| 8.94e-27 in 6 steps and 10,416 s (2.92 GB), from the walk state W54's `nh30921875h22w_D3.009219_M320.npz`; 22 nodes, 2839 tilted steps, an own plan of 3050 steps, Delta 2.0509607420347057975601610797382392635814362787138.
sha256 9f89997b149651f8df8cefa83634053b88de18655c3d93f5ccd6c1f10e73d54f (read from the work dir copy `~/Source/i1274-dh370-work/states/nh30915625h22w.npz`), size 1052070 bytes. Both match t5's order (sha starts 9f89997b149651f8, size 1052070). The walk's point check on it (stored plan) reads |F| 8.937e-27.

## Build and settings

hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (copied unchanged: go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py rii_m320_block <state> --tilt --storage block --plan stored --sigma 9.06159 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 9.06159 (t5): the quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings (hp's walk readings from W43's D 3.0095625 up, with my W45); degrees 2 and 3 over the lowest 5 to 10 give 9.06159 to 9.06160. My own check, over my six rows plus dh170's D 3.0095625 (D 3.0095, 3.0095625, 3.00959375, 3.00990625, 3.01078125, 3.010875; numpy, `la.polyfit` in ln(D-3), ln lam), at D 3.00915625: degree 2 over the lowest 4, 5, 6: 9.061593, 9.061588, 9.061588; degree 3: 9.061596, 9.061594, 9.061593. All within 1e-5 of 9.06159.
Gate (`gate.sh`, t5's m377 rule with the m380 restart branch, as in `../d3009500_m320_h22/`): step 1 stops the run only if it cuts max abs F by less than 3x; after step 2, max abs F at most 1e-26 goes on to the factor; above 1e-26 the unit is stopped before it, and if step 2 cut by at least 3x the run restarts from `run_newton.npz` in `restart1/` (one Newton step, the same gate, README with the saved state's sha256), otherwise it ends there with no restart.
Units: chain-h22g-1274 (chain.sh), gate-h22i-1274 (gate.sh), stampsh7-1274 (stamps.sh on run.log).

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), rii_m320_block, run_newton.npz, stamps.log, restart1/ (prepared scripts).

## Result (2026-12-18 04:47 UTC)

lam 9.0615961895821004221, gamma = 1/lam 0.11035583346228515356 at D 3.00915625, M 320, tilted designed chart, state `nh30915625h22w.npz` (W56). Three iterations from sigma 9.06159 (steps +6.190e-6, -5.925e-11, +8.0e-17; 258, 254, 201 s), residual max|M(lam)x|/max|x| 5.331e-25; after two Newton steps (|F| 1.043e-27, then 8.247e-28, from the stored check's 2.493e-24) and one more iteration lam moved by +2.800e-22. Newton 8617 + 8718 s, factor 36,559 s (pivots 2.14e-5 to 1.03e4, sign +0), wall 15:14:42 (13:31:56 start), peak RSS 3.26 GB, exit 0. The step-2 gate passed (no restart; `restart1/` holds only its prepared scripts). Sigma 9.06159 was 6.2e-6 below lam. Scored against the forecast in `forecast.md`.
