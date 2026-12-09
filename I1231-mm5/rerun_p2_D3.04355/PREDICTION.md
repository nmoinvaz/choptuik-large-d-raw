# Prediction, written 2026-12-09 07:28 UTC before the rerun starts

From the cut run's log (lift_D3.04355.log): pass 2 call 1 took 19690 s (|F| 8.24e-24 -> 1.64e-27), call 2 18100 s (1.64e-27 -> 1.55e-27, a cut of 1.06x),
call 3 17765 s (1.55e-27 -> floor). The floor of this lift at M 512 is about 1.6e-27, above the driver's default tol 1e-28.

Driver: highm_check.py lift skips pass 1 when its converged state lift1231_p1_D3.043550_M512.npz exists (solve_point's `done` file) and runs pass 2 from it.
The default tol 1e-28 is below the floor: every call after the second would run (the cut run did, calls 3, 4, ...) and the solve would end "not converged".
No stop-at-floor option is wired into lift(). With the CLI option --tol=3e-27 (about twice the floor, no code change) the driver ends at the first call that
starts below tol: the stop rule "a call that cuts max|F| by less than 10x ends it" in effect. The cut run's ckpt (after call 3) is set aside so that pass 2 starts from the p1 state.

Predicted: 2 Newton calls (call 1 steps, |F| ~1.6e-27; call 2 starts below tol, confirms, builds the LU for the sensitivities), ~5.0-5.5 h each,
total ~10.5-11 h (cut run: 10.5 h for the same two calls), ending ~19:00 UTC 2026-12-09 if started ~07:50. Result Delta = 2.4348407709477586 (|dDelta| from pass 1 < 1e-30),
|F| ~1.6e-27. It will then die with FileNotFoundError at the timing step (the loaded highm_check.py reloads the state under four decimals): the pass-2 record in
lift_D3.04355_points.jsonl and the state lift1231_D3.043550_M512.npz are written before it. If call 1 ends above 3e-27, one more call (+5 h).
Cap 24 h (perl alarm 86400, rc 142). nice 10, threads 5, as the cut run.

# Amendment 2026-12-09 07:46 UTC (t5's order to resume from the call-3 checkpoint)

Tried: pid 28301 (from p1, 07:29, no checkpoint written) was stopped at 07:38 and the driver restarted (pid 28623, 07:42) with the cut run's checkpoint after call 3 in place.
Result: the driver did not take it. Its start fingerprint f250c9b7e117a41a is that of the p1 state with the cut run's pass-2 plan (checked: fp(p1 z, ckpt segs) = f250c9b7e117a41a);
this process's re-plan (s.plan on the p1 state) gives other segments (fingerprint 2d72b1f55b25c88c), so the checkpoint was set aside as lift1231_D3.043550_M512_ckpt_stale.npz.
Handing the driver the checkpoint's plan needs new code, so per the order the run continues from p1. Pid 28623 is the run: two Newton calls of 5-5.5 h as predicted above,
ending ~18:20-18:50 UTC 2026-12-09 (13 min later than pid 28301 would have). The cut run's checkpoint copy is cutrun_ckpt_after_call3.npz in this folder. The two runs' plans differ,
so their Delta agree to the floor level (~1e-27 in F), not bit for bit.

Plan test (plan_test/, 2026-12-09 07:51 UTC): in a fresh process s.plan on the p1 state is deterministic (two calls give one plan) but is not the plan in the checkpoint
of lift D 3.044375 or of D 3.04375 (fingerprints 9b9cf940ce2c9e6e vs dd63de2cdd94f3e4, e67986f3ac592dfb vs dfe69975dedf4332). Cause of the original runs' other plan: not found.
So no pass-2 checkpoint of these lifts can be resumed by a new process with the driver as it is.

# Amendment 2026-12-09 07:59 UTC: wrong kernel, restart from the call-3 checkpoint
The lanes ran with PYTHONPATH=~/Source/site_i1129_port (hpkernel built Dec 5 16:21 with multidouble 6.9.0, 80.7 MB). My restart of 07:59 (and the plan test above) ran without it and loaded
the venv's hpkernel (built Dec 4 03:25 with multidouble 6.4.0): that kernel's plan differs from the lifts', which is why no checkpoint matched. With PYTHONPATH set, a fresh process's plan equals
the checkpoint's for D 3.04355, 3.044375 and 3.04375 (fingerprints equal, scratch plan_fp2.out, copied to plan_test/). The restart run from the venv kernel is stopped and its log kept as rerun_wrongkernel_killed.log.
New start: the checkpoint after call 3 (|F| at most about 1.6e-27, below tol 3e-27), so ONE Newton call (it takes its last step and reports converged): 17.8-19.7 ks, about 5-5.5 h plus 4 min setup,
ending about 13:30-14:00 UTC 2026-12-09. If the checkpoint's |F| is above 3e-27, one more call (+5 h). Cap 24 h, nice 10, threads 5, --tol=3e-27, PYTHONPATH=~/Source/site_i1129_port.
