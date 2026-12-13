# Forecasts for runs C, A, B (written 2026-12-13 01:47 UTC, before the first run; scored below after)

Clock read with `date -u`. Per call: J 2330 s, LU 2 s, load 26 s, junk_subspace (Python, p 8) under a minute: 41 min.

## C (control, 1 call, --junk_keep)
Pass written before: lam 1/64; max|dz| and |F| after agree with the failed walk's call 1 (829.91639, 0.0046026098) to a relative 1e-4; dz_full equals dz.
- Passes P 0.88. Max|dz| equal to the walk's to 1e-9 relative (same bits) P 0.7.
- The basis removed in the log line (computed, not applied) includes the pair (sigma below 1e-15) P 0.85.
- Time 41 min (38..46).

## A (planted truth, D 3.0193, --junk 8)
Pass: converged (|F| < 1e-12) and |Delta - 2.1947123741127874216| <= 1e-12.
- Converges within 6 calls P 0.85, within 5 P 0.75 (the walk took 5), within 4 P 0.45.
- Delta agrees to 1e-12 given convergence P 0.65. A miss is a part of Delta the pair carries or tol/sigma leaves open.
- Call 1: max|dz| after removal below 4 (the walk's was 8.02, call 2's 7.94 at |F| 7e-6, so most of it is the pair) P 0.6.
- Removed per call: 2 directions (the pair) P 0.7; 4 P 0.2.
- Time 3.1 h (2.6..3.8).

