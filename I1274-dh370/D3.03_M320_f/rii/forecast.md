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

## Main run, one Newton step (order of t5 19:30 UTC; written 2026-12-13 19:3x UTC, before the run)

rii.py on the call-2 state, valley layout, --tilt --storage block --plan stored --sigma 7.01982603124736 --tol 1e-15 --max_it 16 --newton 1 --compare --save, 6 threads, nice 10, timeout 48h.
Gate (gate.sh, a second unit): after the Newton line, valley |F| above 1e-11 stops the run (the unit is stopped, before the factor ends).
Rates: Newton contracts 7.2e-4 per step at D 3.03 (mm5), so 8.566e-10 -> 6e-13. mm5's step at 2.9e-9 gave dDelta -1.4e-14; the pilot's call 1 at 1.1e-8 gave +2.5e-15.
F589's scaling (gamma shift 2.8e-8 at |F| 6.4e-7, linear in |F|): 8.566e-10 -> 4e-11 relative; the stored row's state read 1.1e-8 on the fresh plan -> 5e-10, but job 6 at D 3.011 showed 2.4e-7 in lam for a 1.4e-9 offset, so the range is wide.

| quantity | forecast | range |
|---|---|---|
| Newton step: valley max abs F after | 6e-13 | 2e-13 to 5e-12 (gate 1e-11 passes, 90%) |
| Newton step: dDelta | -4e-15 | 1e-16 to 1e-13 in size |
| Newton step time | 8600 s | 6000 to 14000 s |
| factor time | 44000 s | 30000 to 70000 s |
| RII steps | 4 | 3 to 6 |
| lam within 0.5 of 7.01982603124736 | yes | |
| --compare change of lam, relative (before vs after the Newton step, same factors) | 1e-10 | 1e-12 to 1e-8 |
| gamma minus the stored 3.03 row's gamma, relative | 1e-8 | 1e-10 to 1e-6 |
| last abs dlam / lam at most 1e-15, residual at most 1e-15 | yes | |
| whole run | 15 h (end about 11:00 UTC 2026-12-14) | 10 to 24 h |
| peak memory | 3 GB | 2 to 5 GB |

## Score of the main run (ended 2026-12-14 12:08 UTC; run.log, run.jsonl)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step: valley max abs F after | 6e-13 (2e-13 to 5e-12) | 4.313e-13 | in range |
| Newton step: dDelta | -4e-15 (size 1e-16 to 1e-13) | -2.075e-14 | in range |
| Newton step time | 8600 s | 8567 s | in range |
| factor time | 44000 s (30000 to 70000) | 39065 s | in range |
| RII steps | 4 (3 to 6) | 16 (max_it), not converged | MISS |
| lam within 0.5 of sigma | yes | yes (2.9e-10 away) | yes |
| --compare change of lam, relative | 1e-10 (1e-12 to 1e-8) | 4.225e-8 (abs -2.966e-7) | MISS, 4x above the range |
| gamma minus the stored 3.03 row's, relative | 1e-8 (1e-10 to 1e-6) | -4.148e-11 | MISS, 2.4x below the range |
| last abs dlam / lam at most 1e-15, residual at most 1e-15 | yes | NO: 1.7e-14 and 8.0e-15 | MISS |
| whole run | 15 h (10 to 24) | 16.6 h (59826 s) | in range |
| peak memory | 3 GB | 2.98 GB | in range |
