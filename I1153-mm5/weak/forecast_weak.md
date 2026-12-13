# forecast_weak: nullvec.py on seven M 320 states, written 2026-12-13 09:16 UTC before the first run (control started 09:16:58)

Basis: dh610's weak vectors of 11 Dec (same chart, J f64, M 320): sigma 7.36e-7, 9.18e-7, 9.20e-7, 1.21e-6, 1.22e-6,
1.54e-6 at D 3.0110 (nhd3110r), 7.25e-7, 8.20e-7, 8.26e-7, 1.29e-6, 1.29e-6, 1.48e-6 at D 3.010875; sigma_1's vector is
the centre block at k/M 0.2, the pair 2 and 3 the centre block at k/M 0.95. No time or memory of a dense J on mm5 is
known: the pilot's Newton call (23 min at 10 threads, 2.7 GB) does not hold a dense J. dh610's dense f64 step took
4723 s (J and LU, M 320, their machine).

| item | forecast | range |
|---|---|---|
| time per state (J, LU, 6 iterations, step), beside job 6 | 2000 s | 900 to 4800 |
| J build / LU of 28161^2 | 1500 s / 300 s | 600 to 4000 / 100 to 1500 |
| peak memory, states / control (np.outer temp) | 15 GB / 20 GB | 11 to 24 / 15 to 28 |
| the seven runs, one at a time | 3.9 h, done 13:15 UTC | 1.8 to 9 h |
| control exit code | 0, plant found | probability 85% |
| control \|cos(x_1, v0)\| | 1 - 1e-10 | 1 - 1e-8 is the limit |
| control sigma_1 | 1e-12 | 1e-14 to 6e-12 (limit 1e3 eps max pivot, pivots near 27 give 6e-12) |
| control step share along 6 vectors | 0.9999 | above 0.999 is the limit |
| sigma_1 at D 3.011 (nh3110f) | 7.4e-7 | 4e-7 to 1.2e-6 |
| sigma_2 at D 3.011 | 9.2e-7 | 7e-7 to 1.4e-6 |
| sigma_1 ratio per 2.5e-4 step in D, 3.0120 to 3.0110 | 0.97 | 0.90 to 1.05 |
| sigma_1 at D 3.0145 / 3.0200 | 1.0e-6 / 1.5e-6 | 4e-7 to 5e-6 / 4e-7 to 1e-5 |
| sigma_1 vector at D 3.011: top block, band | centre, k/M below 0.5 holds more than 0.9 | |
| sigma_2, sigma_3 vectors | centre, k/M above 0.95 holds more than 0.7 | |
| same top block and band at every state | 70% | |
| share of the step's norm squared along the 6 vectors (states have \|F\| near 1e-27, so the step is rounding) | 0.7 | 0.1 to 1 |

Verdict I expect: sigma_1 and sigma_2 do not fall toward zero as D drops. A straight fit of sigma_1 on D over the four
states from 3.0120 to 3.0110 gives a slope of at most 3% per 2.5e-4, so the D where it reaches 1e3 eps max pivot
(6e-12) is below D 3, or has no root. Probability that sigma_1 changes by less than 10% from 3.0120 to 3.0110: 80%.
