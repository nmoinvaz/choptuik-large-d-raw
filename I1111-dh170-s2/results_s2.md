| lambda_ref | floor | status | root | bracket width | evaluations | n_reg | n_d | dropped | rho_at_cut | rho_next | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.0001 | tol | 0.0472162497 | 5.0e-11 | 12 | 131 | 135 | 120 | 4.058e-05 | 7.765e-04 | 6.7 |
| 0.02 | 3e-05 | tol | 0.0471814128 | 6.2e-11 | 17 | 131 | 136 | 119 | 2.422e-05 | 4.058e-05 | 8.2 |
| 0.02 | 1e-05 | tol | 0.0454913514 | 8.7e-11 | 17 | 131 | 140 | 115 | 9.687e-07 | 1.582e-05 | 8.1 |
| 0.02 | 1e-06 | tol | 0.0454913514 | 8.7e-11 | 17 | 131 | 140 | 115 | 9.687e-07 | 1.582e-05 | 8.1 |
| 0.02 | 0 | tol | 0.0455917679 | 6.3e-11 | 17 | 131 | 255 | 0 | - | 7.435e-09 | 9.8 |
| 0.08 | 0.0001 | tol | 0.0445065498 | 8.7e-11 | 12 | 131 | 135 | 120 | 3.774e-05 | 7.015e-04 | 6.7 |
| 0.08 | 3e-05 | tol | 0.0445915274 | 5.0e-11 | 10 | 131 | 136 | 119 | 2.421e-05 | 3.774e-05 | 6.2 |
| 0.08 | 1e-05 | tol | 0.0454477243 | 7.9e-11 | 11 | 131 | 140 | 115 | 9.666e-07 | 1.486e-05 | 6.5 |
| 0.08 | 1e-06 | tol | 0.0454477243 | 7.9e-11 | 11 | 131 | 140 | 115 | 9.666e-07 | 1.486e-05 | 6.5 |
| 0.08 | 0 | tol | 0.0455917814 | 9.5e-11 | 20 | 131 | 255 | 0 | - | 7.117e-09 | 11.0 |

- PASS: bar 1: the interpolation check <= 1e-12 at every block: 11 nodes, max 5.30e-15
- PASS: bar 2: root at floor 3e-05, lambda_ref 0.02: 0.0471814128 (+1.590e-03 from 0.0455917)
- PASS: bar 2: root at floor 3e-05, lambda_ref 0.08: 0.0445915274 (-1.000e-03 from 0.0455917)
- PASS: bar 2: lambda_ref spread at the floor: 2.59e-03
- PASS: bar 2: floor 0 (det M's route), lambda_ref 0.02: 0.0455917679 (+6.787e-08 from 0.0455917)
- PASS: bar 2: floor 0 (det M's route), lambda_ref 0.08: 0.0455917814 (+8.142e-08 from 0.0455917)
- NOTE: bar 3: gap at floor 3e-05, lambda_ref 0.02: rho_at_cut 2.422e-05, rho_next 4.058e-05, ratio 1.68 (clean: >= 100 with the floor between), 119 dropped of 136 decaying
- NOTE: bar 3: gap at floor 3e-05, lambda_ref 0.08: rho_at_cut 2.421e-05, rho_next 3.774e-05, ratio 1.56 (clean: >= 100 with the floor between), 119 dropped of 136 decaying
- PASS: bar 4: floors giving nosign: none
- exit code 5 (0 bars 1 to 3 met, 2 no records, 3 interpolation/refused, 4 a root at the floor not tol, 5 no clean gap)
