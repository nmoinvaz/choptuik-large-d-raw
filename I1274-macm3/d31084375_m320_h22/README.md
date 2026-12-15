# d31084375_m320_h22: gamma at D 3.01084375, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W2

Machine macm3 (MacBook Air M3, 8 cores, 24 GB; 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc about 14:15 UTC on 2026-12-14, to start when the #1153 re-solve of D 3.0115 (`../../I1153-macm3/h22re/b/`) has ended and been pushed. The recipe is mm5's `../../I1274-mm5/d31090625_m320_h22/` (chain.sh, rule.py, README). dh370 runs the same at D 3.010875 (`I1274-dh370/d3108750_m320_h22`).
Written 2026-12-14 14:20 UTC, before any check line. `forecast.md` was written at the same time.

## Input

`I1153-mm5/frontier/h22/W2/nh31084375h22w_D3.010844_M320.npz` (raw commit f90177389; copied to `scratch-1274/inputs/`, not into this folder). W2 of #1153 h22: the 22-node walk state, converged at call 5, |F| 7.29e-28, 10,912 s.

- sha256 819df5652ceec142fbb45be9afed96592cc9317d4d936620db8d3c4fb0813346 (1016562 bytes; the copy and `git show f90177389:...` agree)
- D 3.01084375, M 320, 22 nodes, 2431 tilted steps (the plan the state was solved on; the pilot printed "the converged state's own plan: 1695 tilted steps, 2431 used").
- Delta 2.0778791807918627200906899693415019601250349757362.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-1274` (8259d1c4), venv-1274, `nice -n 10`, `caffeinate -is`, 6 threads. mm5 ran it from main 449a5924: `git diff 8259d1c4 449a5924 -- hp/i1274/rii.py` is empty, so the file is the same. No code changed.
Main run: `rii.py rii_m320_block <state> --tilt --storage block --plan stored --sigma 8.7838 --threads 6 --tol 1e-15 --max_it 16 --newton 2 --compare --save nh31084375h22w_D3.010844_M320_newton.npz`.
sigma 8.7838 is t5's: lambda is 8.77455 at D 3.01090625 and rises about 4.8e-3 per 3.125e-5 step down in D.

## Checks and the stop rule

`chain.sh` runs three checks (`--tilt --check_only --sigma 0`, 6 threads): `plain` (own plan, information only), `stored` (`--plan stored`) and `control` (`--mutate=chart --plan stored`), then applies `rule.py` (copied unchanged from mm5's folder, cmp identical): go when stored is at most 1e-14 and control is above 1e-10; otherwise it logs "stop" in `probe_stop.txt` and does not start the main run. `rule_test.log` runs it on three made-up check logs (go; a control of 1e-12; a stored of 1e-9): go, stop, stop.
Second gate (t5: "a Newton step ending above 1e-26 stops before the factor"): `chain.sh` polls the main log every 60 s with `newton_gate.py` and kills the run when a Newton step ends above 1e-26 (read literally: any step, not only the second). `newton_gate_test.log` runs it on three made-up logs (two steps at 1.7e-28 and 5.5e-28: ok; a step at 2.5e-26: stop; no step yet: ok).
If `rii.py` refuses the 22-node state, the chain stops there and I ask t5 before any code change.

## Report

At the end of the checks and at the end of the run, with the factor's time against my D 3.0109375 gamma run (`../d3109375_m320/`: factor 38,000 s at 8 threads, 5239 steps, Newton steps 5,118 and 5,296 s, 49,608 s in all).

## Result (2026-12-15 06:56 UTC; run ended 2026-12-15 06:53:53 UTC, rc 0; numbers from `score.py`)

- lam 8.7840894957476814777, gamma = 1/lam 0.11384219166757047048 at D 3.01084375, M 320, 22 nodes.
- max abs M(lam)x / max abs x 6.790e-23; 4 steps to tol 1e-15 (corrections 1.079e-04, 2.298e-10, 1.594e-14, 2.958e-18).
- Checks: plain 7.291e-28, stored 7.291e-28, control 2.325e-04; rule go. Newton: 7.291e-28 -> 2.250e-28 (dDelta +1.621e-31, 5392 s) -> 1.216e-27 (dDelta +7.594e-32, 5501 s); the gate passed.
- Factor 43,597 s (pivots 2.876e-05 to 1.291e+03) against 38,000 s in `../d3109375_m320/` (8 threads, 5239 steps): 1.147 times. Iterations 309.5, 260.5, 207.3, 204.3 s; residual check 52 s; compare step 211 s; wall 55,761 s; peak resident 3.396 GB.
- Compare (rerun of the iteration at the state before the Newton steps): lam(after) - lam(before) -2.141e-19, gamma +2.775e-21. This is the shift the two Newton steps cause in the run's own lam, not an error bar on gamma.
- Scored forecast: `forecast.md`. Files: `rii_m320_block` (JSON rows), `rii_m320_block.log`, `nh31084375h22w_D3.010844_M320_newton.npz` (the state after the Newton steps), `score.py`.
