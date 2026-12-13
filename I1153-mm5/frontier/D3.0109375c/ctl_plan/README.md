# I1153-mm5/frontier/D3.0109375c/ctl_plan: plan control on the converged nh3109375c state

Machine mm5, terminal t56. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1153

One pilot call, `--replan --replan_all --tol_step 1e-12 --it_max 0` on `../nh3109375c_D3.010937_M320.npz`, tag ctl_ts1e12, 8 threads, hp rev 59e8fc15: a coarse plan, to see whether
|F| responds to the plan at all. Result: |F| 8.00e-12 on 636 tilted steps, against 1.272284728701763e-28 on 2013 and on 2366. No Newton call. `forecast_ctl_ts1e12.md` has the forecast (written after the run had
ended, said there) and its score.
