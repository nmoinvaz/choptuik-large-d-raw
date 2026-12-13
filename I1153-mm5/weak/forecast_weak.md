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

## Scored 2026-12-13 12:41 UTC (control, six converged states; the frontier starts are scored in forecast_frontier.md)

Run time, 9 runs (control, six states, two starts; wall from the logs). J and LU times are from the JSON, memory is `/usr/bin/time -l`.

| item | forecast | actual | verdict |
|---|---|---|---|
| time per state | 2000 s (900 to 4800) | 867 to 1525 s (mean of the six 1257 s) | in range (nh3145hr 867 s just below 900), value 1.6x high |
| J build | 1500 s (600 to 4000) | 784 to 1439 s | in range |
| LU | 300 s (100 to 1500) | 47 to 66 s | below range, 5x low |
| peak memory, states | 15 GB (11 to 24) | 14.50 to 14.61 GB | in range |
| peak memory, control | 20 GB (15 to 28) | 14.51 GB | below range (the outer product adds nothing at the peak) |
| control + six states, wall | 3.9 h (1.8 to 9), done 13:15 | 2.5 h, done 11:49 | in range, 1.4 h early |
| control exit code | 0, plant found | 0, found | hit |
| control \|cos(x_1, v0)\| | 1 - 1e-10 | 1 to f64 (1.0) | better than forecast |
| control sigma_1 | 1e-12 (1e-14 to 6e-12) | 1.62e-15 | below range |
| control step share | 0.9999 | 1.000000 | hit |
| sigma_1 at D 3.011 | 7.4e-7 | 7.361e-7 | hit |
| sigma_2 at D 3.011 | 9.2e-7 (7e-7 to 1.4e-6) | 9.829e-7 | in range; 7% above dh610's 9.18e-7 at the same D (a different state, `nhd3110r`; sigma_1 agrees to 4 digits; cause of the 7% not shown) |
| sigma_1 ratio per 2.5e-4, 3.0120 to 3.0110 | 0.97 (0.90 to 1.05) | 0.9726 | hit |
| sigma_1 at D 3.0145 | 1.0e-6 (4e-7 to 5e-6) | 5.507e-7 | in range, 1.8x low |
| sigma_1 at D 3.0200 | 1.5e-6 (4e-7 to 1e-5) | 2.134e-7 | below range: the high-k doublet takes over |
| sigma_1 vector at D 3.011, centre, k/M below 0.5 holds more than 0.9 | | centre f0, 0.91 | hit |
| sigma_2, sigma_3 vectors, k/M above 0.95 holds more than 0.7 | | centre f0, 0.39 and 0.40 above 0.95 (0.95 above 0.9) | miss; the left vectors hold 0.63 above 0.95 |
| same top block and band at every state (70%) | | block yes (centre f0 at all 8); band no (sigma_1's vector is high-k at D 3.0145 and 3.0200) | half |
| share of the step's \|dz\|^2 along the six | 0.7 (0.1 to 1) | 0.046, 0.446, 0.771, 0.936, 0.325, 0.476 (3.0110 up to 3.0200) | nh3110f below range; the step is rounding (\|dz\| 3e-25 to 4e-22), so the share has no meaning at these states |
| sigma_1 changes by less than 10% from 3.0120 to 3.0110 (80%) | | 10.5% (8.227e-7 to 7.361e-7) | marginal miss |
| straight fit of sigma_1 over 3.0120 to 3.0110: slope at most 3% per 2.5e-4 | | 2.7% (8.654e-5 per unit D) | hit |
| floor D of that fit "below D 3 or no root" | | straight 3.0025, log 2.83 to 2.92 | straight fit miss (reaches the 1.6e-15 floor above D 3), log fit hit |

What the forecast missed: it had one family of weak vectors and a sigma_1 that is always the low-k one. There are two. The high-k
doublet, whose sigma falls with D, takes sigma_1 from D 3.0145 up and reaches the floor by straight fit at D 3.022.
Another miss: sigma_5 and sigma_6 are not converged after six iterations at 5 of 8 states (change over the last iteration up to
8%), so they are upper bounds; sigma_1 to sigma_4 changed by less than 0.5% at every state.

Update 13:45 UTC (2026-12-13, clock-checked): the sigma_2 row's cause is the plan. My scan of dh610's own state nh3110r (their plan, 1766 tilted steps) gives sigma_2 9.1847e-7 against their 9.1846e-7, and sigma_1 to sigma_4 agree to 4 digits; on the fresh-plan nh3110f (2013 steps) sigma_2 is 9.8289e-7, 7.0% higher. sigma_1 (low-k) does not move with the plan. Also: nh3120f_p, the same state rerun with the patched script, reproduces every sigma and step number of nh3120f (only the timings differ).
