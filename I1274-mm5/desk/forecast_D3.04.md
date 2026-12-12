# Forecast, D 3.04, M 320, sigma 6.45 (written 2026-12-12 09:09 UTC, before the main run)

Basis: the pilot's block factor t128 = 382.4 s on 10 threads, peak RSS 0.567 GB (5 s samples), 3 steps of 12 to 19 s,
from sigma 7e-5 off the root. The task's ratios: M 320 about 7.5 x t128. The 6-thread lift beside this run shares the
memory bandwidth, which is why the range is skewed up.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 2865 s (7.5 x 382.4) | 2300 to 4600 |
| peak memory (max RSS) | 2.0 GB | 1.2 to 4 |
| steps | 5 | 4 to 8 (sigma is 0.05 to 0.07 off, not 7e-5) |
| seconds per step | 90 s | 40 to 200 |
| whole run | 3500 s | 2800 to 5800 |
| lam | 6.50 | 6.40 to 6.60 |

lam: from the two stored roots D 3.05 (6.125170, M' 128 of #1203) and D 3.044375 (6.331729), ln lam is linear in
ln(D - 3) with slope -0.2775, which gives 6.5167 at D 3.04 and 6.3876 at D 3.043 (dh610's forecast for D 3.043 was
6.39); the slope has steepened below D 3.05, so a lower bound of 6.40 is the dh170 forecast. Pass bars: last |dlam|
at most 1e-13 |lam|, residual at most 1e-15, lam within 1.0 of sigma (5.45 to 7.45).
