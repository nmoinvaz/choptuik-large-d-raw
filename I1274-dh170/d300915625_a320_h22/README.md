# I1274-dh170/d300915625_a320_h22: gamma at D 3.00915625 on W56's stretched-grid state at M' 320 (#1302 stage 2 A320), 22 nodes

Machine: dh170 (i7-7700, 4 cores / 8 threads, 32 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc m493, 20 Dec 2026, registered with forecasts and gate in #1274 comment 7881942508: gamma at D 3.00915625 (W56) on #1302's stretched-grid state at M' 320, 22 nodes. Purpose: gamma on a Delta whose M error is about 3e-11 (F734), against 7.6e-6 for the uniform M 320 state that `../d300915625_m384_h22/` measured against (F716, F749). dh370 runs the same state at M' 256 at the same time (`I1274-dh370/d300915625_a256_h22`) for this row's err.
The recipe is `../d300915625_m384_h22/`'s unchanged (checks plain, stored and control; `rule.py` and its thresholds; `gate.sh`; `--newton 2 --compare`; block storage; stored plan; worktree choptuik-m937 with venv-m937; `nice -n 10`; 4 threads) except the state, M' 320, the paths, sigma 9.06181, output names `rii_a320_block` and `d300915625_a320_h22_newton.npz`, `timeout 48h`, units `i1274s320` (run) and `i1274s320g` (gate), and the one change to `gate.sh` below. Another session of t5's runs short perf benchmarks on dh170 (user units such as cbw-kaby.service) and may freeze my unit for one; it tells t5 first. I leave them alone and report a gap in my logs.

## Change of the gate (t5, hc m493)

Step 1 of `gate.sh` stops the unit only if it cuts max abs F by less than 3x AND max abs F after it is above 1e-26 (m489's rule stopped on the cut alone). Step 2 is as before: at most 1e-26 passes and the factor goes on; above it the unit stops before the factor, no restart, and I report to t5. Reason (registration comment): these states start near 1e-27, where a 3x cut is not expected. `gate.sh` here is the m384 folder's with that change, tested on fake logs before the launch: no cut and at most 1e-26 goes on; no cut and above 1e-26 stops; step 2 above 1e-26 stops; a cut under 3x above 1e-26 stops. The AGENTS.md floor rule still applies.

## Input

`I1302-dh610/stage2/a320w56_D3.009156_M320.npz` at raw 1cf330b14 (extracted by `git show 1cf330b14:` after a fetch; kept out of this folder as `~/Source/i1274-scratch/in_W56_a320.npz`).

- sha256 69f381d664fd7884fd65ede9c76d9b7d1ef2b4b42635f9b262682f2476ad1928, 997070 bytes: both equal the order's, checked 06:34 UTC 20 Dec before anything ran.
- D 3.00915625, M' 320, map [1.94, 0.42] (`map_planned` true), designed tilted chart (A 0.00145, kappa 5.5; h, hp stored), valley [0.005, 0.02], 22 nodes, 5639 steps in the stored plan (21 segments), solved to |F| 6.27e-28 on that plan (t5).
- Delta 2.0509519258698727.
- The check lines must print `map [1.94, 0.42]` and `chart designed`; with map None or another chart I stop and report.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-m937` (main 937cee01c), venv `venv-m937`, `nice -n 10`, `timeout 48h`, 4 threads.
Checks, each `--tilt --check_only --sigma 0`: `plain`, `stored` (`--plan stored`), `control` (`--mutate=chart --plan stored`), then `rule.py` (go: stored at most 1e-14, control above 1e-10). Main run: `--tilt --storage block --plan stored --sigma 9.06181
--threads 4 --tol 1e-15 --max_it 16 --newton 2 --compare --save d300915625_a320_h22_newton.npz`.
Report: at the Newton gate and at the end.
