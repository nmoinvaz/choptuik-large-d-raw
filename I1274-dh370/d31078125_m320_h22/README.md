# d31078125_m320_h22: gamma at D 3.01078125, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W4 (#1153)

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc 2026-12-15 after the h22 run at D 3.010875 (`../d3108750_m320_h22/`): its recipe unchanged except the state, D, paths and sigma. Runs after the #1286 benchmark (`../../I1286-dh370/`), alone on the machine.
Written 2026-12-15 by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W4/nh31078125h22w_D3.010781_M320.npz` (raw 22d4b97fc; converged, |F| 2.46e-28, 5 calls, 12433 s; 22 nodes, 2431 tilted steps, Delta 2.0769074867735222).
sha256 ca4d734ce8a4c50cb0970ecf631ea8aea05d33f7ba2131dec6ddda4b9bfe00ec (copy in the work dir: `~/Source/i1274-dh370-work/states/nh31078125h22w.npz`).

## Build and settings

hp from main 937cee01c (worktree `~/Source/choptuik-1274n`, venv `~/Source/venv-1274n`, the same as the D 3.010875 run), `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (copied unchanged: go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.7936 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.7936: lambda 8.7793134 at D 3.010875 plus 3 steps of 4.76e-3 (t5): the rise from 3.01090625 to 3.010875.
Gate (gate.sh, a second unit): after each Newton line, max abs F above 1e-26 stops the run before the factor.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run_newton.npz, stamps.log.

## Stopped (2026-12-15 03:15 UTC)

By t5's order (hc, to run two x86 benchmarks first), the main run was stopped at 03:15 UTC in Newton step 1, 6 minutes after it started (no Newton line had printed; the units chain-h22b-1274, gate-h22b-1274 and stampsh2-1274 were stopped with `systemctl --user stop`). The checks above stand (plain 1.404e-27, stored 1.415e-27, control 2.314e-4, rule: go).
The run is restarted from its start with the same chain.sh; the restart time is written below when it happens.

## Restarted (2026-12-15 03:51:18 UTC)

chain.sh unchanged, from its start, as units chain-h22c-1274, gate-h22c-1274 (gate2.sh: gate.sh with the new unit name) and stampsh3-1274. The first attempt's logs are in `stopped1/`.

## Result (2026-12-15 17:58 UTC)

lam 8.7936777410570165105, gamma = 1/lam 0.11371806307286831844 at D 3.01078125, M 320, tilted designed chart, state `nh31078125h22w.npz`. Four iterations from sigma 8.7936 (last change -6.1e-18), residual max|M(lam)x|/max|x| 9.5e-26; after two Newton steps (|F| 4.38e-28, 2.08e-27) and one more iteration lam moved by -3.0e-22. Factor 33,755 s, wall 14:05:51 (the restart's), peak RSS 3.26 GB, exit 0. Scored against the forecast in `forecast.md`. Files: `run.log`, `run_newton.npz`, `checks.log`.
