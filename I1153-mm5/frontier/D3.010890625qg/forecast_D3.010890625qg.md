# Forecast, written before the run (2026-12-14, 2026-12-14 01:28 UTC)

Basis: q's call 3 (6.49e-2 -> 5.60e-3 at lam 1, max |dz| 2.66, 2321 s beside the gamma job's 10 threads), cg's calls 3 to 6 from 2.5e-4 (9.8e-8, 5.8e-14, 1.3e-26, 6.3e-29: the ratio
after / before^2 about 1.6, 6, 4), and t5's forecast (call 1 |F| 4e-5 (1e-5 to 3e-4), call 2 below 1e-8, 3 or 4 calls; P 0.55 within 1e-6 of Delta0).
Written before the run starts, which waits for the end of the fblocks chain.

## |F| per call (max |F|, Armijo, lam 1 expected)

| call | forecast | range |
|---|---|---|
| 1 | 6e-5 | 1e-5 to 3e-4 |
| 2 | 1e-8 | 1e-9 to 1e-7 |
| 3 | 4e-16 | 1e-18 to 1e-13 |
| 4 | 6e-29 (the residual floor on a converged plan) | 3e-29 to 4e-26 |
| lam at calls 1 to 3 | 1 | P(all three 1) 0.75 |
| calls to converge (|F| below 1e-26, reason tol) | 4 | 3 to 5: P(3) 0.1, P(4) 0.55, P(5) 0.3, P(6 or more) 0.05 |

## The stop and the result

| quantity | forecast | range |
|---|---|---|
| P(converges within 8 calls) | 0.85 | |
| P(the gate stops it after call 3, |F| above 1e-3) | 0.08 | |
| P(it ends otherwise: floor stop above 1e-26, a call that raises |F|) | 0.07 | |
| max abs dz at call 1 / 2 / 3 | 0.06 / 5e-5 / 1e-9 | call 1: 0.01 to 0.5 |
| dDelta, calls 1 to 3 (sum) | -1.5e-5 if it converges to Delta0, else about -1e-5 | -3e-5 to +1e-5 |
| given it converges: |Delta - Delta0| <= 1e-6 (t5: 0.55) | 0.5 | |
| overall: converged within the bar / converged off the bar / not converged | 0.42 / 0.43 / 0.15 | |
| |Delta - Delta0| if within the bar | 2e-7 | 1e-8 to 1e-6 |
| final max |F| | 6.3e-29 | 3e-29 to 3e-28 |
| replan (at a pass): converges with no Newton call, Delta unchanged to every digit | P 0.8 | cg's replan: 55 s |

On the Delta rows. If the iterate is already in the quadratic regime, the next step's dDelta is the Delta error of the present state, and the root would sit within a few times |dDelta of call 1| of
Delta0 + 1.975e-5. If the step is still a weak-direction jump (calls 1 and 2 of q moved Delta by +9.0e-6 and +1.8e-5), the root is where the linear extrapolation puts it. The two readings differ by 2e-5, and I cannot tell them apart before call 1.

## Time

Each call takes about 2320 s (q's call 3, with the gamma job's 10 threads on the factor), plus 41 s for the state build at the end. cg took 9258 s for 6 calls alone with other work on the other 10.

| quantity | forecast | range |
|---|---|---|
| start | about 01:56 | 01:45 to 02:15 (the fblocks chain's end) |
| per call | 39 min | 33 to 45 |
| end (4 calls) | about 04:32 | 03:50 (3 calls) to 05:15 (5 calls) |
| replan, at a pass | 1 min | 1 to 3 |
| peak memory | 2.9 GB | 2.5 to 3.5 (h: 2.82 GB) |
