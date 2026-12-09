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

## Results (jac_diag done 07:52 UTC; code rev a449041d, kernel as in ../kernel.txt; `diag/trend<D>_*.json`, all four rc 0)

### 1. Weak singular values at the converged states (centre section 1.000, every mode a pair within 1.5%)

| D | |F| of the state | sigma_min | weakest pair at p1 harmonic | first 8 sigma | predicted sigma_min | verdict |
|---|---|---|---|---|---|---|
| 3.026 | 4.9e-14 | 8.18e-8 | 313 | 8.2, 8.3, 11.6, 11.6, 14.0, 14.0, 18.3, 18.5 (e-8) | 1.5e-7 (0.8 to 3e-7) | in, at the lower edge |
| 3.024 | 9.7e-29 | 1.13e-7 | 309 | 11.3, 11.4, 14.6, 14.7, 20.2, 20.3, 25.6, 25.7 | 1.5e-7 | in |
| 3.022 | 2.0e-17 | 1.52e-7 | 313 | 15.2, 15.3, 21.2, 21.3, 29.0, 29.1, 31.8, 31.9 | 1.5e-7 | in |
| 3.020 | 6.1e-28 | 2.13e-7 | 309 | 21.3, 21.4, 28.2, 28.6, 36.6, 36.8, 48.8, 48.9 | 2.1e-7 | in |

Misses: "flat within a factor 2" is wrong: sigma_min rises by 2.6 from 3.026 to 3.020, by 3.5e-8 per 0.002 (linear to 5%: 8.2, 11.3, 15.2, 21.3 e-8, steps 3.1, 3.9, 6.1 e-8, so it accelerates). Held: pairs, no unpaired value below 1e-7, centre section above 0.99, harmonics above 150 (281 to 315 here).
The 3.018 fail state (not converged) differs: 1.19e-8 at harmonic 203 and 5.84e-8 at 219, unpaired, with 2.31e-7 at 183, 3.66e-7 at 217, 3.98e-7 at 231; its top-harmonic modes (317, 317, 293) are at 6.0e-7, 6.7e-7, 9.5e-7, above those of 3.020 (consistent with the rise). The mid-harmonic modes appear at none of the four converged states.

### 2. Spectral tail, top 10% of harmonics (`tail_M320.csv`, window of 16 harmonics per block, k above 289; selftest passes, `--mutate=bottom` and `scale` fail)

| field | 3.026 | 3.024 | 3.022 | 3.020 | 3.020 / 3.026 | per 0.002 |
|---|---|---|---|---|---|---|
| p1 | 3.333e-02 | 4.449e-02 | 5.980e-02 | 8.250e-02 | 2.48 | 1.35 |
| c0 | 6.999e-09 | 8.289e-09 | 9.856e-09 | 1.178e-08 | 1.68 | 1.19 |
| p | 2.973e-05 | 4.009e-05 | 5.463e-05 | 7.519e-05 | 2.53 | 1.36 |
| m | 4.502e-06 | 7.380e-06 | 1.198e-05 | 1.916e-05 | 4.26 | 1.62 |
| a | 5.163e-06 | 6.126e-06 | 7.525e-06 | 1.254e-05 | 2.43 | 1.34 |
| c | 2.612e-09 | 3.143e-09 | 3.778e-09 | 4.547e-09 | 1.74 | 1.20 |
| m_h | 4.513e-06 | 7.399e-06 | 1.201e-05 | 1.921e-05 | 4.26 | 1.62 |
| a_h | 1.245e-08 | 1.761e-08 | 2.958e-08 | 5.012e-08 | 4.03 | 1.59 |

3.018 fail state (not converged) against 3.020: p1 1.30e-1 (1.57x), p 1.12e-4 (1.49x), m 3.95e-5 (2.06x), a 2.02e-5 (1.61x). The tails are not at roundoff: the node fields m and m_h reach harmonic 319 (the grid's last) at 4.5e-6 to 1.9e-5, 1e-5 to 4e-5 of their bulk (0.48); p1 at 1.6e-4 to 3.7e-4 of its bulk (200 to 220); c, c0, a_h are at 1e-8 or below.
Predicted: factor 1 to 10 for each field: held (1.7 to 4.3). Absolute sizes: missed by 3 to 5 orders (predicted below 1e-9 for the node fields and 1e-8 for p1 and c0; measured 2e-6 to 8e-5 and 3e-2 to 8e-2; c and c0 only are near). The harmonic of the tail is at the window's lower edge for p1, p, a, c, c0 (k 288 to 291) and at 319 for m, m_h: the spectrum is still falling at 289, so the maximum of the window sits at its start.
The tail is a growth of 1.2 to 1.6 per 0.002, constant to 15% over the three steps (m: 1.64, 1.62, 1.60), i.e. steady, not accelerating.

### 3. Reading

Neither a fold nor a resolution failure at D >= 3.020: sigma_min rises as D falls (8e-8 to 2.1e-7) and the tail grows steadily by 1.2 to 1.6 per 0.002 from a level that is small. At 3.018 the unconverged state has two unpaired modes at harmonics 203 and 219 (1.2e-8, 5.8e-8), absent at all converged states; that is the signature a fold would show (one mode, not a pair), but it is read at a state with |F| 1.7e-3, so the trend cannot settle it. A converged 3.018 (or the M 384 tail and spectrum at 3.020, which macm3 has) would.
