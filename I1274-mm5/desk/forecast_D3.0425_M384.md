# Forecast, D 3.0425, M 384, sigma 6.4069 (written 2026-12-12 13:41 UTC, before the main run; lane A, 10 threads)

Basis: D 3.0425 M 320 on lane A took factor 4806 s, whole run 5083 s, max RSS 2.84 GB, 3 steps of 65 to 101 s, with
lane B's 8-thread solve beside it. M 384 against M 320: columns about M^2.6 (a factor 1.6), memory M^2 (1.44).
Lane B's D 3.043 M 384 runs beside it. Sigma is the lam of the same D at M 320 (posted on #1274), 4 decimals.
Guard 0.5.

| quantity | forecast | range |
|---|---|---|
| factor seconds | 7700 s | 6200 to 11000 |
| peak memory (max RSS) | 4.1 GB | 3.2 to 5.8 |
| steps | 3 | 3 to 5 |
| seconds per step | 110 s | 80 to 180 |
| whole run | 8100 s | 6600 to 11500 |
| lam | 6.40694 | 6.4064 to 6.4074 |
| gamma(384) - gamma(320) | 0 | within 2e-5 |
