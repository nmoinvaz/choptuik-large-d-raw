## Per state

| state | D | \|F\| | pivot max | J (s) | LU (s) | sigma_1..6 | max residual |
|---|---|---|---|---|---|---|---|
| nh_D3.0200 | 3.02 | 5.6e-28 | 53.3 | 940 | 60 | 2.134e-07 2.135e-07 2.821e-07 2.864e-07 3.668e-07 4.041e-07 | 1.4e-16 |
| nh3145hr | 3.0145 | 2.4e-29 | 75.6 | 784 | 60 | 5.507e-07 5.530e-07 7.606e-07 7.638e-07 9.235e-07 9.938e-07 | 5.3e-17 |
| nh3120f | 3.012 | 1.0e-27 | 22.0 | 1284 | 61 | 8.227e-07 8.313e-07 8.324e-07 1.080e-06 1.100e-06 1.277e-06 | 3.0e-16 |
| nh3115f | 3.0115 | 1.5e-27 | 18.6 | 1314 | 61 | 7.793e-07 9.341e-07 9.450e-07 1.140e-06 1.141e-06 1.394e-06 | 2.9e-16 |
| nh31125f | 3.01125 | 5.6e-28 | 17.3 | 1420 | 47 | 7.578e-07 9.687e-07 9.728e-07 1.189e-06 1.190e-06 1.484e-06 | 2.3e-16 |
| nh3110f | 3.011 | 4.5e-28 | 27.8 | 1297 | 66 | 7.361e-07 9.829e-07 9.847e-07 1.233e-06 1.274e-06 1.562e-06 | 7.2e-17 |
| nh3109375fs | 3.0109375 | 1.9e-03 | 27.7 | 1364 | 60 | 7.306e-07 9.965e-07 9.983e-07 1.315e-06 1.324e-06 1.519e-06 | 2.3e-16 |
| nh31075fs | 3.01075 | 9.8e-03 | 19.9 | 1433 | 60 | 7.128e-07 1.062e-06 1.074e-06 1.302e-06 1.320e-06 1.514e-06 | 8.8e-17 |

## Convergence of the subspace iteration: relative change of each sigma over the last iteration (its 5 to 6)

A Ritz value only falls as the iteration goes on, so a sigma that still changes by more than 1% is an upper bound.

| state | sigma_1 | sigma_2 | sigma_3 | sigma_4 | sigma_5 | sigma_6 | not converged (> 1%) |
|---|---|---|---|---|---|---|---|
| nh_D3.0200 | 2.0e-06 | 5.0e-07 | 5.9e-06 | 9.7e-04 | 3.4e-04 | 8.2e-02 | sigma_6 |
| nh3145hr | 2.1e-05 | 2.7e-06 | 7.8e-04 | 4.9e-04 | 2.6e-03 | 1.3e-02 | sigma_6 |
| nh3120f | 9.2e-05 | 3.1e-04 | 6.7e-05 | 1.2e-03 | 1.5e-02 | 9.4e-04 | sigma_5 |
| nh3115f | 1.1e-05 | 1.3e-04 | 1.5e-05 | 3.0e-04 | 2.9e-03 | 7.7e-04 | none |
| nh31125f | 7.6e-07 | 1.7e-06 | 2.6e-04 | 3.8e-04 | 2.6e-03 | 1.8e-02 | sigma_6 |
| nh3110f | 3.7e-06 | 5.5e-04 | 1.0e-05 | 1.8e-04 | 4.2e-02 | 1.2e-03 | sigma_5 |
| nh3109375fs | 3.7e-07 | 7.8e-05 | 2.0e-05 | 4.1e-03 | 7.2e-03 | 7.0e-03 | none |
| nh31075fs | 6.4e-08 | 1.7e-05 | 4.9e-04 | 3.8e-04 | 5.0e-03 | 5.3e-04 | none |

## Vectors: top right block, its band fractions (k/M bands 0-0.5; 0.5-0.8; 0.8-0.9; 0.9-0.95; 0.95-1), the vector's Delta share, and its share of the step's norm squared

