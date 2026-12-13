# D3.010875g: the copy start of D 3.010875 (M 320) with the GMRES-refined step (--jac f64g)

Machine mm5 (macmini-m5-pro, 10 threads; D3.010875c2g runs on the other 8). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 19:15 UTC).
Code: main 80e0a205b (pilot.py with --jac; worktree choptuik-1153m, venv-1274 kernel). Truth for the test: the same start as `../D3.010875c2/`, whose call 1 was the f64 LU's step.

Start: `../D3.0109375c/nh3109375cf_D3.010937_M320.npz` (replanned, |F| 1.27e-28 at its own D 3.0109375), asked at D 3.010875 with Delta0 2.0783657248774486745200736926125732060933282014211.
Question: is the f64 LU's step wrong (first change of the GMRES large, call 1 different from c2's), or is the nonlinearity the cause (call 1 the same as c2's: max|F| 7.25e-2, max|dz| 9.10)?
Stop rule: the gate (max|F| not below 1e-3 after 3 calls), or a call whose GMRES does not converge; then report. Delta bar 1e-6 at convergence, then the replan with --jac f64g.
Started 19:17 UTC. Forecast: `forecast_D3.010875g.md` (written before the run).

Order of t5, 19:18 UTC: let it finish call 1 only (its products, gmres_converged and changes answer whether the f64 step is off), then stop it and report. c2g covers 3.010875.
