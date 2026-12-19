# I1274-dh170/d300915625_m384_h22: gamma at D 3.00915625 on W56's M 384 state (B384 state 5), 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m488, 18 Dec 2026: gamma at D 3.00915625 on W56's M 384 state, 22 nodes. Purpose: the M error of W56's M 320 reading (F702, lam 9.0615961895821004221 from dh370, gamma 0.1103558334622851535638584); the walk's gamma rows have no error column yet, and this is the first M 384 reading near the wall.
The recipe is `../d30094375_m320_h22/`'s unchanged (checks, `rule.py` and its thresholds, `watch_newton.sh` and its stop rules, `--newton 2 --compare`, block storage, stored plan, venv-m937, `nice -n 10`, 4 threads) except the state, D, M, paths, sigma 9.06159 (the M 320 lam, to 6.8e-7 relative), output names `rii_m384_block` and `d300915625_m384_h22_newton.npz`, and `timeout 72h`. Nothing else runs on dh170.

## Input

`I1274-mac/m384_w56/w56_m384_s5.npz` at raw 09ec760bf (extracted by `git show 09ec760bf:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W56_m384_s5.npz`).

- sha256 95fb1a78da85adbd633a447a27ddd5d476c8a6f5ad0950ab56317da1f03f9a08, 1158954 bytes: both equal the order's, checked 06:20 UTC 18 Dec before anything ran.
- B384's state 5 (state 4 plus the full Newton step; max abs F 2.18e-17 by state5.py on dh610), D 3.00915625, M 384, 22 nodes, tilted chart (A 0.00145, kappa 5.5), state 4's chart and plan (meta segs, h, hp, design are stored).
- Delta 2.0509531383259622340837216403737676373740926868113.
- The Mac's build gave |F| 2.794e-17 on the stored plan (`I1274-mac/m384_w56/chk_stored.log`).

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 72h`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py` (go: stored at most 1e-14, control above 1e-10). Main run: `--tilt --storage block --plan stored --sigma 9.06159
--threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300915625_m384_h22_newton.npz`.
Report: at the Newton gate and at the end.

## Change of the stop rule (2026-12-18 06:22 UTC)

The first watcher (`watch_newton.sh`, bar 1e-26 on every Newton line, unit `i1274w56w`) was started with the chain at 06:21:40 UTC. I flagged to t5 (hc, 06:22) that the start |F| of 2.8e-17 makes step 1 end near 1e-22, so it would stop the run after step 1. t5's answer, hc m489 (from nathans-macbook-air-m5-3/t5), verbatim:

> good catch, yes. Restart the watcher with dh370's W56 rule (raw I1274-dh370/d300915625_m320_h22/gate.sh): step 1 stops the unit only if it cuts max abs F by less than 3x. Step 2 passes if max abs F after it is at most 1e-26, and the factor goes on. Above 1e-26 after step 2: stop the unit before the factor and report; I decide a restart from the saved state. The AGENTS.md floor rule still applies. Record the change and this message in the README before the restart. Keep the chain running.

Done: `gate.sh` (this folder; dh370's script with this unit, log and paths, and no automatic restart) replaces `watch_newton.sh`; the unit `i1274w56w` is stopped and `gate.sh` runs as `i1274w56g`. The chain unit `i1274w56` is untouched. `watch_newton.sh` stays in the folder as the first rule.

## Result (2026-12-19 20:21 UTC)

lam 9.0617763362642870333, gamma 0.11035363960574748884 (D 3.00915625, M 384, 22 nodes, sigma 9.06159, 4 threads, 4 iterations, correction 3.722e-19, residual 6.580e-24, wall 136,634 s (37 h 57 min 14 s), cpu 392%, peak 4.438 GB, exit 0).
lam(after Newton) - lam(before) -2.241e-18 (gamma +2.729e-20). Newton: |F| 2.794e-17 to 4.162e-26 to 1.387e-27, 19,160 and 19,346 s. Factor 95,718 s, pivots 2.46e-5 to 9.01e3.
Against the M 320 reading of F702 (W56, dh370: lam 9.0615961895821004221, gamma 0.1103558334622851535638584): lam +1.801e-4 (+1.988e-5 relative), gamma -2.194e-6 (-1.988e-5 relative). Sigma 9.06159 was 2.06e-5 relative below the M 384 lam, so the first step moved lam by +1.864e-4.
The state `d300915625_m384_h22_newton.npz` is kept here. Forecast scored in forecast.md.
