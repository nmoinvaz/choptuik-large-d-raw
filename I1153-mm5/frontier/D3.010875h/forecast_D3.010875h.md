# Forecast D3.010875h, written 22:20 UTC before the run (not yet launched)

Disclosure: written after cg's calls 1 to 4 and before its call 5 (22:17 to about 22:40) and before any line of this run. t5's Delta0 (22:18) is read as given; no number of this run is known.
Basis: lane B's `../D3.01090625c/` (the same h 3.125e-5 copy of cf: state 0 max|F| 1.95e-2, call 1 lam 1 to 3.50e-2, max|dz| 4.43, dDelta -1.59e-6, 2199.9 s at 8 threads while 10 threads ran another job) and `../D3.01090625cg/` (calls 1 to 4: 3.50e-2 to 2.88e-3 (c 2.35), 2.53e-4 (c 30.5), 9.81e-8 (c 1.5), 5.79e-14 (c 6.0); calls 1 and 2 shared the machine and took 1821 and 1757 s, calls 3 and 4 alone 1370 and 1378 s). The copy's |F| is about 636 |h| = 2.0e-2.
Here call 1 starts at the copy's |F| (as c did) and, with min_cut 0, is kept; the cg walk follows from its state at 3.5e-2, so I expect one call more than cg: calls 2, 3, 4, 5, 6 as cg's 1, 2, 3, 4, 5, and the end by tol at call 7.
The cg replan (8 threads) runs beside this job (10 threads), so the calls take cg's calls 1 and 2 time.

| quantity | forecast | range |
|---|---|---|
| state 0: max\|F\|, tilted steps, margin | 2.0e-2, 2366, 5.7e-4 | 1.7e-2 to 2.6e-2; steps 2366 P 0.9 |
| state 0 time at 10 threads (with the replan beside) | 45 s | 35 to 70 |
| call 1: max\|dz\| | 4.8 | 3 to 9 |
| call 1: lam | 1, P 0.7 | |
| call 1: max\|F\| after | 4e-2 | 2.5e-2 to 8e-2 (rise, cut 0.5 with a range 0.25 to 0.8) |
| call 1: dDelta | -2e-6 | -5e-7 to -8e-6 |
| call 2: max\|F\| after | 4e-3 | 5e-4 to 2e-2 |
| call 3: max\|F\| after | 4e-4 | 1e-5 to 3e-3 |
| P(max\|F\| <= 1e-3 after call 3: the gate passes) | 0.55 | |
| call 4: max\|F\| after (given a pass) | 2e-7 | 1e-9 to 1e-5 |
| call 5: max\|F\| after (given a pass) | 1e-13 | 1e-15 to 1e-10 |
| call 6: max\|F\| after (given a pass) | 3e-26 | 1e-27 to 1e-23 |
| P(converges by call 7, reason tol) | 0.5 | by it_max 8: 0.6 |
| time per call, 10 threads beside the replan | 29 min | 24 to 36 |
| Delta - Delta0 at the end (if it converges) | +1e-7 | -5e-7 to +5e-7; within 1e-6 P 0.85 |
| the run ends | about 02:20 UTC | 01:50 to 03:10 |
| if the gate fails: the run stops after call 3 | about 00:40 UTC | |
| P(the chain check says yes and the replan starts) | 0.45 | |

Reading rule for the score: the replan starts only after convergence and a Delta within 1e-6 of Delta0; a gate stop or a Delta miss ends the chain with no replan (probe_stop.txt).

## Launch and start scored (launched 23:03:41 UTC after cg converged 23:03:26 and its replan started; state 0 at 23:04:09, read by me at 23:04 from `run.log`)

Start file `../D3.01090625cg/nh31090625cg_D3.010906_M320.npz`, 10 threads, hp rev 449a5924 (main 449a59248), A 0.00145, jac f64. Launched 23:03:41, 2 minutes before my 23:05 plan, the replan being up 15 s after cg's end.
State 0: max |F| 1.96e-02, Delta 2.0783661505638693 (-1.27e-16 low part), 2366 tilted steps, margin 5.641e-04, min(c-x) -2.382e-03, end rel 1.45e-03, 25 s. Call 1 of at most 8 started 23:04:09.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| state 0 max\|F\| | 2.0e-2 (1.7e-2 to 2.6e-2) | 1.96e-2 | hit |
| tilted steps | 2366 (P 0.9) | 2366 | hit |
| margin | 5.7e-4 | 5.641e-4 | hit |
| state 0 time | 45 s (35 to 70) | 25 s | miss, below (the replan's first 13 s plan step is not on the same cores yet) |
