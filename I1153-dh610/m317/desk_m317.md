# desk: the M 320 march below 3.018 (t5's order, 2026-12-09)

Method of the predictions: P3 = (D-D1)(D-D2)(D-D3), K3 = start |F| / P3 (measured: 1.59e6 at 3.019, 2.34e6 at 3.018, rising), first |dz| per 1e-8 of P3
(0.79 at 3.019, 1.11 at 3.018), Delta by extrapolating the increments per 0.001 (0.012317 at 3.0195, 0.012609 at 3.0185; their own increments
0.000408, 0.000292).

## D 3.017 from the parabola through 3.018 (`m318b/m318br_D3.0180_M320.npz`), 3.019 (`m319/m319r_D3.0190_M320.npz`), 3.020 (`march/mqfr_D3.0200_M320.npz`)

Written 2026-12-09 about 20:00 UTC before the run. P3 = (-1e-3)(-2e-3)(-3e-3) = -6.0e-9. Tag m317, folder `D3.017/`, K3 2.8e6, tolerance 1e-20.

| quantity | prediction | wrong if |
|---|---|---|
| start \|F\| | 0.0168 (0.011 to 0.027) | outside |
| first Newton \|dz\| | 0.85 (0.4 to 2) | above 2.5 |
| \|F\| after call 1 | 6e-5 (2e-5 to 3e-4) | above 1e-3 stops (gate) |
| outcome | converges to 1e-20 with probability 0.8; floor_cut stop 0.1; margin or other 0.1 | |
| calls | 4 with probability 0.55, 5 with 0.3, other 0.15 | |
| converged Delta | 2.16555 (2.16545 to 2.16562) | outside: the increment trend (-0.00021 per step) fails |
| first-Jacobian pivot | 4.0e-5 (3.0 to 5.0e-5) | below 1e-6 stops |
| converged margin_min | 5.75e-4 (5.6 to 5.9e-4); stop below 2.8e-4 | |
| replan at the own plan | 0 calls, p 0.8 | |
| wall per call | 1000 s (700 to 1500) at 10 threads beside D 32000's 8 | |
