# Forecast D3.01090625cg, written 20:29 UTC before the run starts

Disclosure: written after D3.010875c2g's result (gate failed, 4.14e-3) and t5's forecast (P gate 0.3).
Basis: `../D3.01090625c/` call 1: max |F| 1.955e-2 to 3.502e-2 at lam 1 (cut 0.558), max|dz| 4.43, c 91.6, dDelta -1.59e-6, pivot 1.986e-5. The c2 analogue at twice the distance: 3.92e-2 to 7.25e-2, dz 9.10;
its continuation c2g: 7.25e-2, 1.05e-2, 4.84e-3, 4.14e-3 (lam 1, 1/2, 1; dz 3.58, 1.02, 0.53; c 2.0, 44, 177).
If everything scaled with h, this run runs at half of c2g's max|dz| and max|F| until the wall (max|F| 4e-3 / 2 = 2e-3 if linear in h; 1e-3 if quadratic). So the gate (1e-3) is at the edge.

| Quantity | Mine (range) | t5 |
|---|---|---|
| state 0: max\|F\|, steps, margin | 3.50e-2 (3.4e-2 to 3.6e-2), 2366, 5.657e-4 (state 1 of `../D3.01090625c/`) | |
| call 1: full max\|dz\| | 1.8 (0.7 to 5) | |
| call 1: lam | 1 (P 0.6; 1/2: 0.25; less: 0.15) | |
| call 1: max\|F\| after | 5e-3 (1e-3 to 2e-2) | |
| call 1: cut | 7 (1.7 to 35) | |
| call 1: dDelta | +1e-6 (-3e-6 to +3e-6) | |
| calls 2 and 3: cuts | 2.5 and 1.5 | |
| max\|F\| after 3 calls | 1.2e-3 (1.5e-4 to 5e-3) | |
| P(gate passes: max\|F\| < 1e-3 after 3 calls) | 0.30 | 0.3 |
| P(converges to 1e-26 within 8 calls) | 0.08 | |
| Delta - Delta0 at the end of call 3 within 1e-6 | 0.5 | |
| time per call, 8 threads beside the 10-thread job | 36 min (30 to 42) | |
| time to the gate (3 calls) | 108 min (90 to 126), about 22:20 | |
| peak memory | 2.8 GB RSS (2 to 4) | |

## Start scored (20:29:37 UTC, `run.log`, read by me)

State 0: max |F| 3.50e-02 (hit), 2366 tilted steps (hit), margin 5.657e-04 (hit), Delta 2.0788484958523337 (Delta0 - 1.59e-06, the call-1 move of `../D3.01090625c/`), end rel 6.51e-06, 27 s. Code rev in the log: 449a5924, jac f64. Call 1 started 20:29:37.
