# d3107500_m320_h22: gamma at D 3.01075, M 320, by residual inverse iteration (rii.py) on mm5's 22-node walk state W5 (#1153)

Machine macm3 (MacBook Air M3, 8 cores, 24 GB; 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Order: t5 (nathans-macbook-air-m5-3/t5), hc about 09:50 UTC on 2026-12-15, the next point down after my D 3.01084375 (`../d31084375_m320_h22/`, in main as F630). The recipe is that folder's, unchanged: `chain.sh`, `rule.py`, `newton_gate.py`, `score.py`. dh610 runs D 3.0108125 and dh370 D 3.01078125 with the same recipe.
Written 2026-12-15 10:06 UTC, before any check line. `forecast.md` was written at the same time.

## Input

`I1153-mm5/frontier/h22/W5/nh31075h22w_D3.010750_M320.npz` (raw commit e946c08d5; extracted with `git show e946c08d5:<path>` to `scratch-1274/inputs/`, not into this folder). W5 of #1153 h22: the 22-node walk state, converged at call 5, |F| 9.97e-28, 10,136 s.

- sha256 e0420a6a41129d71fc35af7ae92b2ab6480449c1edbed5a108e4093c127965d7, 1016550 bytes (both checked against t5's values before the checks; the chain logs the sha256 again in `probe_stop.txt`).
- D 3.01075, M 320, 22 nodes, 2431 tilted steps (the plan the state was solved on; the pilot printed "the converged state's own plan: 1741 tilted steps, 2431 used").
- Delta 2.0764209328187837291032150787232991022696097912123.

## Tool and settings

`hp/i1274/rii.py` from the worktree `choptuik-1274` (8259d1c4), venv-1274, `nice -n 10`, `caffeinate -is`, 6 threads. No code changed.
Main run: `rii.py rii_m320_block <state> --tilt --storage block --plan stored --sigma 8.7984 --threads 6 --tol 1e-15 --max_it 16 --newton 2 --compare --save nh31075h22w_D3.010750_M320_newton.npz`, under `perl -e 'alarm 108000'` (t5's timeout of 30 h; my last wall was 55,761 s).
sigma 8.7984 is t5's: lambda 8.7840895 at D 3.01084375 plus 3 steps of 4.776e-3 (the rise from dh370's 8.7793134 at D 3.010875 to mine).

## Checks and the stop rule

`chain.sh` runs three checks (`--tilt --check_only --sigma 0`, 6 threads): `plain` (own plan, information only), `stored` (`--plan stored`) and `control` (`--mutate=chart --plan stored`), then applies `rule.py`: go when stored is at most 1e-14 and control above 1e-10. A failed check, or the control passing, stops before the main run.
Second gate: `chain.sh` polls the main log every 60 s with `newton_gate.py` and kills the run when any Newton step ends above 1e-26, before the factor. `rule_test.log` and `newton_gate_test.log` show both scripts on synthetic logs (go, stop, stop; ok, stop, ok).
If `rii.py` refuses the state, the chain stops there and I ask t5 before any code change.

The stored check against the pilot's max abs F (2026-12-15 10:18 UTC, from t5's hc, tested on t5's Mac with the venv-md9 build at 6 and 10 threads alike; I did not repeat it). The stored check gave 3.333e-26 (plain the same) where mm5's pilot reports 9.97e-28 for this npz. `rii.py` matches at the valley node (`--match valley`, "match 6" in the logs), while mm5's walk solver (`i1153/pilot.py`) uses the state's `match_node`, null. The same W5 state on `rii.py` with `--match out` gives 9.969e-28, mm5's value, and W4 gives 2.460e-28, its solver's value. With match 6, 17 rows of field 28 (rows 8968 to 8992) reach 1e-26 to 3.3e-26 at W5. At W2 the largest entry was the last row in both arrangements, so the two agreed. The thread count is not the cause. The state is converged in the walk solver's arrangement; the two Newton steps of the main run converge it in `rii.py`'s arrangement, as designed.

## Report

To t5 at the end of the checks, after each Newton step, and at the end: lam, gamma, residual, steps, the checks, the factor's time against my D 3.01084375 factor (43,597 s at 6 threads), and the raw commit.

## Result (2026-12-16 00:16 UTC; run ended 2026-12-16 00:13:35 UTC; numbers from `score.py` and the JSON rows)

- lam 8.798490035456653769022, gamma = 1/lam 0.1136558654917086146 at D 3.01075, M 320, 22 nodes (mm5's walk state W5).
- max abs M(lam)x / max abs x 1.982e-25; 4 steps to tol 1e-15 (corrections 3.306e-05, 2.188e-11, 4.840e-16, 2.811e-20); lam - sigma (8.7984) = 9.0035e-5.
- Checks: plain 3.333e-26, stored 3.333e-26, control 2.240e-04; rule go (the stored value is rii.py's valley-match arrangement, see above). Newton: 3.333e-26 -> 1.594e-28 (dDelta +2.222e-30, 4184 s) -> 4.610e-29 (dDelta +2.354e-31, 4386 s); the gate passed.
- Factor 40878.4 s (pivots 2.845e-05 to 1.374e+03) against 43,597 s at D 3.01084375 (`../d31084375_m320_h22/`, same plan, threads and machine): 0.938 times. Iterations 314.4, 261.5, 209.9, 213.8 s; residual check 50.7 s; compare step 210.0 s; wall 50729.33 s (14.09 h); peak resident 3.006 GB (footprint 3.377 GB).
- Against D 3.01084375: lam - lam(W2) = 0.01440053971 over three steps of 3.125e-5 in D (0.00480018 per step), gamma - gamma(W2) = -0.0001863261759.
- Compare (rerun of the iteration at the state before the Newton steps): lam(after) - lam(before) -6.280e-22, gamma +8.112e-24. This is the shift the two Newton steps cause in the run's own lam, not an error bar on gamma.
- The #1294 build (22:32:58 to 22:58:15 UTC on 12-15) shared the cores for 25 of the factor's 681 minutes (the factor process averaged 522% CPU in those samples, 587% over the whole run).
- `score.py` is the copy from `../d31084375_m320_h22/`; its last three lines (mm5 comparison at D 3.01090625, sigma 8.7838) and its "ratio to 38,000" are that run's and are not used here.
- Scored forecast: `forecast.md`. Files: `rii_m320_block` (JSON rows), `rii_m320_block.log`, `nh31075h22w_D3.010750_M320_newton.npz` (the state after the Newton steps), `score.py`.
