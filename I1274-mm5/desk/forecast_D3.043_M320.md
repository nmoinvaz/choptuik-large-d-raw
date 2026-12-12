# Forecast, D 3.043, M 320, sigma 6.3861 (written 2026-12-12 11:03 UTC, before the main run; lane B, 8 threads)

Basis: D 3.04 M 320 on 10 threads beside a 6-thread lift took factor 5327 s (forecast 2865: missed high; the measured
ratio to t128 was 13.9, not 7.5). Lane B has 8 threads and runs beside lane A's 10 threads, so the factor is scaled
up by 10/8 for threads and kept for the shared memory bandwidth (the lift is gone, lane A is not yet running a solve).
Guard 0.5 (the added jobs; the original six keep 1.0).

| quantity | forecast | range |
|---|---|---|
| factor seconds | 6000 s | 4500 to 9500 |
| peak memory (max RSS) | 2.0 GB | 1.5 to 3.5 |
| steps | 4 | 3 to 6 (sigma is 0.004 to 0.03 off) |
| seconds per step | 70 s | 40 to 200 |
| whole run | 6400 s | 4900 to 10000 |
| lam | 6.386 | 6.375 to 6.400 |

lam: ln lam linear in ln(D - 3) through the two nearest readings, D 3.044375 (6.331729148, stored root) and D 3.04
(6.512923674, this machine), slope -0.27183, at D 3.043. D 3.043 lies between them, so the interpolation is tight;
dh610's forecast was 6.39 (6.36 to 6.46). Pass bars: last |dlam| at most 1e-13 |lam|, residual at most 1e-15, lam within
0.5 of sigma (5.8861 to 6.8861).
