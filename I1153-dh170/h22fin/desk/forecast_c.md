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