### nh_D3.0200 (D 3.02), step |dz| 5.74e-25, 0.4757 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 2.134e-07 | centre f0 (1.00) | 0.00 0.01 0.05 0.28 0.67 | 0.00 0.01 0.03 0.08 0.88 | 2.5e-23 | 5.0e-12 | 0.037 |
| 2 | 2.135e-07 | centre f0 (1.00) | 0.00 0.01 0.05 0.28 0.67 | 0.00 0.01 0.03 0.08 0.89 | 3.3e-24 | 1.8e-12 | 0.016 |
| 3 | 2.821e-07 | centre f0 (1.00) | 0.00 0.01 0.04 0.31 0.64 | 0.00 0.01 0.06 0.08 0.86 | 6.6e-24 | 2.6e-12 | 0.090 |
| 4 | 2.864e-07 | centre f0 (1.00) | 0.00 0.01 0.04 0.33 0.62 | 0.00 0.01 0.05 0.07 0.87 | 5.4e-24 | 2.3e-12 | 0.000 |
| 5 | 3.668e-07 | centre f0 (1.00) | 0.00 0.01 0.23 0.59 0.17 | 0.00 0.01 0.03 0.08 0.88 | 2.0e-26 | 1.4e-13 | 0.058 |
| 6 | 4.041e-07 | centre f0 (1.00) | 0.00 0.01 0.39 0.53 0.07 | 0.00 0.01 0.04 0.20 0.75 | 1.2e-24 | 1.1e-12 | 0.275 |

### nh3145hr (D 3.0145), step |dz| 3.13e-25, 0.3246 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 5.507e-07 | centre f0 (1.00) | 0.00 0.00 0.08 0.50 0.42 | 0.00 0.01 0.08 0.13 0.77 | 3.7e-18 | 1.9e-09 | 0.108 |
| 2 | 5.530e-07 | centre f0 (1.00) | 0.00 0.00 0.08 0.51 0.41 | 0.00 0.01 0.08 0.13 0.78 | 4.0e-19 | 6.3e-10 | 0.014 |
| 3 | 7.606e-07 | centre f0 (1.00) | 0.00 0.00 0.22 0.32 0.46 | 0.00 0.01 0.12 0.24 0.63 | 2.6e-16 | 1.6e-08 | 0.081 |
| 4 | 7.638e-07 | centre f0 (1.00) | 0.00 0.00 0.22 0.31 0.46 | 0.00 0.01 0.12 0.24 0.62 | 2.6e-15 | 5.1e-08 | 0.078 |
| 5 | 9.235e-07 | centre f0 (1.00) | 0.02 0.02 0.38 0.23 0.36 | 0.02 0.02 0.07 0.16 0.73 | 5.7e-13 | 7.5e-07 | 0.045 |
| 6 | 9.938e-07 | centre f0 (1.00) | 0.23 0.02 0.59 0.12 0.04 | 0.26 0.08 0.08 0.14 0.44 | 7.7e-12 | 2.8e-06 | 0.000 |

### nh3120f (D 3.012), step |dz| 1.17e-24, 0.7714 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 8.227e-07 | centre f0 (1.00) | 0.92 0.07 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.8e-11 | 5.3e-06 | 0.000 |
| 2 | 8.313e-07 | centre f0 (1.00) | 0.00 0.00 0.06 0.63 0.30 | 0.00 0.02 0.08 0.26 0.64 | 1.4e-15 | 3.7e-08 | 0.018 |
| 3 | 8.324e-07 | centre f0 (1.00) | 0.00 0.00 0.06 0.63 0.30 | 0.00 0.01 0.07 0.24 0.67 | 3.9e-16 | 2.0e-08 | 0.332 |
| 4 | 1.080e-06 | centre f0 (1.00) | 0.00 0.05 0.29 0.06 0.60 | 0.00 0.01 0.09 0.16 0.74 | 1.0e-18 | 1.0e-09 | 0.098 |
| 5 | 1.100e-06 | centre f0 (1.00) | 0.00 0.03 0.16 0.10 0.71 | 0.00 0.03 0.14 0.13 0.70 | 8.4e-19 | 9.2e-10 | 0.321 |
| 6 | 1.277e-06 | centre f0 (1.00) | 0.00 0.03 0.61 0.15 0.21 | 0.00 0.06 0.13 0.19 0.63 | 1.1e-17 | 3.3e-09 | 0.002 |

