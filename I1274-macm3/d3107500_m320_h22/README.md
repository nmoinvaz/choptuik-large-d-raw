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

## Report

To t5 at the end of the checks, after each Newton step, and at the end: lam, gamma, residual, steps, the checks, the factor's time against my D 3.01084375 factor (43,597 s at 6 threads), and the raw commit.
