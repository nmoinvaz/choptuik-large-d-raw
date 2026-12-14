# D3.010875h: the copy start of D 3.010875 (M 320) from cg's converged state, h 3.125e-5

Machine mm5 (macmini-m5-pro, 10 threads; cg's replan `nh31090625cgr` runs on the other 8). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 21:32 UTC; Delta0 from t5, 22:18 UTC).
Code: main 449a59248 (worktree choptuik-1153m, venv-1274 kernel), `hp/i1153/pilot.py` through `pj2.sh`.

Start: `../D3.01090625cg/nh31090625cg_D3.010906_M320.npz` (cg's converged state, before its replan), copied to D 3.010875 on its own plan and valley angle (h 3.125e-5 below cg's D 3.01090625).
Delta0 2.0783661505638691805672821843333333333333333333333 (t5: the parabola through cg, 3.0109375cf and 3.011f; good to about 1e-13, expected miss from the third derivative about 4e-8).
Command: `--D 3.010875 --Delta0 <above> --tag nh310875h --threads 10 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`, no `--jac` (as cg).
Gate: max |F| above 1e-3 after 3 calls stops the run. Delta bar 1e-6 at convergence, checked by `chk_rp.py`; a pass starts the replan (`--replan --replan_all`, tag nh310875hr, 10 threads).
Start rule (t5): launched after cg has converged and its chain has started the replan.
Question: does the copy walk at the next half step (the step cg converged in 6 calls) converge to the Delta0 of the parabola?

Files: `forecast_D3.010875h.md` (written before the run), `chain.sh`, `chain.out`, `run.log`, `probe_stop.txt`, `nh310875h_*`.

## Result (2026-12-14 00:26 UTC)

Stopped at the gate after 3 calls (reason `gate`, `job rc 1`, 4981 s): max |F| 1.96e-2 -> 8.04e-2 -> 8.77e-2 -> 7.87e-2, lam 0.5, 1, 0.25.
No replan (`chk_rp.py` no). The fail file `nh310875h_D3.010875_M320_fail.npz` holds the last state. Scoring of the calls: `forecast_D3.010875h.md`.