### nh3115f (D 3.0115), step |dz| 3.75e-22, 0.9364 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 7.793e-07 | centre f0 (1.00) | 0.92 0.08 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.7e-11 | 5.2e-06 | 0.004 |
| 2 | 9.341e-07 | centre f0 (1.00) | 0.00 0.01 0.06 0.04 0.89 | 0.00 0.02 0.07 0.13 0.77 | 2.6e-17 | 5.1e-09 | 0.396 |
| 3 | 9.450e-07 | centre f0 (1.00) | 0.00 0.01 0.06 0.04 0.88 | 0.00 0.02 0.07 0.12 0.78 | 3.0e-17 | 5.5e-09 | 0.515 |
| 4 | 1.140e-06 | centre f0 (1.00) | 0.00 0.02 0.26 0.55 0.17 | 0.00 0.03 0.07 0.30 0.60 | 5.5e-17 | 7.4e-09 | 0.014 |
| 5 | 1.141e-06 | centre f0 (1.00) | 0.00 0.02 0.29 0.52 0.16 | 0.00 0.03 0.07 0.28 0.62 | 1.0e-17 | 3.2e-09 | 0.006 |
| 6 | 1.394e-06 | centre f0 (1.00) | 0.00 0.12 0.54 0.26 0.07 | 0.00 0.05 0.19 0.27 0.49 | 8.3e-18 | 2.9e-09 | 0.001 |

### nh31125f (D 3.01125), step |dz| 3.38e-25, 0.4461 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 7.578e-07 | centre f0 (1.00) | 0.91 0.08 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.7e-11 | 5.2e-06 | 0.003 |
| 2 | 9.687e-07 | centre f0 (1.00) | 0.00 0.01 0.08 0.43 0.49 | 0.00 0.03 0.08 0.20 0.69 | 7.5e-16 | 2.7e-08 | 0.039 |
| 3 | 9.728e-07 | centre f0 (1.00) | 0.00 0.01 0.08 0.44 0.47 | 0.00 0.03 0.08 0.21 0.68 | 2.7e-16 | 1.6e-08 | 0.354 |
| 4 | 1.189e-06 | centre f0 (1.00) | 0.00 0.03 0.28 0.32 0.36 | 0.00 0.03 0.11 0.16 0.70 | 2.9e-16 | 1.7e-08 | 0.004 |
| 5 | 1.190e-06 | centre f0 (1.00) | 0.00 0.04 0.26 0.32 0.38 | 0.00 0.03 0.10 0.16 0.71 | 1.1e-15 | 3.4e-08 | 0.015 |
| 6 | 1.484e-06 | centre f0 (1.00) | 0.00 0.10 0.35 0.19 0.36 | 0.00 0.03 0.11 0.32 0.54 | 6.8e-16 | 2.6e-08 | 0.031 |

### nh3110f (D 3.011), step |dz| 2.90e-25, 0.0460 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 7.361e-07 | centre f0 (1.00) | 0.91 0.09 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.6e-11 | 5.1e-06 | 0.000 |
| 2 | 9.829e-07 | centre f0 (1.00) | 0.00 0.01 0.04 0.56 0.39 | 0.00 0.03 0.09 0.25 0.63 | 6.9e-17 | 8.3e-09 | 0.027 |
| 3 | 9.847e-07 | centre f0 (1.00) | 0.00 0.01 0.04 0.56 0.40 | 0.00 0.03 0.09 0.24 0.64 | 4.3e-15 | 6.6e-08 | 0.000 |
| 4 | 1.233e-06 | centre f0 (1.00) | 0.00 0.02 0.41 0.15 0.41 | 0.00 0.03 0.07 0.27 0.63 | 2.7e-15 | 5.2e-08 | 0.002 |
| 5 | 1.274e-06 | centre f0 (1.00) | 0.00 0.03 0.35 0.11 0.51 | 0.00 0.04 0.10 0.24 0.63 | 3.9e-15 | 6.2e-08 | 0.011 |
| 6 | 1.562e-06 | centre f0 (1.00) | 0.00 0.13 0.26 0.18 0.44 | 0.00 0.13 0.17 0.18 0.52 | 2.0e-15 | 4.5e-08 | 0.005 |

