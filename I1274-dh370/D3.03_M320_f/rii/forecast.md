# Forecast, rii on the D 3.03 M 320 call-2 state (written 2026-12-13 19:3x UTC, before the check is read)

Basis: mm5's D 3.011 / D 3.015 / D 3.03 notes (I1274-mm5/desk): the chart check on the valley layout of a pilot state reads |F| of the pilot at best, and the f64-Jacobian
Newton step contracts only linearly here (7.2e-4 per step at D 3.03, forecast_D3.03_M320_vsn.md); my D 3.024 M 320 job: factor 17806 s for 2553 plan steps (6.97 s per step), Newton 1.29 s per step,
each RII step about 135 s (2553 steps, 4 evaluations); the pilot's calls here 1.35 s per step. This state has 6344 steps (the layout of rii is the pilot's, with the segments from the match node inward).

| quantity | forecast | range |
|---|---|---|
| chart check max abs F | 8e-13 | 3e-13 to 1e-10 (60% within 10x of 7.74e-13) |
| control (--mutate=chart) | 5e-8 | 1e-9 to 1e-6, above 1e-10 |
| Newton step 1: max abs F | 5e-16 | 1e-17 to 1e-13 (not below 1e-20: linear contraction) |
| Newton step 1: dDelta | 1e-15 in size | 1e-17 to 1e-14 |
| Newton step time | 8600 s | 6000 to 14000 s |
| factor time | 44000 s | 30000 to 70000 s |
| RII steps | 4 | 3 to 6 |
| lam within 0.5 of 7.01982603124736 | yes | |
| gamma minus the stored 3.03 row's gamma, relative | 3e-8 | 1e-9 to 1e-6 |
| whole run | 16 h | 11 to 26 h |
| peak memory | 3 GB | 2 to 5 GB |

## Score of the check (read 19:28 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| chart check, valley layout | 8e-13 (3e-13 to 1e-10) | 8.566e-10 | MISS, high (the layout differs from the pilot's; I forecast as if it were the same) |
| control | 5e-8 (1e-9 to 1e-6) | 2.369e-06 | MISS, 2x above the range; fires |
