# tangent_h: the tangent start at six steps h = +-7.8125e-6, +-1.5625e-5, +-3.125e-5 from D 3.0109375 (M 320)

Machine mm5 (macmini-m5-pro, 10 threads; D3.01090625cg runs on the other 8). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153 (order of t5, 20:40 UTC, option (2)).
Code: main 449a59248 (tangent_start.py, no --fd; worktree choptuik-1153m, venv-1274 kernel). Start: `../D3.0109375c/nh3109375cf_D3.010937_M320.npz` (converged, |F| 1.27e-28).
One Newton step and one tangent at the state, then six starts z + h dz/dD, each with its copy (the state's z and Delta) and control (z - h dz/dD). No truths, no --Delta0.
Exit 1 is fine (the check is the 0.1 ratio against the copy).
Measures the path's scale length r: if the tangent |F| falls as h^2 at the small h and breaks away above some h, that h is about r; if no h^2 range shows, r is below 7.8e-6.
Table to report: h, tangent |F|, copy |F|, their ratio, control |F|, tangent |F| / h^2, and the even and odd parts of the tangent |F| at each |h| (max norms, so indicative).
Note: D 3.01090625 (h = -3.125e-5) is the D of `../D3.01090625cg/`; its start here is a separate file in this folder (tanh_D3.010906_M320.npz).
Started UTC clock in `launch.txt`. Forecast: `forecast_tangent_h.md` (written before the run). Log: `run.log`.

Result (21:25:41 UTC): exit 1 (expected), 2594 s. The tangent |F| is a clean h^2 law, 1.1e8 h^2, for |h| <= 1.56e-5 (both signs within 10%, odd part 4% of even), and saturates at 2e-2 to 3.4e-2 above 2e-5.
Tangent |F| at |h| 7.8125e-6: 6.4e-3 (+) and 7.0e-3 (-), 1.3 and 1.4 times the copy's (4.97e-3); 1e-3 needs |h| 3.0e-6 and the tangent beats the copy by 10x only below 5.8e-7. At -3.125e-5 (D 3.01090625): 1.52e-2.
Scores in `forecast_tangent_h.md`.