### nh3109375fs (D 3.0109375), step |dz| 2.68e+00, 0.0910 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 7.306e-07 | centre f0 (1.00) | 0.91 0.09 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.6e-11 | 5.1e-06 | 0.002 |
| 2 | 9.965e-07 | centre f0 (1.00) | 0.00 0.01 0.08 0.60 0.31 | 0.00 0.02 0.06 0.21 0.71 | 1.3e-15 | 3.6e-08 | 0.001 |
| 3 | 9.983e-07 | centre f0 (1.00) | 0.00 0.01 0.08 0.60 0.31 | 0.00 0.03 0.07 0.22 0.68 | 1.9e-14 | 1.4e-07 | 0.039 |
| 4 | 1.315e-06 | centre f0 (1.00) | 0.00 0.05 0.32 0.20 0.44 | 0.00 0.06 0.11 0.17 0.66 | 3.2e-16 | 1.8e-08 | 0.004 |
| 5 | 1.324e-06 | centre f0 (1.00) | 0.00 0.04 0.34 0.20 0.42 | 0.00 0.06 0.12 0.18 0.63 | 7.7e-17 | 8.8e-09 | 0.000 |
| 6 | 1.519e-06 | centre f0 (1.00) | 0.00 0.09 0.33 0.24 0.34 | 0.00 0.07 0.15 0.29 0.48 | 7.7e-14 | 2.8e-07 | 0.045 |

### nh31075fs (D 3.01075), step |dz| 1.05e+01, 0.0503 of it along the six

| i | sigma | top block (share) | band totals right | band totals left | Delta share right | \|Delta component\| | step share |
|---|---|---|---|---|---|---|---|
| 1 | 7.128e-07 | centre f0 (1.00) | 0.90 0.09 0.00 0.00 0.00 | 1.00 0.00 0.00 0.00 0.00 | 2.7e-11 | 5.1e-06 | 0.004 |
| 2 | 1.062e-06 | centre f0 (1.00) | 0.00 0.03 0.06 0.20 0.70 | 0.00 0.03 0.07 0.10 0.79 | 2.1e-15 | 4.6e-08 | 0.002 |
| 3 | 1.074e-06 | centre f0 (1.00) | 0.00 0.03 0.06 0.22 0.69 | 0.00 0.04 0.08 0.11 0.77 | 1.6e-15 | 4.0e-08 | 0.000 |
| 4 | 1.302e-06 | centre f0 (1.00) | 0.00 0.10 0.16 0.39 0.35 | 0.00 0.05 0.11 0.40 0.43 | 1.9e-14 | 1.4e-07 | 0.003 |
| 5 | 1.320e-06 | centre f0 (1.00) | 0.00 0.07 0.14 0.44 0.35 | 0.00 0.06 0.11 0.41 0.42 | 7.8e-14 | 2.8e-07 | 0.036 |
| 6 | 1.514e-06 | centre f0 (1.00) | 0.00 0.14 0.33 0.36 0.17 | 0.00 0.02 0.12 0.25 0.60 | 7.3e-15 | 8.6e-08 | 0.005 |

## The step dz = -J^-1 F split along the six right vectors (the six's share is of |dz|^2)

| state | D | \|F\| | max\|dz\| | \|dz\| | share along the six | max\|part along the six\| | max\|rest\| | dz Delta | part Delta | rest Delta (dz - part) | part / dz in Delta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nh_D3.0200 | 3.02 | 5.6e-28 | 1.43e-25 | 5.74e-25 | 0.4757 | 1.13e-25 | 1.28e-25 | -2.87e-32 | 2.98e-37 | -2.87e-32 | -0.00 |
| nh3145hr | 3.0145 | 2.4e-29 | 7.02e-26 | 3.13e-25 | 0.3246 | 5.95e-26 | 6.17e-26 | -7.35e-31 | 4.91e-32 | -7.84e-31 | -0.07 |
| nh3120f | 3.012 | 1.0e-27 | 4.29e-25 | 1.17e-24 | 0.7714 | n/a | 1.98e-25 | n/a | n/a | n/a | n/a |
| nh3115f | 3.0115 | 1.5e-27 | 8.40e-23 | 3.75e-22 | 0.9364 | n/a | 2.84e-23 | n/a | n/a | n/a | n/a |
| nh31125f | 3.01125 | 5.6e-28 | 8.27e-26 | 3.38e-25 | 0.4461 | n/a | 5.94e-26 | n/a | n/a | n/a | n/a |
| nh3110f | 3.011 | 4.5e-28 | 7.39e-26 | 2.90e-25 | 0.0460 | n/a | 7.39e-26 | n/a | n/a | n/a | n/a |
| nh3109375fs | 3.0109375 | 1.9e-03 | 6.15e-01 | 2.68e+00 | 0.0910 | 2.76e-01 | 5.73e-01 | 1.04e-06 | -8.82e-07 | 1.93e-06 | -0.85 |
| nh31075fs | 3.01075 | 9.8e-03 | 2.12e+00 | 1.05e+01 | 0.0503 | 8.27e-01 | 1.84e+00 | -1.56e-05 | -4.11e-06 | -1.15e-05 | 0.26 |

