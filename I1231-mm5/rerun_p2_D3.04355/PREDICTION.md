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
