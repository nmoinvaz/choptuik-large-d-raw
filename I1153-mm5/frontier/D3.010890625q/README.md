# D3.010890625q: the quarter step, D 3.010890625 (M 320) by a copy from cg's replan state, h 1.5625e-5

Machine mm5 (macmini-m5-pro, 8 threads; D3.010875h runs on the other 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 23:26 UTC).
Code: main 449a59248 (worktree choptuik-1153m, venv-1274 kernel), `hp/i1153/pilot.py` through `pj2.sh`.

Start: `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz` (cg's converged state replanned: 2431 tilted steps, |F| 6.27e-29), copied to D 3.010890625, h 1.5625e-5 below cg's D 3.01090625.
Delta0 2.0786082394041329322782584732424669790307063468962 (t5: the parabola through cg's converged Delta, 3.0109375cf and 3.011f).
Command: `--D 3.010890625 --Delta0 <above> --tag nh310890625q --threads 8 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8`, no `--jac`.
Gate: max |F| above 1e-3 after 3 calls stops the run. Delta bar 1e-6 at convergence (`chk_rp.py`); a pass starts the replan (`--replan --replan_all`, tag nh310890625qr, 8 threads).
Rule (t5, 23:26): if h (`../D3.010875h/`) passes its gate, q is the spare and runs to its end. If h fails, q decides whether the walk goes on at h 1.5625e-5. If q fails its gate too, stop both and report.
Stored D: the files carry the 6-decimal name `D3.010891` (3.010890625 rounded), the solve is at the exact D.

Files: `forecast_D3.010890625q.md` (written before the run), `chain.sh`, `chain.out`, `run.log`, `probe_stop.txt`, `nh310890625q_*`.

Result (01:26 UTC, 2026-12-14): ended by the gate after call 3 (max |F| 9.80e-3 -> 9.56e-2 -> 6.49e-2 -> 5.60e-3; lam 1, 0.25, 1; Delta - Delta0 +1.975e-5, no replan). `_fail.npz` holds the 5.60e-3 state. Scored in the forecast file.