## The two families against D (converged states; low-k: bands 0-0.8 hold >= 0.9 of the right vector; high-k: the rest)

| D | state | low-k sigma (those in the six) | high-k sigma a | high-k sigma b | sigma_6 (the six end here) | high a ratio to the next lower D, per 2.5e-4 | high b ratio | low ratio |
|---|---|---|---|---|---|---|---|---|
| 3.02000 | nh_D3.0200 | none (above sigma_6) | 2.134e-07 | 2.135e-07 | 4.041e-07 | 0.9578 | 0.9577 |  |
| 3.01450 | nh3145hr | none (above sigma_6) | 5.507e-07 | 5.530e-07 | 9.938e-07 | 0.9597 | 0.9599 |  |
| 3.01200 | nh3120f | 8.227e-07 | 8.313e-07 | 8.324e-07 | 1.277e-06 | 0.9434 | 0.9386 | 1.0274 |
| 3.01150 | nh3115f | 7.793e-07 | 9.341e-07 | 9.450e-07 | 1.394e-06 | 0.9643 | 0.9714 | 1.0285 |
| 3.01125 | nh31125f | 7.578e-07 | 9.687e-07 | 9.728e-07 | 1.484e-06 | 0.9856 | 0.9879 | 1.0294 |
| 3.01100 | nh3110f | 7.361e-07 | 9.829e-07 | 9.847e-07 | 1.562e-06 |  |  |  |

## sigma_1 and sigma_2 by rank against D (the six smallest, the families mixed)

| D | state | sigma_1 | sigma_2 | sigma_1 ratio to the next lower D, per 2.5e-4 | sigma_2 ratio |
|---|---|---|---|---|---|
| 3.02000 | nh_D3.0200 | 2.1340e-07 | 2.1354e-07 | 0.9578 | 0.9577 |
| 3.01450 | nh3145hr | 5.5068e-07 | 5.5303e-07 | 0.9607 | 0.9601 |
| 3.01200 | nh3120f | 8.2268e-07 | 8.3129e-07 | 1.0274 | 0.9434 |
| 3.01150 | nh3115f | 7.7934e-07 | 9.3410e-07 | 1.0285 | 0.9643 |
| 3.01125 | nh31125f | 7.5776e-07 | 9.6872e-07 | 1.0294 | 0.9856 |
| 3.01100 | nh3110f | 7.3614e-07 | 9.8289e-07 | | |

Floors: planted sigma_1 (control) 1.62e-15, eps max pivot 1.68e-14, 1e3 eps max pivot 1.68e-11

## Fits of sigma against D (la.polyfit, degree 1, spread over fit choices, not an error bar), and the D where each reaches a floor

