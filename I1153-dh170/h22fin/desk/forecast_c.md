# Forecast for c (D 3.012, 22-node re-solve), written 2026-12-14 09:32 UTC before node_half starts

Basis: mm5's rows. C (D 3.016, horizon-series last term at u0 2.5e-19): state 0 |F| 8e-16, converged at call 1. F (D 3.01090625, last term
1.3e-2): state 0 |F| 7.4e-3 (0.6 x the last term), 4 calls, dDelta -1.25e-6; R2 (D 3.011, last term 2.1e-3): Delta22 - Delta21 = -3.84e-7 from the
fail states (about 1.8e-4 x the last term). The last term at 3.012 by log interpolation between 3.013 (5.8e-10) and 3.0115 (4.9e-5): about 1e-6
(1e-7 to 1e-5).

| Quantity | Forecast (range) |
|---|---|
| node_half N1-N3 | pass |
| State 0 \|F\| | 6e-7 (6e-8 to 6e-6) |
| Calls to converged | 3 (2-4) |
| \|F\| after call 1, 2 | 1e-12 (1e-14 to 1e-10), 1e-20 (1e-24 to 1e-17) |
| Call time, 4 threads beside R2 | 10500 s (7000-16000); about 8000 s once R2 has ended |
| Delta22 - Delta21 | -1.5e-10 (-3e-9 to -3e-12); t5's -1e-12 (1e-14 to 1e-10) is lower than my basis gives |
| Peak memory | 5 GB (3-8) |
| Wall, node_half + pilot | 30000 s (20000-45000) |

## Call 1 scored (2026-12-14 16:14 UTC)

State 1 at 16:13:56: |F| 4.78e-16, Delta 2.0955240728818407 (state 0: 6.51e-07, 2.0955240729923270). Call 1 took 23,479 s (09:42:37 to 16:13:56 plus 212 s state check; beside R2, a build and the I1274 checks).

| Quantity | Forecast | Result |
|---|---|---|
| State 0 \|F\| | 6e-7 (6e-8 to 6e-6) | 6.51e-07, hit |
| \|F\| after call 1 | 1e-12 (1e-14 to 1e-10) | 4.78e-16, below the range |
| Call 1 time | 10500 s (7000-16000) | 23,479 s, miss (2.2 times) |
| Delta22 - Delta21 so far (Delta21 2.095524072992327) | -1.5e-10 (-3e-9 to -3e-12); t5 -1e-12 (1e-14 to 1e-10) | -1.105e-10, my point 1.4 times off; t5's range 1e-10 edge |
