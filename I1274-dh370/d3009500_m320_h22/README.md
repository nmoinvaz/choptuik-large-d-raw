# I1274-dh370/d3009500_m320_h22: gamma at D 3.0095 on the walk state W45, M 320, 22 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b).
Order: t5 (nathans-macbook-air-m5-3/t5), hc m415, 2026-12-16 ~22:25 UTC, after the run at D 3.00959375 (`../d30959375_m320_h22/`): its recipe unchanged (checks, `rule.py`, the gate with the restart branch, `--newton 2 --compare`, block storage, stored plan, 10 threads, `nice -n 10`, `timeout 48h`, venv-55e8acb2) except the state, D, paths and sigma.
Written 2026-12-16 by t2b, before any check line; `forecast.md` the same.

## Input

`I1153-mm5/frontier/h22/W45/nh3095h22w_D3.0095_M320.npz` (raw a44acf558, in main's history; read with `git show origin/main:<path>` into the work dir, no checkout of the live clone). Converged, |F| 1.947e-27 in 4 steps and 7015 s (2.81 GB), from the walk state W44's `nh3095625h22w_D3.009562_M320.npz`; 22 nodes, 2431 tilted steps, an own plan of 2531 steps, Delta 2.0565619170041004984.
sha256 45874e925e61a50967817a15bebc636f788aec006fc001a9b56f93ed078925ad, size 1016286 bytes (copy in the work dir: `~/Source/i1274-dh370-work/states/nh3095h22w.npz`). Both match t5's order (sha starts 45874e925e61a509, size 1016286).

## Build and settings

hp from main 55e8acb2 (worktree `~/Source/choptuik-55e8`, venv `~/Source/venv-55e8acb2`, banner `hpkernel avx2 multidouble avx2`), `HP_FFT_DMAT` unset, `nice -n 10`, `timeout 48h` on the main run, 10 threads.
Checks (`--tilt --check_only --sigma 0 --threads 10`): `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`); then `rule.py` (copied unchanged: go when stored is at most 1e-14 and control above 1e-10; plain is information).
Main run: `rii.py run <state> --tilt --storage block --plan stored --sigma 9.00169 --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save run_newton.npz`.
sigma 9.00169 (t5): the quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings (la.polyfit), the lowest at D 3.00965625; degrees 2 and 3 over the lowest 5 to 10 agree to 1e-5. t5's fit does not have my D 3.00959375 reading (lam 8.9856775638830455518). A quadratic through my own rows with it gives 9.001692 for D 3.0095 (the lowest 3 rows D 3.01078125, 3.00990625, 3.00959375: 9.0016921; all 4 rows from D 3.010875: 9.0016920; a cubic through the 4: 9.0016926), so 9.00169 sits 2e-6 (2e-7 relative) from what a fit with the new row gives; I do not have t5's 6-row set, so this is my fit over four rows, not a refit of t5's.
Gate (`gate.sh`, t5's m377 rule with the m380 restart branch, as in `../d30959375_m320_h22/`): step 1 stops the run only if it cuts max abs F by less than 3x; after step 2, max abs F at most 1e-26 goes on to the factor; above 1e-26 the unit is stopped before it, and if step 2 cut by at least 3x the run restarts from `run_newton.npz` in `restart1/` (one Newton step, the same gate, README with the saved state's sha256), otherwise it ends there with no restart.
Units: chain-h22f-1274 (chain.sh), gate-h22h-1274 (gate.sh), stampsh6-1274 (stamps.sh on run.log).

Files: forecast.md, chain.sh, gate.sh, rule.py, checks.log, chk_*.log, probe_stop.txt, run.log (with /usr/bin/time -v), run_newton.npz, stamps.log, restart1/ (prepared scripts).

## Result (2026-12-17 12:58 UTC)

lam 9.0016927127268573684, gamma = 1/lam 0.11109021735280639482 at D 3.0095, M 320, tilted designed chart, state `nh3095h22w.npz` (W45). Three iterations from sigma 9.00169 (steps +2.713e-6, -1.176e-11, +6.6e-18; 226, 177, 175 s), residual max|M(lam)x|/max|x| 5.797e-27; after two Newton steps (|F| 3.677e-28, then 1.508e-27, from the stored check's 7.655e-24) and one more iteration lam moved by +1.0e-23. Newton 8085 + 7940 s (another job's two processes ran beside the first), factor 33,958 s (pivots 2.36e-5 to 6.21e3, sign +0), wall 14:06:56 (the 22:49:18 start), peak RSS 3.30 GB, exit 0. The step-2 gate passed (no restart; `restart1/` holds only its prepared scripts). Sigma 9.00169 was 2.7e-6 below lam; my quadratic through my own rows with the D 3.00959375 reading gave 9.0016921 (7e-7 below lam); t5 sigma 9.00169 and my four-row fits both sit within 3e-6 of it. Scored against the forecast in `forecast.md`.
