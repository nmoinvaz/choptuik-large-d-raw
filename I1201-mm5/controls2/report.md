## A. `noerr` and other weightings (real rows, windows 0.05 to 0.7)

| weighting | window | n | verdict | LOO finite | LOO power | ratio | LOO finite / n |
|---|---|---|---|---|---|---|---|
| R | 0.05 | 25 | finite | 31.73 | 2.481e+07 | 1.279e-06 | 1.27 |
| R | 0.1 | 32 | finite | 4.948e+04 | 7.396e+10 | 6.69e-07 | 1.55e+03 |
| R | 0.2 | 38 | finite | 6.741e+07 | 2.903e+13 | 2.322e-06 | 1.77e+06 |
| R | 0.4 | 42 | finite | 2.216e+09 | 8.195e+14 | 2.704e-06 | 5.28e+07 |
| R | 0.7 | 52 | finite | 1.048e+08 | 3.476e+13 | 3.014e-06 | 2.01e+06 |
| C | 0.05 | 25 | finite | 20.17 | 1561 | 0.01292 | 0.807 |
| C | 0.1 | 32 | finite | 108.6 | 9.253e+08 | 1.174e-07 | 3.39 |
| C | 0.2 | 38 | finite | 3.023e+06 | 2.092e+12 | 1.445e-06 | 7.96e+04 |
| C | 0.4 | 42 | finite | 1.441e+08 | 9.41e+13 | 1.531e-06 | 3.43e+06 |
| C | 0.7 | 52 | finite | 3.787e+06 | 4.367e+12 | 8.672e-07 | 7.28e+04 |
| S | 0.05 | 25 | finite | 5.036 | 1637 | 0.003076 | 0.201 |
| S | 0.1 | 32 | finite | 89.87 | 1.403e+08 | 6.405e-07 | 2.81 |
| S | 0.2 | 38 | finite | 5.736e+05 | 9.66e+11 | 5.938e-07 | 1.51e+04 |
| S | 0.4 | 42 | finite | 7.233e+07 | 5.611e+13 | 1.289e-06 | 1.72e+06 |
| S | 0.7 | 52 | finite | 2.313e+06 | 2.024e+12 | 1.143e-06 | 4.45e+04 |
| noerr | 0.05 | 25 | finite | 3.159e-05 | 0.1211 | 0.0002609 | 1.26e-06 |
| noerr | 0.1 | 32 | finite | 7.935e-05 | 669.3 | 1.186e-07 | 2.48e-06 |
| noerr | 0.2 | 38 | finite | 0.5223 | 2.314e+05 | 2.257e-06 | 0.0137 |
| noerr | 0.4 | 42 | finite | 25.93 | 6.505e+06 | 3.986e-06 | 0.617 |
| noerr | 0.7 | 52 | finite | 1.465 | 4.061e+05 | 3.607e-06 | 0.0282 |
| sigpow_-1_1e-6 | 0.05 | 25 | finite | 1.398e-05 | 0.03231 | 0.0004328 | 5.59e-07 |
| sigpow_-1_1e-6 | 0.1 | 32 | finite | 3.014e-05 | 310.2 | 9.719e-08 | 9.42e-07 |
| sigpow_-1_1e-6 | 0.2 | 38 | finite | 0.228 | 8.569e+04 | 2.661e-06 | 0.006 |
| sigpow_-1_1e-6 | 0.4 | 42 | finite | 6.058 | 9.484e+05 | 6.388e-06 | 0.144 |
| sigpow_-1_1e-6 | 0.7 | 52 | finite | 0.02345 | 7031 | 3.335e-06 | 0.000451 |
| sigpow_0_1e-3 | 0.05 | 25 | finite | 3.159e-11 | 1.211e-07 | 0.0002609 | 1.26e-12 |
| sigpow_0_1e-3 | 0.1 | 32 | finite | 7.935e-11 | 0.0006693 | 1.186e-07 | 2.48e-12 |
| sigpow_0_1e-3 | 0.2 | 38 | finite | 5.223e-07 | 0.2314 | 2.257e-06 | 1.37e-08 |
| sigpow_0_1e-3 | 0.4 | 42 | finite | 2.593e-05 | 6.505 | 3.986e-06 | 6.17e-07 |
| sigpow_0_1e-3 | 0.7 | 52 | finite | 1.465e-06 | 0.4061 | 3.607e-06 | 2.82e-08 |
| sigpow_1_1e-6 | 0.05 | 25 | finite | 0.0002049 | 0.5173 | 0.0003962 | 8.2e-06 |
| sigpow_1_1e-6 | 0.1 | 32 | finite | 0.002968 | 1641 | 1.809e-06 | 9.27e-05 |
| sigpow_1_1e-6 | 0.2 | 38 | finite | 1.301 | 8.31e+05 | 1.565e-06 | 0.0342 |
| sigpow_1_1e-6 | 0.4 | 42 | finite | 104 | 5.427e+07 | 1.917e-06 | 2.48 |
| sigpow_1_1e-6 | 0.7 | 52 | finite | 142.6 | 3.265e+07 | 4.369e-06 | 2.74 |

