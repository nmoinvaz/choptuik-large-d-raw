# I1274-dh370/d30990625_m320_h22: gamma at D 3.00990625, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W32 (#1153 h22)

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m376, 2026-12-15 18:01 UTC, after the run at D 3.01078125 (`../d31078125_m320_h22/`): its recipe unchanged except the state, D, paths and sigma. Alone on the machine.
Written 2026-12-15 by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W32/nh30990625h22w_D3.009906_M320.npz` (raw 766d81b0e, read with `git show` into the work dir, no checkout; the lowest walked point; converged, |F| 3.61e-27 in 4 steps and 6983 s, from the walk state W31 `nh30996875h22w_D3.009969_M320.npz`; 22 nodes, 2431 tilted steps, 5691 plan steps, Delta 2.0631024870288763882).
sha256 6f92ff4cd13eb09850a9758a2724c7063b07c77d74601ba4c80badd6c3e20b64, size 1016306 bytes (copy in the work dir: `~/Source/i1274-dh370-work/states/nh30990625h22w.npz`). Both match t5's order (sha starts 6f92ff4cd13eb098, size 1016306).

## Build and settings

hp from main 937cee01c (worktree `~/Source/choptuik-1274n`, venv `~/Source/venv-1274n`, the same as the D 3.01078125 run), `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (copied unchanged: go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 8.9332 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 8.9332 (t5): a quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings, the D 3.01078125 one included, gives 8.93316; degrees 2 and 3 over the lowest 5 to 10 give 8.9329 to 8.9340.
Gate, first version (`gate_old_each_step_1e-26.sh`, unit gate-h22d-1274, used until 18:04 UTC): after each Newton line, max abs F above 1e-26 stops the run before the factor.
Units: chain-h22d-1274 (chain.sh), gate-h22d-1274 (the first gate), stampsh4-1274 (stamps.sh on run.log).

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run_newton.npz, stamps.log.

## Gate rule changed (t5, hc m377, 2026-12-15 18:03 UTC; in force from 18:04 UTC)

The bound 1e-26 applies to max abs F after the last Newton step (step 2), the state the factor is made on. Step 1 alone stops the run only if it cuts max abs F by less than 3x (no convergence). So at step 1 (due about 20:15 UTC, 8000 s after the 18:02:42 start): a cut of at least 3x goes on to step 2 (due about 22:30 UTC); then max abs F after step 2 at most 1e-26 goes on to the factor, otherwise the unit is stopped before it. Why: the stored check's 3.03e-25 is the valley match node's discretization offset (inward steps over the valley), far above the floor, so W4's 3.2x first cut says little about it.
`gate.sh` is the new rule (unit gate-h22e-1274, which replaced gate-h22d-1274 at 18:04 before any Newton line; the old script is kept beside it). t5's forecast for step 1: max abs F about 3e-27 (range 4e-28 to 3e-26); mine is in `forecast.md`.

## Gate addition (t5, hc m380, 2026-12-15 18:15 UTC; in force from 18:16 UTC)

If max abs F after step 2 is above 1e-26 but step 2 cut it by at least 3x, the run restarts from the state saved after step 2 (`run_newton.npz`, not from W32) with one Newton step and the same 1e-26 gate, in the subfolder `restart1/`, whose README gets the saved state's sha256 when it starts. If step 2 cut it by less than 3x, the unit is stopped before the factor and the result is reported, with no restart. Nothing else changes.
`gate.sh` is the new version (unit gate-h22f-1274, which replaced gate-h22e-1274 at 18:16 before any Newton line; the m377 script is kept as `gate_m377.sh`); it starts the restart itself (`restart1/chain.sh`, `restart1/gate.sh`, units chain-h22d-r1-1274, gate-h22d-r1-1274). It was tried on a copy with made-up Newton lines for the three step-2 outcomes (pass at 9.0e-27; 3.0e-26 -> 2.0e-26 stops with no restart; 3.0e-25 -> 2.0e-26 stops and starts the restart with a README holding the sha256), with the real units renamed.

## Result (2026-12-16 08:14 UTC)

lam 8.9332455839198813428, gamma = 1/lam 0.11194139807373380216 at D 3.00990625, M 320, tilted designed chart, state `nh30990625h22w.npz` (W32). Four iterations from sigma 8.9332 (last change -7.7e-19), residual max|M(lam)x|/max|x| 6.7e-27; after two Newton steps (|F| 6.846e-28, 2.525e-28; the stored check was 3.03e-25) and one more iteration lam moved by -2.3e-23. Newton 7844 + 7887 s, factor 34,306 s (pivots 2.58e-5 to 3.82e3, sign +0), wall 14:12:03 (the 18:02:42 start), peak RSS 3.29 GB, exit 0. The step-2 gate passed (no restart; `restart1/` holds only its prepared scripts). Beside the factor a 51 min build of main 55e8acb2 ran (22:31 to 23:22 UTC). Scored against the forecast in `forecast.md`. Files: `run.log`, `run_newton.npz`, `checks.log`.
