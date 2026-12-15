# Forecast: gamma at D 3.01078125, M 320, 22-node state W4 (written 2026-12-15 before any check line)

Basis: my run at D 3.010875 (`../d3108750_m320_h22/`, same recipe and build, 5691 plan steps; scored in its forecast.md): checks 35/27/27 s, stored 6.981e-29 (the pilot's), control 2.327e-4,
Newton 7869 and 7863 s (1.383 s per plan step), factor 34041 s (5.98 s per step), pivots 2.89e-5..1.18e3, 4 iterations (268, 220, 176, 182 s), residual 1.0e-22, lam 8.7793134215501820, wall 50863 s, 3.36 GB.
W4 has the same 22 nodes and 2431 tilted steps. Its plan has about as many steps (5691 at W1; W4's own count is read from the Newton line, forecast 5700 to 5750).
Rate: lam rose 4.764e-3 from 3.01090625 to 3.010875 (D step 3.125e-5); lam(D) rises faster as D falls toward 3 (the mm5 rate was written as about 4.8e-3 per step), so three steps give +1.43e-2 to +1.45e-2.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 2.46e-28 | 1e-28 to 1e-26 | the walk's final |F| (W1's own-plan check equalled its pilot's) |
| `stored` check | 2.46e-28 | 1e-28 to 1e-26 | same |
| `control` | 2.3e-4 | 1e-6 to 1e-3 | 2.327e-4 at W1 |
| check seconds, each | 30 | 15 to 90 | 27 to 35 s at W1 |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 1e-27 | 2e-28 to 5e-27 | W1: 6.98e-29 to 1.63e-27; this start is 3.5x higher |
| Newton max abs F after step 2 | 3e-28 | 5e-29 to 2e-27; P(each at most 1e-26) 0.9 | W1: 6.65e-29 |
| Newton seconds per step | 7,900 | 6,500 to 9,500 | 1.383 s per plan step x 5700 |
| factor seconds | 34,000 | 27,000 to 42,000 | W1: 34,041 s |
| smallest / largest pivot | 3e-5 / 1.2e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | W1: 2.89e-5 / 1.18e3 |
| lam | 8.7937 | 8.7936 to 8.7940 | 8.7793134 + 1.43e-2 to 1.45e-2 = 8.7936 to 8.7938; sigma 8.7936 sits at the low end |
| gamma = 1/lam | 0.113718 | 0.113713 to 0.113719 | |
| iterations to tol 1e-15 | 5 | 4 to 7 | sigma is 1e-4 to 4e-4 below lam; W1's 3.1e-4 gave 4, mm5's 5.9e-4 gave 5 |
| seconds per iteration | 230 | 170 to 330 | W1: 268, 220, 176, 182 |
| max abs M(lam)x / max abs x | 1e-22 | 1e-26 to 1e-15 | 1.0e-22 at W1 |
| lam(after Newton) - lam(before), magnitude | 1e-19 | 1e-22 to 1e-17 | 3.2e-19 at W1 |
| max resident set | 3.4 GB | 2.5 to 4.2 | W1: 3.36 GB |
| whole run | 50,500 s (14 h) | 40,000 to 62,000 | W1: 50,863 s |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 03:10 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check, max abs F | 2.46e-28 (1e-28 to 1e-26) | 1.404e-27 | in range, 5.7x above the walk's 2.46e-28 |
| `stored` check | 2.46e-28 | 1.415e-27 | in range, same 5.7x (the walk's last line was measured by pilot.py, here by rii's layout) |
| `control` | 2.3e-4 | 2.314e-04 | hit, fires |
| check seconds | 30 | 35, 27, 26 | hit |
| stop rule | go | go (03:09:15), main run started | hit |

## Restart (2026-12-15 03:51 UTC)

The first start (03:07, checks read 1.404e-27, 1.415e-27, 2.314e-4) was stopped at 03:15 for two benchmarks (README). The restart's checks read the same (1.404e-27, 1.415e-27, 2.314e-4; rule go 03:52:46), so the table above stands, with the main run started at 03:52:46: the end of the run is forecast at 17:55 UTC 2026-12-15 (14 h, range 40,000 to 62,000 s: 15:00 to 21:00).

## Scored: Newton step 1 (read 06:04 UTC; run.log, gate.out; gate passes)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 1e-27 (2e-28 to 5e-27) | 4.380e-28 (from 1.415e-27), dDelta +3.319e-31 | in range |
| Newton seconds, step 1 | 7,900 (6,500 to 9,500) | 7870 (1.381 s per plan step at 5700) | hit |

## Scored: Newton step 2 (read 08:19 UTC; run.log, gate.out; gate 2 passes, factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 2: max abs F after | 3e-28 (5e-29 to 2e-27) | 2.078e-27 (from 4.380e-28; it rose), dDelta -7.127e-31 | miss, 4% above the range |
| P(each step at most 1e-26) | 0.9 | both pass (4.380e-28, 2.078e-27) | hit |
| Newton seconds, step 2 | 7,900 (6,500 to 9,500) | 8047 (1.412 s per plan step at 5700) | in range |

The second step did not cut |F|: it sits at the 1e-27 noise level of the residual, so a third step would not help. Gate (1e-26) passes, so the factor runs (forecast 34,000 s, ends about 17:45 UTC with the iterations).

## Scored: factor (read 17:42 UTC; run.log)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,000 (27,000 to 42,000) | 33,755 | hit |
| pivots, smallest / largest | 3e-5 / 1.2e3 | 2.85e-5 / 1.39e3 | hit / in range |
| sign of M(sigma) | +0 | +0 | hit |

## Scored: iterations and end (read 17:59 UTC; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam | 8.7937 (8.7936 to 8.7940) | 8.7936777410570165105 | hit |
| gamma = 1/lam | 0.113718 (0.113713 to 0.113719) | 0.11371806307286831844 | hit |
| iterations to tol 1e-15 | 5 (4 to 7) | 4 (last change -6.06e-18, correction 1.6e-20) | in range, at the low end |
| seconds per iteration | 230 (170 to 330) | 266.6, 218.3, 173.2, 174.9 | in range |
| max abs M(lam)x / max abs x | 1e-22 (1e-26 to 1e-15) | 9.499e-26 | in range, 1000x below the point |
| lam(after Newton) - lam(before) | 1e-19 (1e-22 to 1e-17) | -3.005e-22 (gamma +3.886e-24) | in range, at the low end |
| max resident set | 3.4 GB (2.5 to 4.2) | 3.26 GB | in range |
| whole run | 50,500 s (40,000 to 62,000) | 50,751 s (14:05:51 wall, from the restart) | hit |
| exit code | 0 | 0 | hit |

Net: every range held except Newton step 2's |F| (2.078e-27 against a range to 2e-27). The Newton steps' second pass left lam within 3.0e-22 of the iteration's value, so lam is converged to about 1e-21 relative. Sigma (8.7936) sat 7.8e-5 below lam, so the first correction was 2.9e-5.
