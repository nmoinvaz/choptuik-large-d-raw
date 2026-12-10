# D 5.0 M 96 to 128 with --jac=dd, resumed from the call-13 checkpoint (t5, 10:40 UTC 10 Dec); written before the start

## What runs
- Code: ecad16f9a (venv-1231c, hpkernel built 10:18 UTC, multisolver loop of PR 1) with hp/highm_check.py taken from main df2c8e65d (`--jac`); nothing rebuilt.
- Command: the pilot's, with `--jac=dd` added: `highm_check.py lift --M=128 --start=inputs/lift1231_D5.0000_M96.npz --threads=6 --tag=lift1231 --no_dtau_timing --kc=80 --ks=200 --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --jac=dd`, through tools/lowd_lift.sh (unchanged), in the folder jac_dd/ so the pilot's out/ stays.
- Resume: hp/data/lowD_states/lift1231_p1_D5.0000_M128_ckpt.npz (sha256 prefix 9e9fff39dfde, after 13 f64 calls, |F| 1.14e-11) is the same file as states/ here. A resumed solve counts its calls from 1.
- Stop rules (t5): a call over 30 min, unit memory over 24 GB (MemoryMax 24G), or a step that leaves |F| above 1e-25 and cuts it by less than 10x. I read the last as any accepted call, whatever its lam, so a line-search-shortened step that cuts less than 10x stops it too (the stricter reading; one call costs about 3 min).
  Backstop RuntimeMaxSec 7200 s.

## Evidence against the quadratic prediction (read from the old run's log, before the start)
- Call 14 of both runs retried with the exact Jacobian (`s.newton`, one dd step): |dz| 1.26e-07, line search lam 0.125, |F| 1.13e-11 -> 9.9e-12 (a cut of 1.14x), dDelta +1.56e-13. It took 189 s.
  A step of the exact Jacobian that has to be cut to 1/8 and then removes 12% of |F| is not in a quadratic basin at |dz| 1e-7. That is one step, from the point after 13 f64 calls, and it is not the same code as the loop (`s.newton` and the driver's line search, not `_newton_loop`).
- So I do not expect call 1 to reach 1e-20 with the same confidence as t5's reading. The pivots of the f64 steps ran 1e-3..2e4, so the step is large for a small residual (an ill-conditioned point, |dz|/|F| about 1e4).

## Predictions
| quantity | t5's | mine |
|---|---|---|
| call 1 cuts \|F\| by 10x or more | yes (quadratic) | 45% |
| lift converges (pass 2 reaches the floor, F below 1e-25) | about 100% in 2-3 calls | 40% (then 3-5 calls) |
| if it converges: \|F\| after call 1 | 1e-11 to 1e-20 | 1e-14 (range 1e-12 to 1e-19) |
| call 1 wall | from the measurement | 190-230 s (the exact step of the old run took 189 s with line search; the loop adds its residual evaluations) |
| peak memory of the unit | dense dd Jacobian at M 128 | about 1.0 GB (range 0.8 to 3 GB): the whole old run, including its 189 s exact retry, peaked at 970 MB, so the exact Jacobian is not stored dense at 6145 unknowns |
| the stop rule fires (call 1 or 2 cuts less than 10x) | no | 55% |
| total wall if it converges (3-5 calls) | | 12-20 min including the setup (about 30 s) |
Delta if it converges: 3.2217019446 within about 1e-11 of the stalled values (3.22170194462 to 3.22170194463), i.e. it moves by less than 1e-10 from the pilot's last (3.221701944630962); the digits after that are the lift's result.

## Result (10:41:51 to 10:47:29 UTC, stopped by me on the stop rule; jac_dd/run.log, jac_dd/out/lift_D5.0.log)
Resumed from the call-13 checkpoint (log: "resuming ... (iteration 13)", L 6145, steps 252, start |F| 1.1e-11), `--jac=dd`.

| call | \|F\| before | \|dz\| | lam | dDelta | Delta | wall |
|---|---|---|---|---|---|---|
| 1 | 1.13e-11 | 1.26e-07 | 0.125 | +1.56e-13 | 3.221701944631118 | 158.2 s |
| 2 | 9.92e-12 | 6.73e-07 | 0.0156 | -2.26e-13 | 3.221701944630892 | 170.5 s |
- Call 1 cut \|F\| 1.13e-11 -> 9.92e-12 (1.14x), and call 2's step (lam 1/64) was cut back further; call 3 had begun (10:47:25) when I stopped the unit at 10:47:29. The \|F\| after call 2 is not measured (the log prints a call's \|F\| at the start of the next call). Stop rule: two accepted calls cut \|F\| by less than 10x with \|F\| far above 1e-25 (read as I wrote above, any accepted call).
- Call 1 is the old run's call-14 exact-Jacobian retry bit for bit in every printed field (|dz| 1.26e-07, lam 0.125, dDelta +1.56e-13, Delta 3.221701944631118, piv 1.0e-03..1.9e+04): the exact step from the call-13 point is the same step through `s.newton` (old retry) and through the loop path (`--jac=dd`, driver.py:290 sends jac dd to `_newton_loop`; read from the code, the log does not say which path ran).
- Unit peak memory 1.2 GB (systemd, whole unit with 6 threads). Wall per exact call 158-171 s (the old run's retry took 189 s alone with the line search at 6 threads under load).
- Predictions: call 1 cut by 10x or more (mine 45%, t5's about 100%): NO. Converges in 3-5 calls (mine 40%, t5's 2-3 calls): NO (stopped after 2). Peak memory 1.0 GB, range 0.8-3: 1.2 GB, in range. Call 1 wall 190-230 s: 158 s, below the range. The stop rule fires (mine 55%): yes. Delta within 1e-10 of the pilot's last: yes (3.221701944630892 against 3.221701944630962).
- Reading: the exact Jacobian does not remove the stall. Its Newton step at 1e-11 has to be cut to 1/8 and then to 1/64 by the line search, and cuts \|F\| by 1.14x. So the stall is not the f64 Jacobian's linear convergence. The 13 f64 calls and the exact steps stop at the same level, 1e-11, with Delta moving by about 1e-13 per call.
  (Open: whether the lift's M 128 point is outside the quadratic basin of the start the M 96 state gives, or the equations at M 128 have a floor near 1e-11 in this plan. Not tested here; D 4.75 and D 3.6 not started, per t5's rule that they follow a converged D 5.0.)
