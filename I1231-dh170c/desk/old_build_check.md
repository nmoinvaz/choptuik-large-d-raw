# D 5.0 M 96 to 128 on the old build (main 435c8639, multidouble 6.10.0, Python loop throughout); written before the run and before reading its results

## Which jac each call of the new run used (step 2 of t5's order; read from the code of ecad16f9a and from out/lift_D5.0.log, before the old run)
- The lift's Newton calls come from `lowD_dd.solve_point`, whose namespace has `jac="f64"` (highm_check.py:609, `ns()`), and each call is `newton_solve(..., it_max=1, jac=a.jac)` (lowD_dd.py:329).
- `newton_solve` sends a call to multisolver's loop (`_newton_loop`) only when `loop_ok = jac == "dd" and not chord and ls` (driver.py:290). Here jac is "f64", so no call of the new run went through multisolver's loop.
- Calls 1 to 13: `newton_step(..., "f64")`, that is `s.newton_mixed` (f64 Jacobian), and the Python line search. The log has no per-call jac line for them; the only jac line is call 14's
  "no decrease along the f64-Jacobian step; retrying with the exact Jacobian" (driver.py:356), which runs `s.newton(zh, zl)` once (the dd Jacobian of the Rust kernel, not `_newton_loop`), M 128 <= DENSE_M_MAX.
- So every call of the new run was f64 (13 of 13 complete, call 14 begun in f64 and its exact retry was cut by the stop). By t5's rule, PR 1 cannot be the cause. What remains different from the old build is multidouble 7.2.0 (and the rebuilt hpkernel).
  This is read from code and one log line, not from a per-call record: the stopped run wrote no points file.

## Run
Same lift, same start state (inputs/lift1231_D5.0000_M96.npz), same LIFT_ARGS, THREADS 6, one lane, in the folder old1210/ (own out/, run.log). Venv ~/Source/venv-main-1210, hp from ~/Source/choptuik-main-1210/hp.
No 2x stop; to the 14 calls (the unit's RuntimeMaxSec 1500 s is a backstop, memory 26 GB). The checkpoint after each call is copied by a watcher, so the state of call 13 can be compared with the new run's checkpoint (written after call 13).

## Predictions
- The old build also stalls near 1e-11 (not a regression): 80%. |F| after 14 calls between 3e-12 and 5e-11.
- The first 13 calls' printed records (|F|, dz, lam, Delta, piv) are identical to the new run's: 80% (the bit checks of multidouble 7.2.0 on x86 passed; the f64 path was not in the five lu differences). The state after call 13 is bit for bit equal: 75%.
- If they split: at the first call, because of a rounding difference in the f64 Jacobian (10%), or later, by amplified rounding (the cut is poor: |F| barely moves).
- Wall about 14 x 28 s = 400-450 s plus the setup.

## Result (old build run 10:28:47 to 10:38:13 UTC, old1210/run.log, old1210/out/lift_D5.0.log; THREADS 6; hpkernel built 04:55 UTC from main 435c86395, venv-main-1210)
- The old build also stalls: |F| 2.7e-11 at the start, 1.0e-11 to 3.6e-11 over 13 calls, call 14: the same "no decrease along the f64-Jacobian step; retrying with the exact Jacobian", then lam 0.125, dDelta +1.56e-13, Delta 3.221701944631118, |F| 1.13e-11 -> 9.9e-12;
  "NOT converged, |F| 9.9e-12 after 14 iterations (564s); stopping", rc 1. Not a regression.
- First call, bit for bit where printed: |F| 2.70e-11, |dz| 1.74e-09, lam 0.25, dDelta -7.44e-15, Delta 3.221701944626656, piv 1.0e-03..1.5e+01: identical to the new run's.
- All 13 completed calls of the new run: every printed field (|F|, |dz|, lam, dDelta, Delta to 16 digits, piv) identical to the old run's (diff of the "newton 0" and "Newton call" lines without the wall time). The 14th line "no decrease ... exact Jacobian" is identical too.
  The only line the new run lacks is call 14's exact-Jacobian record (189 s in the old run), which the 2x stop (442 s) cut.
- The state after call 13: the new run's checkpoint (states/lift1231_p1_D5.0000_M128_ckpt.npz) and the old run's 13th snapshot (old1210/snap/ckpt_103505.npz) are identical in zh, zl and meta (numpy, byte comparison of the arrays); the other 13 snapshots (after calls 1-12 and 14) differ from it, as they must.
- Per-call wall: old 26-29 s, new 26-30 s.
- Predicted: stall 80% hit (|F| 9.9e-12 within 3e-12 to 5e-11); first 13 printed records identical, 80% hit; state after call 13 bit for bit equal, 75% hit; wall 400-450 s: miss (566 s, call 14's exact retry took 189 s, which I left out).
- Reading (t5's list): the old build also stalls near 1e-11, so main's two changes (multidouble 7.2.0 and PR 1) are not the cause here, and PR 1's loop did not run in this lift (jac f64). The lift is the stall case.