| family and set | quantity | model | slope | value at D 3.0109 | D at planted floor | D at 1e3 eps max pivot |
|---|---|---|---|---|---|---|
| low-k, states with it (4) | lowest low-k | straight | 8.654e-05 | 7.275e-07 | 3.0025 | 3.0025 |
| low-k, states with it (4) | lowest low-k | log | 1.109e+02 | 7.286e-07 | 2.8313 | 2.9146 |
| low-k, D <= 3.0115 (3) | lowest low-k | straight | 8.640e-05 | 7.275e-07 | 3.0025 | 3.0025 |
| low-k, D <= 3.0115 (3) | lowest low-k | log | 1.140e+02 | 7.279e-07 | 2.8362 | 2.9173 |
| high-k, all converged (6) | high a | straight | -8.653e-05 | 9.610e-07 | 3.0220 | 3.0220 |
| high-k, all converged (6) | high a | log | -1.715e+02 | 1.017e-06 | 3.1290 | 3.0751 |
| high-k, all converged (6) | high b | straight | -8.705e-05 | 9.657e-07 | 3.0220 | 3.0220 |
| high-k, all converged (6) | high b | log | -1.720e+02 | 1.023e-06 | 3.1287 | 3.0750 |
| high-k, D >= 3.012 (3) | high a | straight | -7.462e-05 | 8.751e-07 | 3.0226 | 3.0226 |
| high-k, D >= 3.012 (3) | high a | log | -1.704e+02 | 1.008e-06 | 3.1297 | 3.0755 |
| high-k, D <= 3.012 (4) | high a | straight | -1.566e-04 | 1.013e-06 | 3.0174 | 3.0174 |
| high-k, D <= 3.012 (4) | high a | log | -1.731e+02 | 1.018e-06 | 3.1279 | 3.0745 |

## The high-k fits against each state they were fitted to (fit / measured of sigma a, the six converged states)

| D | measured high a | straight fit / measured | log fit / measured |
|---|---|---|---|
| 3.02000 | 2.134e-07 | 0.813 | 1.001 |
| 3.01450 | 5.507e-07 | 1.179 | 0.996 |
| 3.01200 | 8.313e-07 | 1.042 | 1.013 |
| 3.01150 | 9.341e-07 | 0.973 | 0.983 |
| 3.01125 | 9.687e-07 | 0.961 | 0.989 |
| 3.01100 | 9.829e-07 | 0.969 | 1.018 |

## Plan dependence at D 3.0110 (sigma in 1e-7; the two plans solve the same equations at the same D)

nh3110f is the fresh-plan state (replan_all, 2013 tilted steps at the D 3.0109375 start), nh3110r is dh610's stored-plan converged state replanned at the state (1766 tilted steps, \|F\| 8.76e-28 as in their scan). Columns 6 and 7 are the ratios of mine on nh3110r to dh610's on nh3110r, and of mine on nh3110f to nh3110r. sigma_5 and sigma_6 are my 6-iteration upper bounds.

| i | mine, nh3110f | mine, nh3110r | dh610's, nhd3110r | top right block, nh3110r | mine nh3110r / dh610 | mine nh3110f / nh3110r |
|---|---|---|---|---|---|---|
| 1 | 7.3614 | 7.3613 | 7.3613 | centre f0 | 1.0000 | 1.0000 |
| 2 | 9.8289 | 9.1847 | 9.1846 | centre f0 | 1.0000 | 1.0701 |
| 3 | 9.8471 | 9.2017 | 9.2017 | centre f0 | 1.0000 | 1.0701 |
| 4 | 12.3252 | 12.0700 | 12.0648 | centre f0 | 1.0004 | 1.0211 |
| 5 | 12.7426 | 12.4109 | 12.1860 | centre f0 | 1.0185 | 1.0267 |
| 6 | 15.6225 | 15.4657 | 15.3714 | centre f0 | 1.0061 | 1.0101 |

sigma_1 to sigma_4 of the two scans agree to 4 digits on the same state, so the code and the hp revision (mine b9064340b plus the step-field patch, theirs 50a92af3) are not the cause of the doublet's difference; the plan is.

## D 3.010875: dh610's scan of the walk's start state (\|F\| 4.1e-3, 1858 tilted steps) and mine interpolated between nh31075fs (D 3.010750) and nh3109375fs (D 3.0109375), both start states on their own plans (sigma in 1e-7)

| i | mine, interpolated | dh610's nhd310875s | mine / dh610 |
|---|---|---|---|
| 1 | 7.2465 | 7.2488 | 0.9997 |
| 2 | 10.1825 | 8.1988 | 1.2419 |
| 3 | 10.2366 | 8.2584 | 1.2395 |
| 4 | 13.1108 | 12.9023 | 1.0162 |
| 5 | 13.2281 | 12.9429 | 1.0220 |
| 6 | 15.1702 | 14.8319 | 1.0228 |

