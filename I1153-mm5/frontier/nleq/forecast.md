# Forecast, written before the runs (2026-12-14, 2026-12-14 01:20 UTC)

Basis: t5's forecast (1 fails at call 1 after about 11 trials; 2 converges in 2 or 3 calls at lam 1; 3 takes lam 0.2 to 0.5 at calls 1 and 2 with max |F| falling
at each call, P(converges within 10 calls) 0.35), nleq.py read at de219a7c4, and the Armijo calls of this walk (q: 9.80e-3 -> 9.56e-2 at lam 1, 9.56e-2 -> 6.49e-2 at lam 0.25;
cg's calls 3 to 6 took 1360 to 1380 s each on 8 threads alone). Where mine differs from t5's, the line says why.

## Run 1, the control (sign flipped, --it_max 1)

With the step reversed a trial at lam gives theta about 1 + lam (the simplified correction is (1 + lam) times the step), so every trial fails, and
mu' = |dz| lam^2 / (2 |dzb - (1 - lam) dz|) about lam^2 / 4. The next lam is min(mu', lam/2) = lam^2 / 4: 1, 0.25, 0.0156, then 6.1e-5, below lam_min 1/1024, and the loop ends.
So I expect 3 trials, not 11 (11 follow only if the residual is not finite and lam is halved instead).

| quantity | forecast | range |
|---|---|---|
| the call fails with "no lam passes the monotonicity test" | P 0.97 | |
| trials (the lines "nleq: lam ..") | 3 | 3 to 11; P(3) 0.6, P(11) 0.2 |
| theta of each trial | 1 + lam: 2.0, 1.25, 1.02 | all above 1 - lam/4 (P 0.97) |
| call time | 27 min | 22 to 40 (Jacobian and LU about 22 min, trials about 40 s each) |
| exit | rc 1 (failed call, `_fail.npz`) | |

## Run 2, planted truth (Delta0 = converged Delta + 1e-5, --it_max 6)

Basis: cg's own calls 3 to 6 went 2.5e-4 -> 9.8e-8 -> 5.8e-14 -> 1.3e-26 -> 6.3e-29, all at lam 1.

| quantity | forecast | range |
|---|---|---|
| pass: converged within 6 calls and |Delta - answer| <= 1e-12 | P 0.85 | |
| lam at call 1 | 1 | P 0.7; below 1 P 0.3 (then 0.5 or less) |
| calls to converge (reason tol, |F| < 1e-26) | 4 | 3 to 5 (P of at most 3: 0.35, at most 6: 0.88) |
| |Delta - answer| at the end | 2e-16 | 1e-17 to 1e-12 |
| max |F| at the end | 6e-29 | 3e-29 to 3e-28 |
| time | 100 min (4 calls of 25 min) | 70 to 150 |

## Run 3, q's copy step (--it_max 10, gate at 5 calls, 1e-3)

Reading of the linear picture: at the start |F| 9.8e-3 and a full step raises it to 9.56e-2, so the quadratic part of F along the step is about 0.1 |F|-units at lam 1.
Then F(lam) is about (1 - lam) 9.8e-3 + lam^2 0.095: it falls below the start only for lam below about 0.1. The error-oriented test is not a test of |F|, so it can accept a larger lam,
and max |F| can then rise at a call. This is why my P(converge) is below t5's 0.35.

| quantity | forecast | range |
|---|---|---|
| call 1: lam | 0.3 | 0.05 to 1 (t5: 0.2 to 0.5, P 0.55) |
| call 1: trials | 3 | 1 to 8 |
| call 1: max |F| after | 1.2e-2 | 3e-3 to 1e-1 |
| P(max |F| falls at call 1) | 0.45 | |
| P(max |F| falls at every one of calls 1 to 5) | 0.25 | |
| P(a call has no passing lam) | 0.15 | |
| P(max |F| at most 1e-3 after call 5, the gate passes) | 0.12 | |
| P(converges within 10 calls, |Delta - Delta0| <= 1e-6) | 0.15 | t5: 0.35 |
| call time | 28 min | 24 to 40 (Jacobian and LU, then about 40 s per trial; the gamma job shares the cores until about 06:00) |
| the run ends | at the gate after call 5, about 06:30 (it starts about 04:05) | 10 calls would end about 08:50 |

## Clock (revised 01:30, see the change at 01:27)

The fblocks chain ends about 01:56, then the qg continuation of q (D3.010890625qg, about 4 calls of 39 min, then its replan) ends about 04:35 (03:50 to 05:15).
Run 1 then ends about 05:05, run 2 about 06:45. Run 3 waits for t5's word. These move with the chain's start; I score each run when its line arrives.

## Change at 01:20 (t5)

Run 3 is held until t5's word. The run 3 table above is a forecast for the step as written there; if t5 replaces the step, a new forecast file is written before it starts.
t5 on the physics (01:20): F(lam) about (1 - lam) F0 + 0.095 lam^2 puts the best lam near 0.05, a cut of about 3% per call, so damping alone cannot converge q in 10 calls
(consistent with my 0.15 above, which I now think is high; revised P(converges within 10 calls with the step as written) 0.05).

## Change at 01:27 (t5)

The qg continuation of q (folder \`../D3.010890625qg/\`) runs after the fblocks chain and before the control. The chain waits for "chain qg rc" in that folder's chain.out.
