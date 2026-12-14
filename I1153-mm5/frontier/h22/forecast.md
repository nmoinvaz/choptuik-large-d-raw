# Forecast, written before the runs (2026-12-14, 2026-12-14 02:04 UTC)

Basis: t5's forecasts (C: block between 1e-18 (1e-20 to 1e-16), one call to the floor, |dDelta| below 1e-16; F: call 1 max|F| 1e-5 (1e-7 to 1e-3), converged in 4 calls (3 to 6), |dDelta| 1e-4 (1e-6 to 3e-3));
dh610's 3.016 row (3 calls, 3367 s on 10 threads, 1619 tilted steps, F 5.26e-28 at its floor); q's calls (2321 s at 2431 tilted steps with the gamma job on the other 10 threads); cg's converged path from 3.5e-2 (6 calls).
Where mine differs from t5's, the row says why.

## C (D 3.016)

| quantity | forecast | range |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | |
| block between the new node and x0 | 1e-18 | 1e-20 to 1e-16 (t5's) |
| node_half time | 2 min | 1 to 8 (a plan of one segment and two residuals) |
| max abs F of the new state | 1e-18 | 1e-20 to 1e-16 |
| calls to converge | 1 | P(1) 0.7, P(2) 0.25 |
| pilot call time | 20 min | 14 to 35 (dh610: 1100 s a call on 10 threads, 1619 tilted steps; the gamma job's 10 threads share the machine) |
| max abs F after call 1 | 5e-28 | 1e-28 to 3e-27 (the floor of the 21-node row was 5.3e-28) |
| \|Delta22 - Delta21\| | 3e-17 | 1e-18 to 1e-14 (t5: below 1e-16) |
| pass (converged and \|dDelta\| <= 1e-14) | P 0.8 | |
| C ends | about 02:35 | 02:20 to 03:05 |

## F (D 3.01090625)

At the 21-node state the block between the new node and x0 is 7.369e-03 (t5's run on his Mac); the horizon series at u0 has a last term of 1.3e-2 there, so the 21-node solution is wrong near the horizon at a relative 1e-2.
That error enters the solve through the horizon block, and the weak direction (smallest pivot 2e-5) carries it into Delta, so I put dDelta above t5's.

| quantity | forecast | range |
|---|---|---|
| node_half N1, N2, N3 pass, exit 0 | P 0.9 | |
| block between, to the printed digits | 7.369e-03 | P(same digits) 0.85 (same arm64 build as his, a different libm or thread count could move the last) |
| max abs F of the new state | 7.4e-3 | 7.3e-3 to 1e-2 |
| max abs F after call 1 | 3e-4 | 1e-6 to 1e-2 (t5: 1e-5) |
| calls with lam 1 | P(call 1 at lam 1) 0.5 | |
| calls to converge (|F| below 1e-26) | 5 | 4 to 7 (t5: 4, 3 to 6) |
| P(passes the gate: |F| below 1e-3 after call 3) | 0.75 | |
| P(converges within 8 calls) | 0.7 | |
| Delta22 - Delta21 | 3e-4, sign open | magnitude 1e-6 to 1e-2 (t5: 1e-4 (1e-6 to 3e-3)) |
| P(|dDelta| <= 1e-10, the frontier rows stand) | 0.03 | |
| call time | 39 min | 33 to 48 (q's call 3: 2321 s; one more node and segment, about +4%) |
| F ends | about 05:30 | 04:55 to 06:45 (4 calls to 7) |
| peak memory | 2.9 GB | 2.5 to 3.5 |
