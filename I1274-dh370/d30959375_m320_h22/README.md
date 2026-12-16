# I1274-dh370/d30959375_m320_h22: gamma at D 3.00959375 on the walk state W42, M 320, 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m398, 2026-12-16 ~08:20 UTC, after the run at D 3.00990625 (`../d30990625_m320_h22/`, taken into main as bb33685b, finding F649): its recipe unchanged (checks, `rule.py`, the gate with m380's restart branch, `--newton 2 --compare`, block storage, stored plan, 10 threads, `nice -n 10`, `timeout 48h`) except the state, D, paths, sigma and the build. Alone on the machine.
Written 2026-12-16 by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W42/nh30959375h22w_D3.009594_M320.npz` (raw ea172d8cb, which 0acfeafe4 contains; read with `git show origin/main:<path>` into the work dir, no checkout of the live clone). Converged, |F| 7.811e-28 in 4 steps and 8475 s (2.88 GB), from the walk state W41's `nh30965625h22w_D3.009656_M320.npz`; 22 nodes, 2431 tilted steps, an own plan of 2473 steps, Delta 2.0580788226566817368.
sha256 e7658ae4b6333539efbe0fb9d42486a5ea157a06fb0b1984727c3728d51fe65d, size 1016306 bytes (copy in the work dir: `~/Source/i1274-dh370-work/states/nh30959375h22w.npz`). Both match t5's order (sha starts e7658ae4b6333539, size 1016306).

## Build and settings

hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, the m381 build: multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1, low-memory recipe, banner `hpkernel avx2 multidouble avx2`), not venv-1274n (main 937cee01c) as the earlier runs. `HP_FFT_DMAT` unset. `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (copied unchanged: go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.98567 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.98567 (t5): a quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings (la.polyfit), now with 3.00990625 the lowest; degrees 2 and 3 over the lowest 5 to 10 give 8.98566 to 8.98571. The same fit without the new row predicted 8.93324 for D 3.00990625, which read 8.93325. (My check: a quadratic through the three lowest readings, D 3.010875, 3.01078125 and 3.00990625, gives 8.98567.)
Gate (`gate.sh`, t5's m377 rule with the m380 restart branch, as in `../d30990625_m320_h22/`): step 1 stops the run only if it cuts max abs F by less than 3x; after step 2, max abs F at most 1e-26 goes on to the factor; above 1e-26 the unit is stopped before it, and if step 2 cut by at least 3x the run restarts from `run_newton.npz` in `restart1/` (one Newton step, the same gate, README with the saved state's sha256), otherwise it ends there with no restart.
Units: chain-h22e-1274 (chain.sh), gate-h22g-1274 (gate.sh), stampsh5-1274 (stamps.sh on run.log).

Timing note (t5): main's newer kernel was about 19% slower than an older one on mm5's tilted walk under two-lane load (NEON); this is the first x86 timing of 55e8acb2 on a tilted state. The two Newton steps' seconds are written beside the D 3.00990625 run's 7,844 and 7,887 s (main 937cee01c, same machine, alone, 10 threads) in `forecast.md`.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run_newton.npz, stamps.log, restart1/ (prepared scripts).

## Result (2026-12-16 22:48 UTC)

lam 8.9856775638830455518, gamma = 1/lam 0.1112882131470409449 at D 3.00959375, M 320, tilted designed chart, state `nh30959375h22w.npz` (W42). Three iterations from sigma 8.98567 (steps +7.564e-6, -9.225e-11, +1.427e-16; 437, 364, 297 s; another job's two processes ran beside them), residual max|M(lam)x|/max|x| 2.927e-25; after two Newton steps (|F| 2.136e-28, then 1.898e-27 from the stored check's 3.227e-25) and one more iteration lam moved by +6.0e-22. Newton 7889 + 7891 s, factor 34,659 s (pivots 2.41e-5 to 4.05e3, sign +0), wall 14:25:31 (the 08:22:13 start), peak RSS 3.32 GB, exit 0. The step-2 gate passed (no restart; `restart1/` holds only its prepared scripts). Main 55e8acb2 on x86 AVX2 took the same time per Newton step (1.386 s per plan step) as main 937cee01c at D 3.00990625 (1.378), alone on the machine. Scored against the forecast in `forecast.md`.
