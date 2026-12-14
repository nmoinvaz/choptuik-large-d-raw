# Forecast for the 22-node re-solves a (D 3.01125) and b (D 3.0115), written 2026-12-14 08:16 UTC, before any run

Basis: mm5's runs of `I1153-mm5/frontier/h22/` (22-node pilot on 8 threads beside a 10-thread job): calls of 2150 to 2270 s at 2013 to 2431 tilted steps, start |F| and calls to 1e-26:

| run | D | start max\|F\| | call 1 | call 2 | Delta22 - Delta21 | last term of the horizon series at u0 (t5) |
|---|---|---|---|---|---|---|
| R2 | 3.011 | 1.106e-3 | 1.476e-9 | 1.134e-16 | -3.84e-7 | 2.1e-3 |
| R1 | 3.0109375 | 4.325e-3 | 4.621e-8 | 8.701e-14 | -8.20e-7 | |
| F | 3.01090625 | 7.369e-3 | 8.991e-8 | 9.771e-13 (call 3 2.94e-20, call 4 1.23e-27, converged) | -1.25e-6 | 1.3e-2 |
| C | 3.016 | 8.168e-16 | 5.56e-28 (converged) | | below 1e-16 | 2.5e-19 |

Start |F| is about 0.55 times the last term (R2, F). For a and b the last term is 3.2e-4 (a: log-linear in D between 3.011, 2.1e-3, and 3.0115, 4.9e-5) and 4.9e-5 (b, t5). Call 1 gives about 1.5e-3 x start^2, call 2 about 50 x call1^2, and the floor of |F| is about 1e-27.
Step counts: stored steps 4639 (a) and 4178 (b) against 5239 for the D 3.0109375 state, whose pilot ran 2366 tilted steps, so about 2100 (a) and 1900 (b). Time per tilted step on macm3: 1.0 to 1.2 s on 8 threads (rii.py Newton steps and M 384 calls scaled), times 1.25 for 6 threads: 1.4 s.

| quantity | a | b |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | P 0.9 |
| node_half time | 90 s (45 to 240) | 90 s (45 to 240) |
| block between the new node and x0 (= start max\|F\|) | 1.8e-4 (3e-5 to 1e-3) | 2.7e-5 (3e-6 to 2e-4) |
| tilted steps | 2100 (1800 to 2500) | 1900 (1600 to 2300) |
| pilot call time (6 threads, nice 10) | 50 min (35 to 75) | 45 min (32 to 68) |
| max\|F\| after call 1 | 5e-11 (1e-12 to 1e-9) | 1e-12 (1e-14 to 1e-10) |
| max\|F\| after call 2 | 2e-19 (1e-22 to 1e-15) | 6e-26 (1e-29 to 1e-20) |
| calls to converge (\|F\| below 1e-26) | 3 (3 to 4) | 3 (2 to 4); P(2 calls) 0.3 |
| final max\|F\| | 1e-27 (3e-28 to 3e-27) | 1e-27 (3e-28 to 3e-27) |
| Delta22 - Delta21 | -6e-8 (-1e-8 to -2e-7) | -9e-9 (-1e-9 to -4e-8) |
| t5's Delta22 - Delta21 | -1.6e-8 (5e-9 to 1e-7) | -6e-10 (1e-10 to 5e-9) |
| point wall (node_half, start, calls) | 2.9 h (2.0 to 4.3) | 2.4 h (1.7 to 3.7) |
| peak resident set | 2.8 GB (2.4 to 3.5) | 2.7 GB (2.3 to 3.4) |
| gate (max\|F\| below 1e-3 after call 3) passes | P 0.97 | P 0.98 |

Where mine differs from t5's Delta shifts: shift taken proportional to the horizon tail to the power p. Near the wall the three shifts give p = 0.64 (3.011 to 3.01090625), t5's exponential extrapolation of the shifts' growth gives p = 1.6, and the proportional regime that I expect once the tail is small is p = 1, which sets my centre. The range covers p = 0.64 to 1.6 for a (1.9e-8 to 1.1e-7 from 3.011's -3.84e-7), and for b it covers 9e-10 to 3.5e-8 with the p = 1.6 end at t5's value.
Total: a then b about 5.3 h (3.7 to 8), so from the start at about 08:40 UTC the end is about 14:00 UTC (12:20 to 16:40).
