# desk: trend of sigma_min and the spectral tail, D 3.026 to 3.020 (predictions written 05:45 UTC, before any run)

Already on disk (read before predicting): the weak singular values (centre-series modes, `jac_diag` json) of the 3.022 march state with a 1e-7 planted perturbation: 1.52e-7, 1.53e-7, 2.12e-7, 2.13e-7, 2.9e-7, 2.91e-7, 3.18e-7, 3.19e-7 (pairs, an even/odd pair per harmonic family); of the 3.020 fail state (|F| 1.1e-5, not converged): 2.11e-7, 2.13e-7, 2.82e-7, 2.86e-7, 3.66e-7, 3.67e-7, 4.88e-7, 4.89e-7; of the 3.018 fail state (|F| 2.1e-3): 1.19e-8, 5.84e-8, 2.31e-7, 3.66e-7, 3.98e-7, 6.0e-7, 6.7e-7, 9.5e-7. A fold would show one sigma falling to zero, not a pair.

## 1. Smallest singular values at the converged states

| D | sigma_min predicted | wrong if | weakest pair |
|---|---|---|---|
| 3.026 | 1.5e-7 | outside 0.8e-7 to 3e-7 | a pair (two values within 2%) |
| 3.024 | 1.5e-7 | same | a pair |
| 3.022 | 1.5e-7 | same (the perturbed state gave 1.52e-7) | a pair |
| 3.020 | 2.1e-7 | same (the fail state gave 2.11e-7) | a pair |

Trend predicted: flat within a factor 2 from 3.026 to 3.020, not falling to zero; no unpaired value below 1e-7 at any of the four; the weak modes are more than 0.99 in the centre section, harmonics above 150 (as at 3.018). Reading predicted: no fold at D >= 3.020. The 1.2e-8 mode of the 3.018 fail state is new and unpaired; whether it persists at a converged 3.018 is not decided by this trend.

## 2. Spectral tail (largest coefficient among the top 10% of harmonics of each block; fields p, m, a, c are the nodes' maxima, p1 and c0 the centre series)

Low confidence (no prior numbers on disk). Predicted: every field's tail rises toward 3.020 by a factor between 1 and 10 relative to 3.026 (wrong if a factor above 10 or a fall); absolute tails below 1e-9 for the node fields and below 1e-8 for p1 and c0; the tail's harmonic is in the top window. Resolution running out would show as a factor above 10 and tails near the bulk's size.

## 3. Reading predicted

Neither fold nor resolution at D >= 3.020; the 3.018 weak modes are a feature of the unconverged state or a new mode, to be settled at a converged 3.018 (not available).
