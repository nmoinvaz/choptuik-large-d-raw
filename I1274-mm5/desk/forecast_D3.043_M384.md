# Forecast, D 3.043, M 384, sigma 6.3865 (written 2026-12-12 12:16 UTC, before the main run; lane B, 8 threads)

Basis: D 3.043 M 320 on lane B took factor 4116 s, whole run 4358 s, max RSS 2.68 GB, 4 steps of 47 to 69 s, with
lane A idle. M 384 against M 320: columns scale about as M^2.6 (t128 382 s to M 320 4116 s), a factor 1.6; memory as
M^2, a factor 1.44. Lane A runs a 10-thread solve beside it from 12:16, which was not so for the M 320 run.
Sigma is the lam of the same D at M 320 (posted on #1274), rounded to 4 decimals. Guard 0.5.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 6900 s | 5500 to 10000 |
| peak memory (max RSS) | 3.9 GB | 3.0 to 5.5 |
| steps | 4 | 3 to 5 |
| seconds per step | 75 s | 55 to 130 |
| whole run | 7200 s | 5800 to 10500 |
| lam | 6.38654 | 6.3860 to 6.3870 |
| gamma(384) - gamma(320) | 0 | within 2e-5 |
