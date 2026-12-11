## A. `noerr` and other weightings (real rows, windows 0.05 to 0.7)

| weighting | window | n | verdict | LOO finite | LOO power | ratio | LOO finite / n |
|---|---|---|---|---|---|---|---|
| R | 0.05 | 39 | finite | 983.9 | 7.949e+09 | 1.238e-07 | 25.2 |
| R | 0.1 | 46 | finite | 8.831e+06 | 1.233e+12 | 7.163e-06 | 1.92e+05 |
| R | 0.2 | 52 | finite | 1.419e+09 | 2.179e+14 | 6.513e-06 | 2.73e+07 |
| R | 0.4 | 56 | finite | 2.776e+10 | 3.026e+15 | 9.174e-06 | 4.96e+08 |
| R | 0.7 | 66 | finite | 1.138e+09 | 1.352e+14 | 8.413e-06 | 1.72e+07 |
| C | 0.05 | 39 | finite | 12.69 | 5.193e+04 | 0.0002444 | 0.325 |
| C | 0.1 | 46 | finite | 1915 | 8.242e+08 | 2.323e-06 | 41.6 |
| C | 0.2 | 52 | finite | 3.898e+06 | 1.53e+12 | 2.548e-06 | 7.5e+04 |
| C | 0.4 | 56 | finite | 1.097e+08 | 7.058e+13 | 1.554e-06 | 1.96e+06 |
| C | 0.7 | 66 | finite | 2.987e+06 | 3.441e+12 | 8.682e-07 | 4.53e+04 |
| S | 0.05 | 39 | finite | 2.272 | 4173 | 0.0005444 | 0.0582 |
| S | 0.1 | 46 | finite | 8.351 | 9.779e+07 | 8.539e-08 | 0.182 |
| S | 0.2 | 52 | finite | 4.214e+05 | 7.059e+11 | 5.97e-07 | 8.1e+03 |
| S | 0.4 | 56 | finite | 5.425e+07 | 4.208e+13 | 1.289e-06 | 9.69e+05 |
| S | 0.7 | 66 | finite | 1.823e+06 | 1.595e+12 | 1.143e-06 | 2.76e+04 |
| noerr | 0.05 | 39 | finite | 2.206e-05 | 123.7 | 1.783e-07 | 5.66e-07 |
| noerr | 0.1 | 46 | finite | 0.08781 | 1.618e+04 | 5.427e-06 | 0.00191 |
| noerr | 0.2 | 52 | finite | 14.23 | 1.405e+06 | 1.013e-05 | 0.274 |
| noerr | 0.4 | 56 | finite | 257.1 | 2.315e+07 | 1.111e-05 | 4.59 |
| noerr | 0.7 | 66 | finite | 14.37 | 1.723e+06 | 8.343e-06 | 0.218 |
| sigpow_-1_1e-6 | 0.05 | 39 | finite | 1.013e-05 | 23.04 | 4.398e-07 | 2.6e-07 |
| sigpow_-1_1e-6 | 0.1 | 46 | finite | 0.02568 | 650 | 3.95e-05 | 0.000558 |
| sigpow_-1_1e-6 | 0.2 | 52 | finite | 3.549 | 2.678e+05 | 1.325e-05 | 0.0682 |
| sigpow_-1_1e-6 | 0.4 | 56 | finite | 39.96 | 2.048e+06 | 1.952e-05 | 0.714 |
| sigpow_-1_1e-6 | 0.7 | 66 | finite | 0.1248 | 1.715e+04 | 7.276e-06 | 0.00189 |
| sigpow_0_1e-3 | 0.05 | 39 | finite | 2.206e-11 | 0.0001237 | 1.783e-07 | 5.66e-13 |
| sigpow_0_1e-3 | 0.1 | 46 | finite | 8.781e-08 | 0.01618 | 5.427e-06 | 1.91e-09 |
| sigpow_0_1e-3 | 0.2 | 52 | finite | 1.423e-05 | 1.405 | 1.013e-05 | 2.74e-07 |
| sigpow_0_1e-3 | 0.4 | 56 | finite | 0.0002571 | 23.15 | 1.111e-05 | 4.59e-06 |
| sigpow_0_1e-3 | 0.7 | 66 | finite | 1.437e-05 | 1.723 | 8.343e-06 | 2.18e-07 |
| sigpow_1_1e-6 | 0.05 | 39 | finite | 0.0001944 | 548.4 | 3.545e-07 | 4.99e-06 |
| sigpow_1_1e-6 | 0.1 | 46 | finite | 0.2528 | 1.387e+04 | 1.822e-05 | 0.0055 |
| sigpow_1_1e-6 | 0.2 | 52 | finite | 65.96 | 1.001e+07 | 6.589e-06 | 1.27 |
| sigpow_1_1e-6 | 0.4 | 56 | finite | 3234 | 3.675e+08 | 8.801e-06 | 57.8 |
| sigpow_1_1e-6 | 0.7 | 66 | finite | 1630 | 2.196e+08 | 7.423e-06 | 24.7 |

