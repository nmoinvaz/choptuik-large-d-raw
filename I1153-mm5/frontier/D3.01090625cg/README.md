# D3.01090625cg: lane B's half step (D 3.01090625, M 320) continued from its _fail state, no max-norm cut

Machine mm5 (macmini-m5-pro, 8 threads; tangent_fd runs on the other 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 20:28 UTC).
Code: main 449a59248 (worktree choptuik-1153m, venv-1274 kernel). Start: `../D3.01090625c/nh31090625c_D3.010906_M320_fail.npz` (max |F| 3.50e-2 after the copy start's call 1 at D 3.01090625, h 3.125e-5 from 3.0109375).
Same way as `../D3.010875c2g/` continued c2: no --D, no --Delta0, `--tag nh31090625cg --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`.
Delta bar 1e-6 against Delta0 2.0788500876252843102322968155831369690311748051067; at a pass, the replan (--replan --replan_all) re-converges.
Question: is the basin wide enough at half the distance from the converged 3.0109375 (c2g stalled at 4e-3 at the full 6.25e-5)?
Started 20:29 UTC. Forecast: `forecast_D3.01090625cg.md` (written before the run). Log: `run.log`.

Result (23:03 UTC): converged in 6 calls, 9258 s, reason tol, max |F| 6.27e-29, Delta 2.0788502472576936552546305980671239880175464839407, Delta - Delta0 +1.596e-7 (bar 1e-6). The chain check passed and the replan `nh31090625cgr` started 23:03:26. Score of every call in `forecast_D3.01090625cg.md`.
Replan `nh31090625cgr` (23:03:26 to 23:04:21): converged with no Newton call, |F| 6.27e-29 on the new plan (2431 tilted steps), Delta unchanged to every digit; its state is `nh31090625cgr_D3.010906_M320.npz`.
