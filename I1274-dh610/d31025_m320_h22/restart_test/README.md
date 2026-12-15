# I1274-dh610/d31025_m320_h22/restart_test: does rii.py read a state it saved with --save, at the plan and match it saved (t5's m379)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274. Order: t5 hc m379 (restart after a stop at step 2 from the saved state, one Newton step).
Input: `job1_run_newton.npz`, the state `d3108125_m320_h22/run_newton.npz` saved after Newton step 2 of the first gamma job (|F| 2.678e-28 there, `F_newton` in its json). The checks: `plain` (`--tilt --check_only --sigma 0 --plan stored`) must print |F| 2.678e-28, and `control` (`--mutate=chart --plan stored`) must print a |F| above 1e-10. Four threads, nice 10, beside two 10-thread jobs.

## Result (2026-12-15 18:21 UTC)

`plain`: |F| 2.678e-28 (146 s), equal to the first job's after Newton step 2 (`F_newton` 2.678e-28): the saved state is read at the plan and match it was saved with. `control` (`--mutate=chart`): |F| 2.342e-04, fires (above 1e-10). input sha256 3ac7b116703da29e5ef2a4a278b900e33e38640b27d54e34d10b238b72e0ff06. The restart of t5's m379 therefore starts from `run_newton.npz` with `--plan stored` as the first run did.