A1, ratio at sigma 1e-6 against 1e-3 (relative difference): 0.05: 3.99e-08, 0.1: 5.04e-08, 0.2: 2.94e-07, 0.4: 2.56e-07, 0.7: 1.73e-07; pass bar 1e-6: PASS
A1 mutant (sigma proportional to eps), relative change of the ratio: 0.05: 9.88e-01, 0.1: 2.36e+00, 0.2: 3.49e-01, 0.4: 2.08e-01, 0.7: 1.10e-01; fires (> 1e-3 in some window): YES

A2/A3, every weighting and window: finite-class LOO at most 2n (noise level) and the verdict there:
- R: at noise level in windows none; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- C: at noise level in windows ['0.05']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- S: at noise level in windows ['0.05', '0.1']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- noerr: at noise level in windows ['0.05', '0.1', '0.2', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_-1_1e-6: at noise level in windows ['0.05', '0.1', '0.2', '0.4', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_0_1e-3: at noise level in windows ['0.05', '0.1', '0.2', '0.4', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_1_1e-6: at noise level in windows ['0.05', '0.1', '0.2']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite

## B. Verdict-flip controls

| control | seed | verdict word | cells finite / power / undecided | planted identification F / P / Q per window | pass |
|---|---|---|---|---|---|
| truth P | 1 | **undecided** | 2 / 11 / 2 | 0.05: 0.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.31/0.24; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | FAIL |
| truth P | 2 | **undecided** | 2 / 11 / 2 | 0.05: 0.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.31/0.27; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | FAIL |
| truth P | 3 | **undecided** | 2 / 11 / 2 | 0.05: 0.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.31/0.16; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | FAIL |
| truth finite | 1 | **finite** | 15 / 0 / 0 | 0.05: 1.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |
| truth finite | 2 | **finite** | 15 / 0 / 0 | 0.05: 1.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |
| truth finite | 3 | **finite** | 15 / 0 / 0 | 0.05: 1.00/1.00/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |

Per window (model C):
- truth P seed 1 window 0.05: truth P K 6; model C verdict power, n 39, best LOO / n: F 0.746, P 0.0399, Q 122, L 0.839; cells R/C/S: ['undecided', 'power', 'finite']
- truth P seed 1 window 0.1: truth P K 6; model C verdict power, n 46, best LOO / n: F 7.35e+05, P 3.5, Q 5.85e+06, L 3.97e+04; cells R/C/S: ['finite', 'power', 'power']
- truth P seed 1 window 0.2: truth P K 5; model C verdict power, n 52, best LOO / n: F 7.59e+07, P 0.204, Q 5.64, L 9.56e+05; cells R/C/S: ['undecided', 'power', 'power']
- truth P seed 1 window 0.4: truth P K 6; model C verdict power, n 56, best LOO / n: F 4.97e+09, P 0.977, Q 4.79e+10, L 9.5e+08; cells R/C/S: ['power', 'power', 'power']
- truth P seed 1 window 0.7: truth P K 6; model C verdict power, n 66, best LOO / n: F 4.34e+09, P 0.02, Q 3.73e+10, L 6.46e+08; cells R/C/S: ['power', 'power', 'power']
- truth P seed 2 window 0.05: truth P K 6; model C verdict undecided, n 39, best LOO / n: F 3.38, P 0.724, Q 148, L 0.911; cells R/C/S: ['undecided', 'undecided', 'finite']
- truth P seed 2 window 0.1: truth P K 6; model C verdict power, n 46, best LOO / n: F 7.33e+05, P 1.33, Q 5.85e+06, L 3.94e+04; cells R/C/S: ['finite', 'power', 'power']
- truth P seed 2 window 0.2: truth P K 5; model C verdict power, n 52, best LOO / n: F 7.59e+07, P 0.167, Q 0.626, L 9.74e+05; cells R/C/S: ['power', 'power', 'power']
- truth P seed 2 window 0.4: truth P K 6; model C verdict power, n 56, best LOO / n: F 4.97e+09, P 3.77, Q 4.79e+10, L 9.5e+08; cells R/C/S: ['power', 'power', 'power']
- truth P seed 2 window 0.7: truth P K 6; model C verdict power, n 66, best LOO / n: F 4.34e+09, P 0.0148, Q 3.73e+10, L 6.46e+08; cells R/C/S: ['power', 'power', 'power']
- truth P seed 3 window 0.05: truth P K 6; model C verdict finite, n 39, best LOO / n: F 2.46, P 0.638, Q 148, L 0.248; cells R/C/S: ['undecided', 'finite', 'finite']
- truth P seed 3 window 0.1: truth P K 6; model C verdict power, n 46, best LOO / n: F 7.34e+05, P 9.21, Q 5.85e+06, L 3.95e+04; cells R/C/S: ['undecided', 'power', 'power']
- truth P seed 3 window 0.2: truth P K 5; model C verdict power, n 52, best LOO / n: F 7.6e+07, P 0.46, Q 2.41, L 9.42e+05; cells R/C/S: ['power', 'power', 'power']
- truth P seed 3 window 0.4: truth P K 6; model C verdict power, n 56, best LOO / n: F 4.97e+09, P 1.73, Q 4.79e+10, L 9.5e+08; cells R/C/S: ['power', 'power', 'power']
- truth P seed 3 window 0.7: truth P K 6; model C verdict power, n 66, best LOO / n: F 4.34e+09, P 0.0313, Q 3.73e+10, L 6.46e+08; cells R/C/S: ['power', 'power', 'power']
- truth finite seed 1 window 0.05: truth L K 6; model C verdict finite, n 39, best LOO / n: F 0.251, P 1.38e+03, Q 194, L 0.0262; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.1: truth L K 8; model C verdict finite, n 46, best LOO / n: F 2.33e+04, P 1.79e+07, Q 1.39e+06, L 10.6; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.2: truth L K 8; model C verdict finite, n 52, best LOO / n: F 9.34e+06, P 2.94e+10, Q 7.36e+08, L 6.72; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.4: truth L K 8; model C verdict finite, n 56, best LOO / n: F 2.71e+08, P 1.26e+12, Q 1.81e+10, L 0.464; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.7: truth L K 8; model C verdict finite, n 66, best LOO / n: F 1.01e+07, P 5.21e+10, Q 9.12e+08, L 0.0231; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.05: truth L K 6; model C verdict finite, n 39, best LOO / n: F 2.59, P 1.39e+03, Q 159, L 0.0566; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.1: truth L K 8; model C verdict finite, n 46, best LOO / n: F 2.26e+04, P 1.79e+07, Q 1.39e+06, L 0.0295; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.2: truth L K 8; model C verdict finite, n 52, best LOO / n: F 9.34e+06, P 2.94e+10, Q 7.36e+08, L 24.3; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.4: truth L K 8; model C verdict finite, n 56, best LOO / n: F 2.71e+08, P 1.26e+12, Q 1.81e+10, L 38.1; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.7: truth L K 8; model C verdict finite, n 66, best LOO / n: F 1.01e+07, P 5.21e+10, Q 9.12e+08, L 0.0157; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.05: truth L K 6; model C verdict finite, n 39, best LOO / n: F 1.43, P 1.38e+03, Q 160, L 0.025; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.1: truth L K 8; model C verdict finite, n 46, best LOO / n: F 2.12e+04, P 1.79e+07, Q 1.4e+06, L 13.1; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.2: truth L K 8; model C verdict finite, n 52, best LOO / n: F 9.32e+06, P 2.94e+10, Q 7.36e+08, L 56.2; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.4: truth L K 8; model C verdict finite, n 56, best LOO / n: F 2.71e+08, P 1.26e+12, Q 1.81e+10, L 8.99; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.7: truth L K 8; model C verdict finite, n 66, best LOO / n: F 1.01e+07, P 5.21e+10, Q 9.12e+08, L 0.03; cells R/C/S: ['finite', 'finite', 'finite']