## B (the case, D 3.0184, --junk 8)
t5: call 1 max|dz| after removal at most 15 (830 before), lam 1/2 or 1, converged within 6 calls.
Mine:
- Call 1 max|dz| after removal at most 15 P 0.9, at most 1 P 0.5 (step 8's part outside the 4 vectors had max 0.088).
- Call 1 lam 1 P 0.55, 1/2 P 0.2, 1/4 or smaller P 0.25.
- Converged within 6 calls P 0.6, within 5 P 0.45.
- Converged Delta within 5e-6 of the trend 2.18345856 (the Newton backward extrapolation from the converged 3.0193, 3.0202, 3.0211, 3.0220 values: 2.194712374, 2.205734239, 2.216534361, 2.227122948) P 0.8. The failed walk's Delta after call 6 was 2.18345947.
- A call ending "line search" above tol P 0.2.
- Time to the end of the run 4.0 h (2.5..4.2, up to the 8 h cap of C, A, B counted from the start of C).

## First start of C scored, and the second start (written 2026-12-13 03:47 UTC, before it)
The first C (02:15:49 UTC, 10 threads, timeout 5400 s) was killed by its own timeout at 03:45:50 (rc 124) with no call row: **my forecast (call 1 ends 03:15, 03:00 to 03:25) missed**. The pilot's RSS stayed at 1.1 GB for the whole 90 min (the Jacobian column phase; the dense matrix is allocated after it), so the call had not reached its LU. Cause: three 10-thread jobs on the 20 threads from 03:26 (nullvec step 10 from 02:19 beside it, the frontier solve from 03:26, plan-only checks at 4 threads 03:11-03:27). My forecast took the second job as a 1.3x slowdown (the earlier 1.4x of one companion) and not for three. The chain stopped at "C missed its pass" (exit 5): the check had no row to read, so this is a timeout, not a physics miss. Moved to `C_timeout1/`.
Second start (`run_junk2.sh`, unit i1153junk2): waits for nullvec step 10 (i1153nv4), then C with a 14400 s timeout, A with 28800 s, B with the rest of 8 h counted from this start (T0 reset; the original cap ended 10:15 UTC).
Forecasts, with the frontier solve (10 threads) beside it: C call 1 58 min (50 to 75; alone 41 min, the one-companion factor 1.4), ends about 05:00 UTC if nullvec ends by 04:00 (04:50 to 05:20); the check passes as before (same input, the same code: P 0.9). A: 5 calls at 2400 s x 1.4 = 56 min each, 4.7 h, ends about 09:45 (09:00 to 11:00). B: 4 h at least, so it does not fit in the 8 h cap beside the frontier (cap ends about 12:00): it ends at the cap after about 2 calls with the checkpoint (P 0.7) and resumes.

## Cap changed to 12 h (t5's hc 03:47 UTC; 03:47 UTC)
The frontier keeps priority and is not paused. The chain's cap is 12 h from C's start (`CAP=43200`, B's timeout the rest of it), 10 threads beside the frontier; no third 10-thread job while two run. If B would still run when the frontier's next build needs its threads (about 07:30 to 08:30), B waits for the frontier's pilot to end. The unit i1153junk2 was stopped while it waited on nullvec step 10 and restarted with the new cap (it had not started C).

## Hold before A (t5's hc 04:45 UTC 13 Dec; 04:46 UTC)
Nathan: "keep going lower"; the frontier gets dh610. C (started 04:41:40) runs to its end. Then the chain holds: A and B wait until another machine frees, t5 moves them. Method: the chain's bash (pid 2440765) was stopped with SIGSTOP at 04:46:18 so it cannot start A; C's python (2445663) runs on. `hold_after_c.sh` waits for that python, runs `junk_check.py C`, kills the stopped bash and stops the unit. If seed 1 still runs when C ends, nothing else starts beside it.

## C scored (read from the log at 06:50 UTC 13 Dec; C ran 04:41:40 to 06:49:04, python exit 06:49:16)
`junk_check.py C` (run by the hold unit): `C: lam 0.015625 (walk 0.015625), max|dz| 829.9163913 (walk 829.9163913, rel 0.0e+00), |F| after 0.004602609799 (walk 0.004602609799, rel 0.0e+00), dz_full 829.9163913235471 -> pass`.
The log line: `junk-frozen step: 8 directions removed (sigma 2.6e-11, 2.6e-11, 8.4e-13, 8.4e-13, 1.2e-14, 1.1e-14, 7.7e-18, 6.4e-18), weak ones with Delta content solved (); max|dz| 8.299e+02 -> 8.299e+02 (control: kept)`. `--junk_keep` computes the removal and does not apply it, so the step is the walk's: max|dz| 829.9, lam 1/64, |F| 4.68e-03 -> 4.60e-03, a cut of 1.02 (not a floor; the run goes on, and the single call ends at `--it_max 1`).
- Passes: **hit** (P 0.88).
- Max|dz| equal to the walk's to 1e-9 relative (same bits): **hit**, rel 0.0 (P 0.7).
- The removed basis includes the pair, sigma below 1e-15: **hit**, 7.7e-18 and 6.4e-18; the nullvec step 4 value at 3.0184 is 7.7e-18 (P 0.85).
- The weak ones with Delta content: none (`weak_kept_sigma` empty).
- Time 41 min (38..46) alone: **miss**, 7644 s = 127 min. The Jacobian took 7036 s (LU 4 s, residual 38 s). Seed 1 (10 threads) ran beside it throughout (nullvec step 10 had ended at 04:41:39). The hold forecast's 58 min alone-equivalent times the 2.0x two-job slowdown is 116 min: the run took 1.1x of that.
- RSS 2.06 GB (the Jacobian is not held by the python process; the Rust side holds it), load 11.4.
A and B stay unstarted on dh610 (t5 moves them). The chain's unit shows `failed` because the hold unit killed its bash with SIGKILL, as planned.

## Third start, A then B alone on venv-1153 (written 12:09 UTC 13 Dec, before it; `run_junk3.sh`, unit i1153junk3, t5's hc 11:04)
Caps 10 h each (A, B), 10 threads, nothing else on the slot; the chain waits for the A/B units. C's Jacobian at M 384 took 7036 s beside a 10-thread job; at M 320 a two-job overlap slowed each 1.4x to 3x, so the call alone is 3500 s (2800 to 5000) and one more Newton call per step costs the same.
Forecasts: A call 1 t 3600 s (2800 to 5000). A converges within 6 calls P 0.6, within 5 P 0.45; its converged Delta equals 2.1947123741127874216 to 1e-12 given convergence P 0.9, so the check passes P 0.55. A ends after 5.0 h (3.0 to 8.0). B (the case the walk failed): converges within 6 calls P 0.4 (the removal leaves max|dz| 15 or below, P 0.9, at the first call), ends after A by 5.5 h (3.5 to 9). A call ending "line search" above tol P 0.2. A kill by the cap (10 h) P 0.1 for each.

## A and B scored (read 16:10 UTC 13 Dec; chain 3 ran 12:08:20 to 16:10:05, alone, venv-1153 plus the overlay, 10 threads)
A (D 3.0193, planted truth): converged in 3 calls, |F| 1.83e-16, Delta 2.1947123741127874 (stored 2.1947123741127874216, |Delta - stored| 1.59e-16; the check wants 1e-12), run 7343 s (12:08:20 to 14:10:43). `junk_check.py A`: pass. Calls: max|dz| 8.024 -> 0.0887 after the removal (lam 1), then 0.0214 (lam 1), then 4.1e-7 after the removal (lam 1); |F| 4.18e-03 -> 1.43e-06 -> 1.87e-10 -> 1.83e-16. t per call 2407, 2424, 2414 s (each includes the junk-basis solve; the 8 directions are the same each call, sigma 1.9e-10 to 2.1e-16).
B (D 3.0184, the case the walk failed): converged in 3 calls, |F| 9.64e-17, Delta 2.183457742196045 (50-digit string 2.18345774219604475350938134650957...), run 7161 s (14:10:43 to 16:10:05). Calls: max|dz| 829.9 -> 0.0884 after the removal (lam 1; the walk's call 1 had lam 1/64), then 0.0229 (lam 1), then 3.5e-4 -> 4.3e-7 (lam 1); |F| 4.68e-03 -> 1.73e-06 -> 1.91e-10 -> 9.64e-17. t per call 2347, 2355, 2366 s. The removed directions are the pair (sigma 4.3e-18, 4.3e-18 at calls 2 and 3; 7.7e-18, 6.4e-18 at call 1) and six more (2.6e-11 down to 1.2e-14).
Forecasts (A and B together): call 1 t 3600 s (2800 to 5000) **missed** (2407 and 2347 s); A ends after 5.0 h (3 to 8) **missed** (2.0 h); A converges within 6 calls P 0.6 and within 5 P 0.45 **hit** (3); the check passes P 0.55 **hit** (the Delta agreement given convergence P 0.9 hit, 1.6e-16); B converges within 6 calls P 0.4 **hit**; the removal leaves max|dz| 15 or below P 0.9 **hit** (0.088), 1 or below P 0.5 **hit**; lam 1 at call 1 P 0.55 **hit**; a call ending "line search" above tol P 0.2 **not seen**; a cap kill P 0.1 **not seen**; B's Delta within 5e-6 of the trend 2.18345856 P 0.8 **hit** (2.18345774, 8.2e-7 below). C's 7036 s Jacobian beside a 10-thread job against 2.4e3 s alone at the same M 384 puts the two-job slowdown at 2.9x, above the 2.0x I used for the forecast.
The converged states' own plans are shorter than the plans used (A 2082 tilted steps against 2139 used, B 2016 against 2053); a replan is not part of these runs.
sha256: A npz e70495aa5908ae8e..., B npz 1cb823acf8dfad51... (`sha256sum` of the files in `A/` and `B/`).
Process fault: my waiter for A's first row greped "newton [0-9]+:", which the junk log does not print (it prints "Newton call k of" and "state k:"), so it fired only when the chain ended. A ended 14:10:43 and I read it at 16:10, two hours late; I broke the 30-minute reporting rule. Check a waiter's pattern against the log's own lines before starting it.
