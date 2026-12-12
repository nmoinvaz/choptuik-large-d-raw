# Forecasts for the main run (written 08:05 UTC 12 Dec, before it starts)

Pilot read: t128 = 952 s (factor), lam 6.3317291479938918259, 3 steps.

| quantity | forecast | range |
|---|---|---|
| LU seconds | 14570 s (15.3 x 952) | 11000 - 22000 s |
| peak memory | 14.5 GB | 13 - 16.5 GB |
| steps | 4 | 3 - 6 |
| lam | 6.40 | 6.33 - 6.55 |
| gamma = 1/lam | 0.156 | 0.153 - 0.158 |

Basis: LU cost scales as M^3 at the same nodes; the matrix is 12.7 GB in double-double; lam from the trend of gamma
between D 3.5 (0.3224) and D 3.044375 (0.1579), which flattens, so lam rises slowly past 6.33.
Run: HP_DENSE_M_MAX=320, --max_it 16, sigma 6.45.
