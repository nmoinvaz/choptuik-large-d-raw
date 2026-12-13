# Forecast D3.010875g, written 19:17 UTC before the run starts

Disclosure: written after I had read D3.010875c2g's call 1 (19:16:18: max|F| 7.25e-2 to 1.05e-2, cut 6.92, lam 1, max|dz| 3.58, dDelta +2.36e-5), but before any line of this run.
t5's forecast (19:15): call 1's first change at least 0.1 P 0.6; call 1 cuts max|F| by at least 2 P 0.5; converges P 0.4.

Reasoning. This start is c2's start (same file, same D, same chart). If the f64 step is right to better than 1e-3, call 1 is c2's call 1 again: lam 1, max|dz| 9.10, max|F| 7.25e-2 (c2: 3.92e-2 to 7.25e-2).
The f64 LU is a rounding of a Jacobian of cond about 1e11 (pivots 2e-5 to 27.7, weak sigma 7e-7): rounding error of the step is about 1e-16 x |J| x |dz| / sigma, which is 1e-4 or below. I expect the step to be right, and the nonlinearity to be the cause.

| Quantity | Mine (range) | t5 |
|---|---|---|
| start check: state 0 max\|F\|, steps | 3.92e-2 (3.5e-2 to 4.3e-2), 2366 | 3.92e-2, 2366 |
| first change of the GMRES (relative; definition read from the log) | 1e-3 (1e-6 to 0.3) | |
| P(first change >= 0.1) | 0.25 | 0.6 |
| P(call 1 is c2's: max\|dz\| within 5% of 9.10 and max\|F\| after within 5% of 7.25e-2) | 0.65 | |
| P(call 1 cuts max\|F\| by >= 2) | 0.25 | 0.5 |
| P(every GMRES converges in 30 products) | 0.8 | |
| products per call | 6 (3 to 30) | |
| time per call, 10 threads, with the products | 40 min (30 to 70) | |
| P(passes the gate) | 0.3 | |
| P(converges to 1e-26) | 0.15 | 0.4 |
| Delta at the end if it converges, minus Delta0 | 1e-7 (1e-9 to 1e-6) | |
| call 1 ends | about 20:00 | |

## Start scored (19:18:27 UTC, `run.log`, read by me)

State 0: max |F| 3.92e-02 (hit, range 3.5e-2 to 4.3e-2), 2366 tilted steps (hit), margin 5.697e-04 (t5's Mac: 5.697e-4, same), Delta 2.0783657248774485 (+1.46e-16 low part), end rel 2.90e-03, 37 s at 10 threads.
Code rev in the log: hp rev 80e0a205, jac f64g. Call 1 started 19:18:27.

## Call 1 scored (ended 19:50:57 UTC, `run.log` and the jsonl, read by me at 19:51; scored 19:52 UTC); the run was stopped after call 1 on t5's 19:18 order

The call: max |F| 3.92e-02 to 7.25e-02 (cut 0.54), lam 1, max|dz| 9.10, dDelta -2.38e-05, Delta 2.078341895067372, piv 2.0e-05 to 17.7. The same call as `../D3.010875c2/`'s call 1 (7.25e-2, 9.10, lam 1, to the digits printed).
GMRES: products 2, gmres_converged True, changes [1.0, 2.54e-11]. The first entry is the f64 step itself (relative size 1 by definition); the second is the first correction after one exact product: 2.54e-11 of the step.
t_prod 80.4 s for the two products (40 s each); the call took 1989.8 s (33 min, with the 37 s state build before it). RSS 1.76 GB. Pilot killed at 19:51:44 (rc 143) in call 2, 56 s into it (no state saved from call 2; `_ckpt.npz` is after call 1).

| quantity | forecast | actual | score |
|---|---|---|---|
| start check: max\|F\|, steps | 3.92e-2, 2366 | 3.92e-2, 2366, margin 5.697e-4 | hit |
| first change of the GMRES | 1e-3 (1e-6 to 0.3) | 2.54e-11 | miss (below my range: the f64 step is right to 2.5e-11) |
| P(first change >= 0.1) | mine 0.25, t5 0.6 | no | mine hit |
| call 1 is c2's: max\|dz\| and max\|F\| after within 5% | 0.65 | 9.10 and 7.25e-2, equal to the printed digits | hit |
| P(call 1 cuts max\|F\| by >= 2) | mine 0.25, t5 0.5 | cut 0.54 | mine hit |
| products per call | 6 (3 to 30) | 2 | miss (the confirm rule needs two: the step and one correction) |
| GMRES converges | 0.8 | True | hit |
| time per call | 40 min (30 to 70) | 33 min | hit |
| P(converges) | 0.15 (t5 0.4) | not run past call 1 | |

Reading (mine). The f64 LU's Newton step solves J dz = -F to 2.5e-11 of its size against the exact products J v, at the state where it fails (lam 1, |F| rises 1.85x). The step is not off.
A second check on the Jacobian against the residual, from the stored runs (max|F| after a step of lam below 1, against the linear prediction (1 - lam) F0):

| run, call | lam | max\|dz\| (full) | F0 | F1 | (1 - lam) F0 | F1 / linear |
|---|---|---|---|---|---|---|
| D3.010875p, call 1 | 1/16 | 2.49 | 1.3438e-3 | 1.2599e-3 | 1.2598e-3 | 1.0000 |
| D3.010875pj, call 1 | 1/16 | 2.49 | 1.3438e-3 | 1.2599e-3 | 1.2598e-3 | 1.0000 |
| D3.010875c, call 4 | 1/16 | 0.191 | 1.6506e-4 | 1.5590e-4 | 1.5474e-4 | 1.0075 |

So the residual follows the Jacobian's first-order prediction at lam 1/16 to 1e-4 and 8e-3. The Jacobian matches the residual's derivative along the step; the failure at lam 1 is the quadratic and higher terms of the residual along a step of size 2 to 9.
