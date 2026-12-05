#### noise 0.15σ, ζ_s = 1.000: points with q_max > 10 and a planted error above 1e-14

5+0i: q 31.57, max err 1.20e-12

#### noise 0.15σ, ζ_s = 1.000: median err K 48 / median spread and median err K 56 / median spread at the step-2 points

| D | err48 / spread | err56 / spread | median spread |
|---|---|---|---|
| 10 + 1e-6 i | 4.47 | 4.23 | 6.53e-18 |
| 10 + 0.25 i | 1.16 | 1.13 | 4.22e-17 |
| 10 + 0.5 i | 1.03 | 1.01 | 1.06e-16 |
| 10 + 1 i | 0.827 | 1.12 | 4.76e-16 |
| 10 + 2 i | 0.473 | 1.31 | 9.29e-15 |
| 5 + 1 i | 0.189 | 0.754 | 1.78e-10 |
| 20 + 1 i | 0.752 | 1.01 | 2.95e-17 |

#### noise 1.0σ, ζ_s = 1.000: points with q_max > 10 and a planted error above 1e-14

5+0i: q 38.33, max err 7.97e-12

#### noise 1.0σ, ζ_s = 1.000: median err K 48 / median spread and median err K 56 / median spread at the step-2 points

| D | err48 / spread | err56 / spread | median spread |
|---|---|---|---|
| 10 + 1e-6 i | 4.7 | 4.44 | 4.15e-17 |
| 10 + 0.25 i | 1.18 | 1.14 | 2.79e-16 |
| 10 + 0.5 i | 1.04 | 1.01 | 7.05e-16 |
| 10 + 1 i | 0.821 | 1.12 | 3.18e-15 |
| 10 + 2 i | 0.47 | 1.32 | 6.17e-14 |
| 5 + 1 i | 0.193 | 0.754 | 1.19e-09 |
| 20 + 1 i | 0.756 | 1.02 | 1.95e-16 |

#### sensitivity to ζ_s: max over all step-2 and grid points of |log10(err56_med(1.001) / err56_med(1.000))| and the same for the spread, per noise level

| noise | err K 48 | err K 56 | spread |
|---|---|---|---|
| 0.0σ | 0.07 | 0.08 | 0.07 |
| 0.15σ | 0.00 | 0.00 | 0.00 |
| 1.0σ | 0.00 | 0.00 | 0.00 |