# d3108750_m320_h22: gamma at D 3.010875, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W1 (#1153)

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc 2026-12-14, after 12:16 UTC: the recipe of `I1274-mm5/d31090625_m320_h22/` (README, chain.sh, rule.py read in raw; rule.py copied unchanged) at the new lowest D.
Written 2026-12-14 12:17 UTC by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W/nh3108750h22w_D3.010875_M320.npz` (raw cac06d7808; converged, |F| 6.98e-29, 5 steps; 22 nodes, 2431 tilted steps, 5691 steps in all, Delta 2.0783643226246705).
sha256 e4d61f5873d4a48de557f67a570a1bfcfeed1eec2d7725dd5e2f4932c898447b (copy in the work dir: `~/Source/i1274-dh370-work/states/nh3108750h22w.npz`).

## Build and settings

hp from main 937cee01c (worktree `~/Source/choptuik-1274n`, venv `~/Source/venv-1274n`, built 11:58-12:16 UTC, multishoot 10.1.0; its build ended before the first check), `nice -n 10`, `timeout 48h` on the main run, 10 threads as ordered on a 12-thread machine.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (go: stored at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.7790 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.7790: lambda at 3.01090625 is 8.77455 and rises about 4.8e-3 per 3.125e-5 step down in D (t5), so lambda here is near 8.77935.
Gate (gate.sh, a second unit): after each Newton line, max abs F above 1e-26 stops the run before the factor.

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run.jsonl, run_newton.npz, stamps.log.

## Result (2026-12-15 02:26:54 UTC, exit 0, 14:07:43 wall, 3.36 GB peak)

lam 8.7793134215501820085, gamma 0.11390412347568608356 at D 3.010875, M 320 (tilted designed chart, 22 nodes).
Newton: |F| 6.981e-29 -> 1.633e-27 -> 6.654e-29, dDelta -4.743e-32 and +4.609e-31. Pivots of M(sigma) 2.89e-5..1.18e3. Residual 1.009e-22.
lam(after Newton) minus lam(before): -3.176e-19. Scored forecast in `forecast.md`.
