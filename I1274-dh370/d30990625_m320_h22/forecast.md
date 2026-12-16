# Forecast: gamma at D 3.00990625, M 320, 22-node state W32 (written 2026-12-15 before any check line)

Basis: my run at D 3.01078125 (`../d31078125_m320_h22/`, same recipe and build, 5691 plan steps; W32 has the same 22 nodes, 2431 tilted steps and 5691 plan steps; scored in its forecast.md): checks 35/27/26 s, stored 1.415e-27 (the walk's final was 2.46e-28), control 2.314e-4, Newton 7870 and 8047 s (1.38 to 1.41 s per plan step), factor 33755 s, pivots 2.85e-5..1.39e3, 4 iterations (267, 218, 173, 175 s), residual 9.5e-26, lam 8.79367774, wall 50751 s, 3.26 GB.
W32's walk final is |F| 3.61e-27 (an own-plan 2139 steps; the stored plan has 2431), 15x above W4's, so the checks and the Newton start are higher.
Rate: ln lam against ln(D-3) has slope -0.245 near D 3.027 and -0.189 near D 3.0108 (from lam 7.0198 at 3.03, 7.41443 at 3.024, 8.77931 at 3.010875, 8.79368 at 3.01078125); from the slope -0.186 at the mid of the last step, ln(D-3) falls by 0.08455 and ln lam rises by 0.0157, so lam = 8.7937 x 1.0159 = 8.9330 (t5's fit: 8.9332).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 5e-27 | 1e-27 to 1e-25 | the walk's final 3.6e-27; W4's check was 5.7x its final |
| `stored` check | 5e-27 | 1e-27 to 1e-25 | same |
| `control` | 2.3e-4 | 1e-6 to 1e-3 | 2.314e-4 at W4 |
| check seconds, each | 30 | 15 to 90 | 26 to 35 s at W4 |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 1e-26 | W4: 4.38e-28 from 1.415e-27; this start is 3.5x higher |
| Newton max abs F after step 2 | 1e-27 | 1e-28 to 5e-27; P(each at most 1e-26) 0.8 | W4: 2.08e-27 (it rose: the noise level of the residual is about 1e-27) |
| Newton seconds per step | 8,000 | 6,500 to 9,800 | 1.40 s per plan step x 5691 |
| factor seconds | 34,000 | 27,000 to 42,000 | W4: 33,755 s |
| smallest / largest pivot | 3e-5 / 1.4e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | W4: 2.85e-5 / 1.39e3 |
| lam | 8.9333 | 8.9328 to 8.9342 | t5's 8.9329 to 8.9340 and my 8.9330 |
| gamma = 1/lam | 0.111941 | 0.111931 to 0.111949 | |
| iterations to tol 1e-15 | 4 | 4 to 7 | sigma is within 2e-4 of lam if the fit holds (W4's 7.8e-5 gave 4; D 3.010875's 3.1e-4 gave 4) |
| seconds per iteration | 230 | 170 to 330 | W4: 267, 218, 173, 175 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-26 to 1e-15 | 9.5e-26 at W4, 1.0e-22 at the D 3.010875 run |
| lam(after Newton) - lam(before), magnitude | 1e-20 | 1e-23 to 1e-17 | 3.0e-22 at W4, 3.2e-19 at D 3.010875 |
| max resident set | 3.4 GB | 2.5 to 4.2 | W4: 3.26 GB |
| whole run | 50,500 s (14 h) | 40,000 to 62,000 | W4: 50,751 s |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 18:03 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check, max abs F | 5e-27 (1e-27 to 1e-25) | 3.030e-25 | miss, 3x above the range, 60x above the point |
| `stored` check | 5e-27 | 3.030e-25 | miss, same; 84x the walk's own final 3.61e-27 (W4's check was 5.7x its final) |
| `control` | 2.3e-4 (1e-6 to 1e-3) | 3.121e-04 | in range, fires |
| check seconds | 30 (15 to 90) | 41, 27, 26 | hit |
| stop rule | go | go (18:02:42), main run started | hit |

The Newton forecasts above assumed a start near 5e-27. The start is 3.03e-25, so step 1's |F| is uncertain: W4's first step cut 3.2x, and a cut of at least 30x is needed to pass the 1e-26 gate. The gate decides at the first Newton line (about 20:15 UTC 12-15, 8000 s after the start).

## t5's forecast beside mine (hc m377, 18:03 UTC) and the gate rule

| quantity | t5's forecast | mine |
|---|---|---|
| Newton max abs F after step 1 | 3e-27 (4e-28 to 3e-26) | 1e-27 (2e-28 to 1e-26), written before the checks, from a start near 5e-27; the start is 3.03e-25 |
| gate | step 1 cut at least 3x; step 2 max abs F at most 1e-26 | |

Both are scored at the step against the Newton line; the table rows above stay as written.

## Scored: Newton step 1 (read 20:14 UTC; run.log, gate.out; gate 1 passes)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after (mine) | 1e-27 (2e-28 to 1e-26) | 6.846e-28 (from 3.030e-25, a 443x cut), dDelta -2.307e-29 | in range, 1.5x below the point |
| Newton step 1: max abs F after (t5's) | 3e-27 (4e-28 to 3e-26) | 6.846e-28 | in range, 4.4x below the point, near the low end |
| Newton seconds, step 1 | 8,000 (6,500 to 9,800) | 7844 (1.378 s per plan step at 5691) | hit |
| gate 1 (cut at least 3x) | | 443x, goes on to step 2 | pass |

dDelta is 70x W4's step 1 (+3.3e-31): the valley offset moved Delta by -2.3e-29. Step 2 is due about 22:25 UTC.

## Scored: Newton step 2 (read 22:26 UTC; run.log, gate.out; gate 2 passes, factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 2: max abs F after | 1e-27 (1e-28 to 5e-27; P(each at most 1e-26) 0.8) | 2.525e-28 (from 6.846e-28, a 2.7x cut), dDelta -3.702e-31 | in range |
| P(each step at most 1e-26) | 0.8 | step 1 6.846e-28, step 2 2.525e-28 | hit |
| Newton seconds, step 2 | 8,000 (6,500 to 9,800) | 7887 | hit |
| gate 2 (at most 1e-26) | | passes, no restart | pass |

The restart branch was not needed (`restart1/` holds only its prepared scripts). The factor started 22:25 UTC (forecast 34,000 s, so about 07:50 UTC on 12-16); the iterations end about 08:15.

## Scored: factor (read 07:58 UTC 12-16; run.log)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,000 (27,000 to 42,000) | 34,306 (a 51 min build of the new venv ran beside it, 22:31 to 23:22 UTC) | hit |
| smallest pivot | 3e-5 (1e-6 to 1e-4) | 2.58e-5 | hit |
| largest pivot | 1.4e3 (5e2 to 1e8) | 3.82e3 | in range, 2.7x above the point |
| sign of M(sigma) | +0 | +0 | hit |

## Scored: iterations and end (read 08:15 UTC 12-16; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam | 8.9333 (8.9328 to 8.9342) | 8.9332455839198813428 | hit (5.4e-5 below the point; sigma 8.9332 was 4.6e-5 below lam) |
| gamma = 1/lam | 0.111941 (0.111931 to 0.111949) | 0.11194139807373380216 | hit |
| iterations to tol 1e-15 | 4 (4 to 7) | 4 (last change -7.7e-19, correction 2.1e-21) | in range, at the low end |
| seconds per iteration | 230 (170 to 330) | 267.1, 219.9, 175.9, 175.7 | in range |
| max abs M(lam)x / max abs x | 1e-24 (1e-26 to 1e-15) | 6.665e-27 | miss, below the range (150x below the point) |
| lam(after Newton) - lam(before), magnitude | 1e-20 (1e-23 to 1e-17) | -2.263e-23 (gamma +2.836e-25) | in range, at the low end |
| max resident set | 3.4 GB (2.5 to 4.2) | 3.29 GB | in range |
| whole run | 50,500 s (40,000 to 62,000) | 51,123 s (14:12:03 wall) | hit |
| exit code | 0 | 0 | hit |

Net: two misses, the stored check at the start (3.03e-25 against a range to 1e-25) and the final residual (below its range); the second is on the good side. The valley offset 3.03e-25 was the only surprise, and the Newton steps removed it (443x in step 1).
