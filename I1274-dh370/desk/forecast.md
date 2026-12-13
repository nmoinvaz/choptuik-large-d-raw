# Forecasts, written 2026-12-12 17:5x UTC before any run (dh370, 6 threads, nice 10, beside other users' light jobs)

Basis: mm5's block runs on pilot charts (M 320 factor 4116-5327 s, M 384 7753-10298 s, on 8-10 threads, Mac), macm3's D 3.035 M 320 factor 21620 s
(3.5x its forecast), dh170's forecast for D 3.028 M 384 (factor 36000 s, 25000-60000), mm5's Newton step 5500 s at M 320 / 8000 s at M 384.
D 3.024 is deeper and dh370's 6 threads are fewer; the factor grows with the plan's step count, which I have not read.

| quantity | M 384 | M 320 |
|---|---|---|
| chart check |F| (bar of mm5 for designed charts 1e-13) | 2e-13 (1e-16 to 1e-12) | 1e-13 (1e-20 to 1e-11) |
| control |F| (must exceed 1e-10) | 3e-8 (1e-9 to 1e-6) | 3e-8 (1e-9 to 1e-6) |
| Newton step, seconds | 12000 (6000-25000) | 8500 (4500-17000) |
| Newton ends below 1e-20 in one step | yes | yes |
| factor, seconds | 45000 (28000-80000) | 30000 (18000-55000) |
| RII steps | 4 (3-9) | 4 (3-9) |
| seconds per RII step | 200 (100-500) | 130 (70-300) |
| whole run, seconds | 62000 (40000-105000) | 42000 (26000-75000) |
| peak RSS (GB) | 4.5 (3.5-7) | 3.5 (2.7-5.5) |
| lam (sigma 7.4573 for M 384) | 7.51 (7.40-7.70) | within 1e-8 relative of the M 384 lam |
| gamma(M 384) - gamma(M 320) | within 1e-8 | |
