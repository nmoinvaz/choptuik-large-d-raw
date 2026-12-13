# Forecast D3.010890625q, written 23:27 UTC before the run (not yet launched)

Disclosure: written after h's call 1 (23:25:38: lam 0.5, max|dz| 5.41, |F| 1.96e-2 to 8.04e-2) and after t5's 23:26 forecast (q passes its gate P 0.5); before any line of this run.
Basis: the copy's |F| is linear in h (about 636 |h|): 9.9e-3 at h 1.5625e-5. Lane B (`../D3.01090625c/`, h 3.125e-5 from cf): call 1 lam 1, max|dz| 4.43, 1.95e-2 to 3.50e-2 (c = |F1| / |F0|^2 = 92); h (`../D3.010875h/`, h 3.125e-5 from cg): lam 0.5, max|dz| 5.41, 1.96e-2 to 8.04e-2. cg's calls 1 to 3: c 2.35, 30.5, 1.5. max|dz| / |F0| was 227 at lane B and 276 at h.
At half the step the nonlinear part of the first step falls with |F0|^2: c |F0|^2 with c 92 to 200 and |F0| 9.9e-3 gives 9e-3 to 2e-2 at lam 1.
Third-derivative miss of t5's parabola: its error goes with the product of the distances to the three nodes: 8.0e-14 here against 2.4e-13 at h, so a third of h's (t5's expectation for h: 4e-8).
Both runs together: 18 threads on 18 cores; cg's calls 1 and 2 (8 threads, 10 busy beside) took 1821 and 1757 s.

| quantity | forecast | range |
|---|---|---|
| state 0: max\|F\|, tilted steps | 9.9e-3, 2431 (the replan's plan; P 0.9) | 8e-3 to 1.3e-2 |
| state 0 time | 35 s | 25 to 60 |
| call 1: max\|dz\| | 2.6 | 1.6 to 4.5 |
| call 1: lam | 1, P 0.65 | |
| call 1: max\|F\| after | 1.1e-2 | 3e-3 to 4e-2 (P(below the state's 9.9e-3) 0.45) |
| call 1: dDelta | +1e-6 | -4e-6 to +4e-6 |
| call 2: max\|F\| after | 8e-4 | 5e-5 to 8e-3 |
| call 3: max\|F\| after | 2e-5 | 1e-7 to 3e-3 |
| P(max\|F\| <= 1e-3 after call 3: the gate passes) | 0.6 | (t5: 0.5) |
| P(converges by call 7, given the pass) | 0.8 | |
| time per call, 8 threads beside h's 10 | 30 min (26 to 36) | |
| Delta - Delta0 at the end (if it converges) | +1e-8 | within 1e-7 P 0.7; within 1e-6 P 0.95 |
| gate stop after call 3 (if it fails) | about 01:10 UTC | 00:55 to 01:25 |
| the run ends (if it converges at call 6 or 7) | about 02:45 UTC | 02:10 to 03:30 |

## Launch and start scored (launched 23:27:38 UTC; state 0 at 23:28:20, read by me at 23:28 from `run.log`)

Start file `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz`, 8 threads, hp rev 449a5924, A 0.00145, jac f64.
State 0: max |F| 9.80e-03, Delta 2.0786082394041330 (-4.12e-17 low part), 2431 tilted steps, margin 5.649e-04, min(c-x) -2.381e-03, end rel 7.24e-04, 39 s. Call 1 of at most 8 started 23:28:20.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 0 max\|F\| | 9.9e-3 (8e-3 to 1.3e-2) | 9.80e-3 | hit |
| tilted steps | 2431 (P 0.9) | 2431 | hit |
| state 0 time | 35 s (25 to 60) | 39 s | hit |
