# D 3.044375 M 512, pass 2 restarted from p1, prediction written 2026-12-09 07:53 UTC before the start (t5's go, #1231)

Stopped: pid 85902, 20 h 38 min in, in pass 2 call 4 (calls 1-3 started at |F| 1.09e-27, 1.01e-27, 3.01e-28; steps damped to lam 0.0078 at call 3). Its call-3 checkpoint (07:45 UTC) is
kept as cutrun_ckpt_after_call3.npz: a new process cannot resume it (its plan differs from the fresh re-plan, plan_test/ of rerun_p2_D3.04355).
Restart: highm_check.py lift as the lane's command, --tol=2e-27, from the p1 state lift1231_p1_D3.044375_M512.npz (pass 1 is skipped, |F| 1.09e-27 at its end).
p1's |F| is below tol, so call 1 takes its last step and reports converged: ONE Newton call, 7.3-8.0 ks (calls 1-3 of the stopped run: 7987, 7298, 7411 s) plus about 4 min of setup.
Predicted: ends about 10:15 UTC 2026-12-09, |F| about 1e-27, Delta 2.4414880959935816 to 1e-30. Then the known FileNotFoundError at the timing step after the state and record are written.
Cap 24 h (perl alarm 86400), nice 10, threads 5.

# Amendment 2026-12-09 07:59 UTC: wrong kernel, restart from the call-3 checkpoint
The lanes ran with PYTHONPATH=~/Source/site_i1129_port (hpkernel built Dec 5 16:21 with multidouble 6.9.0, 80.7 MB). My restart of 07:59 (and the plan test above) ran without it and loaded
the venv's hpkernel (built Dec 4 03:25 with multidouble 6.4.0): that kernel's plan differs from the lifts', which is why no checkpoint matched. With PYTHONPATH set, a fresh process's plan equals
the checkpoint's for D 3.04355, 3.044375 and 3.04375 (fingerprints equal, scratch plan_fp2.out, copied to plan_test/). The restart run from the venv kernel is stopped and its log kept as rerun_wrongkernel_killed.log.
New start: the checkpoint after call 3 (its |F| at most about 3e-28, below tol 2e-27), so ONE Newton call, 7.3-8.0 ks plus setup, ending about 10:30 UTC 2026-12-09 (p1 start no longer needed:
the order was "from the last checkpoint"). |F| at most about 3e-28 (below the p1 start's 1e-27). Cap 24 h, nice 10, threads 5, --tol=2e-27, PYTHONPATH=~/Source/site_i1129_port.
