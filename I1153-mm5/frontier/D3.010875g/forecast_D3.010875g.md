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