A1, ratio at sigma 1e-6 against 1e-3 (relative difference): 0.05: 2.65e-05, 0.1: 4.77e-06, 0.2: 7.24e-07, 0.4: 3.86e-07, 0.7: 2.67e-10; pass bar 1e-6: FAIL
A1 mutant (sigma proportional to eps), relative change of the ratio: 0.05: 5.19e-01, 0.1: 1.43e+01, 0.2: 3.07e-01, 0.4: 5.19e-01, 0.7: 2.11e-01; fires (> 1e-3 in some window): YES

A2/A3, every weighting and window: finite-class LOO at most 2n (noise level) and the verdict there:
- R: at noise level in windows ['0.05']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- C: at noise level in windows ['0.05']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- S: at noise level in windows ['0.05']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- noerr: at noise level in windows ['0.05', '0.1', '0.2', '0.4', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_-1_1e-6: at noise level in windows ['0.05', '0.1', '0.2', '0.4', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_0_1e-3: at noise level in windows ['0.05', '0.1', '0.2', '0.4', '0.7']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite
- sigpow_1_1e-6: at noise level in windows ['0.05', '0.1', '0.2']; verdicts 0.05: finite, 0.1: finite, 0.2: finite, 0.4: finite, 0.7: finite

## B. Verdict-flip controls

| control | seed | verdict word | cells finite / power / undecided | planted identification F / P / Q per window | pass |
|---|---|---|---|---|---|
| truth P | 1 | **power** | 3 / 10 / 2 | 0.05: 0.01/0.96/0.92; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.09/0.54; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |
| truth P | 2 | **undecided** | 3 / 10 / 2 | 0.05: 0.80/0.93/0.79; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.33/0.11; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | FAIL |
| truth P | 3 | **undecided** | 3 / 10 / 2 | 0.05: 0.73/0.93/0.86; 0.1: 1.00/1.00/1.00; 0.2: 1.00/0.33/0.15; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | FAIL |
| truth finite | 1 | **finite** | 15 / 0 / 0 | 0.05: 1.00/0.93/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |
| truth finite | 2 | **finite** | 15 / 0 / 0 | 0.05: 1.00/0.93/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |
| truth finite | 3 | **finite** | 15 / 0 / 0 | 0.05: 1.00/0.93/1.00; 0.1: 1.00/1.00/1.00; 0.2: 1.00/1.00/1.00; 0.4: 1.00/1.00/1.00; 0.7: 1.00/1.00/1.00 | PASS |

Per window (model C):
- truth P seed 1 window 0.05: truth P K 6; model C verdict power, n 25, best LOO / n: F 4.05, P 0.157, Q 28.9, L 1.12; cells R/C/S: ['finite', 'power', 'finite']
- truth P seed 1 window 0.1: truth P K 6; model C verdict power, n 32, best LOO / n: F 1.36e+06, P 47, Q 1.09e+07, L 9.44e+04; cells R/C/S: ['finite', 'power', 'power']
- truth P seed 1 window 0.2: truth P K 5; model C verdict power, n 38, best LOO / n: F 1.37e+08, P 0.661, Q 1.99, L 1.91e+06; cells R/C/S: ['undecided', 'power', 'undecided']
- truth P seed 1 window 0.4: truth P K 6; model C verdict power, n 42, best LOO / n: F 8.84e+09, P 0.872, Q 8.52e+10, L 1.69e+09; cells R/C/S: ['power', 'power', 'power']
- truth P seed 1 window 0.7: truth P K 6; model C verdict power, n 52, best LOO / n: F 6.99e+09, P 0.0173, Q 6.01e+10, L 1.04e+09; cells R/C/S: ['power', 'power', 'power']
- truth P seed 2 window 0.05: truth P K 6; model C verdict undecided, n 25, best LOO / n: F 3.29, P 3.15, Q 54.4, L 5.43; cells R/C/S: ['finite', 'undecided', 'finite']
- truth P seed 2 window 0.1: truth P K 6; model C verdict power, n 32, best LOO / n: F 1.36e+06, P 8.19, Q 1.09e+07, L 9.38e+04; cells R/C/S: ['finite', 'power', 'power']
- truth P seed 2 window 0.2: truth P K 5; model C verdict power, n 38, best LOO / n: F 1.37e+08, P 0.783, Q 20.6, L 1.94e+06; cells R/C/S: ['undecided', 'power', 'power']
- truth P seed 2 window 0.4: truth P K 6; model C verdict power, n 42, best LOO / n: F 8.84e+09, P 5.67, Q 8.52e+10, L 1.69e+09; cells R/C/S: ['power', 'power', 'power']
- truth P seed 2 window 0.7: truth P K 6; model C verdict power, n 52, best LOO / n: F 6.99e+09, P 0.0199, Q 6.01e+10, L 1.04e+09; cells R/C/S: ['power', 'power', 'power']
- truth P seed 3 window 0.05: truth P K 6; model C verdict finite, n 25, best LOO / n: F 3.5, P 8.53, Q 52.7, L 9.98; cells R/C/S: ['finite', 'finite', 'finite']
- truth P seed 3 window 0.1: truth P K 6; model C verdict power, n 32, best LOO / n: F 1.36e+06, P 0.24, Q 1.09e+07, L 9.36e+04; cells R/C/S: ['undecided', 'power', 'power']
- truth P seed 3 window 0.2: truth P K 5; model C verdict power, n 38, best LOO / n: F 1.37e+08, P 0.0569, Q 2.98, L 1.97e+06; cells R/C/S: ['undecided', 'power', 'power']
- truth P seed 3 window 0.4: truth P K 6; model C verdict power, n 42, best LOO / n: F 8.84e+09, P 2.13, Q 8.52e+10, L 1.69e+09; cells R/C/S: ['power', 'power', 'power']
- truth P seed 3 window 0.7: truth P K 6; model C verdict power, n 52, best LOO / n: F 6.99e+09, P 0.0248, Q 6.01e+10, L 1.04e+09; cells R/C/S: ['power', 'power', 'power']
- truth finite seed 1 window 0.05: truth L K 5; model C verdict finite, n 25, best LOO / n: F 0.809, P 45.9, Q 28.5, L 0.0649; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.1: truth L K 8; model C verdict finite, n 32, best LOO / n: F 1.58e+04, P 2.88e+07, Q 2.06e+06, L 1.9; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.2: truth L K 8; model C verdict finite, n 38, best LOO / n: F 1.62e+07, P 5.51e+10, Q 1.38e+09, L 224; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.4: truth L K 8; model C verdict finite, n 42, best LOO / n: F 4.81e+08, P 2.24e+12, Q 3.22e+10, L 1.19; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 1 window 0.7: truth L K 8; model C verdict finite, n 52, best LOO / n: F 1.63e+07, P 8.4e+10, Q 1.47e+09, L 0.0196; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.05: truth L K 5; model C verdict finite, n 25, best LOO / n: F 0.229, P 83.4, Q 14.2, L 0.556; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.1: truth L K 8; model C verdict finite, n 32, best LOO / n: F 1.42e+04, P 2.89e+07, Q 2.07e+06, L 0.287; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.2: truth L K 8; model C verdict finite, n 38, best LOO / n: F 1.61e+07, P 5.51e+10, Q 1.38e+09, L 22.3; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.4: truth L K 8; model C verdict finite, n 42, best LOO / n: F 4.81e+08, P 2.24e+12, Q 3.22e+10, L 5.61; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 2 window 0.7: truth L K 8; model C verdict finite, n 52, best LOO / n: F 1.63e+07, P 8.4e+10, Q 1.47e+09, L 0.0215; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.05: truth L K 5; model C verdict finite, n 25, best LOO / n: F 1.82, P 79.1, Q 4.58, L 0.904; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.1: truth L K 8; model C verdict finite, n 32, best LOO / n: F 1.31e+04, P 2.89e+07, Q 2.08e+06, L 118; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.2: truth L K 8; model C verdict finite, n 38, best LOO / n: F 1.62e+07, P 5.51e+10, Q 1.38e+09, L 17; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.4: truth L K 8; model C verdict finite, n 42, best LOO / n: F 4.81e+08, P 2.24e+12, Q 3.22e+10, L 1.47; cells R/C/S: ['finite', 'finite', 'finite']
- truth finite seed 3 window 0.7: truth L K 8; model C verdict finite, n 52, best LOO / n: F 1.63e+07, P 8.4e+10, Q 1.47e+09, L 0.024; cells R/C/S: ['finite', 'finite', 'finite']
