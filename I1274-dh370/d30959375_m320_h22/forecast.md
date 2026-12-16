# Forecast: gamma at D 3.00959375, M 320, 22-node state W42 (written 2026-12-16 before any check line)

Basis: my run at D 3.00990625 (`../d30990625_m320_h22/`, same recipe, main 937cee01c, 5691 plan steps; scored in its forecast.md): checks stored 3.030e-25 (the valley match node's offset, t5), control 3.121e-4, Newton 7844 and 7887 s (1.38 to 1.39 s per plan step), then |F| 6.846e-28 and 2.525e-28, factor 34306 s (a 51 min build beside it), pivots 2.58e-5..3.82e3, 4 iterations (267, 220, 176, 176 s), residual 6.7e-27, lam 8.9332455839, wall 51,123 s, 3.29 GB. W4 (D 3.01078125) before it: factor 33755 s, pivots 2.85e-5..1.39e3.
W42's walk final is |F| 7.8e-28 (W32's was 3.6e-27, W4's 2.5e-28); same 22 nodes and 2431 tilted steps, so the stored plan should have the same 5691 plan steps (to be read in the first check line).
Rate: a quadratic in (ln(D-3), ln lam) through the three lowest readings (D 3.010875 lam 8.77931342, 3.01078125 lam 8.79367774, 3.00990625 lam 8.93324558) gives 8.98567 at D 3.00959375, t5's sigma; the two-point slope (-0.186) alone gives 8.9867. The last prediction by the fit without the new row missed by 1e-5 (8.93324 against 8.93325), the one before by 9e-5.
New in this run: the build is main 55e8acb2 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1) on x86 AVX2. t5 saw the newer kernel about 19% slower on NEON under two-lane load; here the machine is alone. 19% on 7,860 s would be 9,350 s. multishoot 10.1.1's reused buffers and multidouble 10.2 to 10.3's row-block updates without masks should help, not hurt, on x86; I put the point at +6% and the range wide.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 3e-25 | 1e-27 to 3e-24 | W32's 3.03e-25 (valley offset) |
| `stored` check | 3e-25 | 1e-27 to 3e-24 | same |
| `control` | 3e-4 | 1e-5 to 1e-3 | 3.12e-4 at W32, 2.3e-4 at W4 |
| check seconds, each | 30 | 15 to 90 | 26 to 35 s earlier |
| stop rule | go, P 0.95 | | |
| Newton max abs F after step 1 | 7e-28 | 1e-28 to 3e-26 | W32: 6.8e-28 from 3.0e-25 (443x) |
| Newton max abs F after step 2 | 3e-28 | 5e-29 to 1e-26; P(gate: at most 1e-26) 0.85 | W32: 2.5e-28 |
| Newton seconds per step | 8,300 | 6,800 to 10,200 | 1.46 s per plan step x 5691 (W32: 1.38 on main 937cee01c; +6% for the new build); t5's 19% would be 9,350 |
| factor seconds | 34,000 | 27,000 to 42,000 | W32: 34,306 (beside a build), W4: 33,755 |
| smallest / largest pivot | 3e-5 / 3e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | W32: 2.58e-5 / 3.82e3 |
| sign of M(sigma) | +0 | | W32, W4 |
| lam | 8.98568 | 8.9850 to 8.9870 | sigma 8.98567; the fit's last two misses 1e-5 and 9e-5, the 3-point step is longer here |
| gamma = 1/lam | 0.111288 | 0.111279 to 0.111296 | |
| iterations to tol 1e-15 | 4 | 4 to 7 | W32 (sigma 4.6e-5 below lam), W4: 4 |
| seconds per iteration | 230 | 170 to 330 | W32: 267, 220, 176, 176 |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-15 | 6.7e-27 at W32 |
| lam(after Newton) - lam(before), magnitude | 1e-23 | 1e-24 to 1e-17 | 2.3e-23 at W32 |
| max resident set | 3.3 GB | 2.6 to 4.2 | W32: 3.29 GB |
| whole run | 52,000 s (14.4 h) | 42,000 to 64,000 | W32: 51,123 s, +6% on the Newton steps |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 08:22 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check | 3e-25 (1e-27 to 3e-24) | 1.585e-25 (own plan) | hit |
| `stored` check | 3e-25 (1e-27 to 3e-24) | 3.227e-25 | hit |
| `control` | 3e-4 (1e-5 to 1e-3) | 3.280e-4 | hit |
| check seconds | 30 (15 to 90) | 39 (plain, own plan), 20, 20 | hit (stored 20 is below the point, in range) |
| stop rule | go | go (stored 3.227e-25, control 3.28e-4), main run started 08:22:13 UTC | hit |

Newton step 1 is due about 10:35 UTC (8,300 s after 08:22), step 2 about 12:55 UTC.

## t5's note on the stored check (hc m403, 2026-12-16)

The stored |F| sits above the walk's own final |F| because rii.py evaluates the state on the inward layout from the valley node, while the walk solved it on the outward layout (match_node None); the two agree only to the stored plan's difference of discretization. mm5 measured W37-W44 (raw 92e2a51cad, `I1153-mm5/frontier/h22/planchk`): with `--match out` the stored |F| equals the walk record to four digits; with the valley match it is 3.6x to 413x the record, not monotone in D (W38 7.6e-25, W41 8.8e-25, W42 3.2e-25). Forecasts of the stored check come from those numbers, not from the walk's |F|. This run's stored read 3.227e-25 against mm5's 3.2e-25 for W42. No change to the run.

## Scored: Newton step 1 (read 10:35 UTC; run.log, gate.out; gate 1 passes)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 7e-28 (1e-28 to 3e-26) | 2.136e-28 (from 3.227e-25, a 1511x cut), dDelta -1.494e-28 | in range, 3x below the point |
| Newton seconds, step 1 | 8,300 (6,800 to 10,200) | 7889 (D 3.00990625 on main 937cee01c: 7844; +0.6%) | in range, 5% below the point; t5's 19% (9,350) did not show |
| gate 1 (cut at least 3x) | | passes | pass |

First x86 timing of 55e8acb2 on a tilted state: 1.386 s per plan step (5691 steps, if the stored plan has the same count), the same as main 937cee01c's 1.378. Step 2 is due about 12:46 UTC.

## Scored: Newton step 2 (read 12:46 UTC; run.log, gate.out; gate 2 passes, factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 2: max abs F after | 3e-28 (5e-29 to 1e-26) | 1.898e-27 (from 2.136e-28: it rose 8.9x), dDelta -5.681e-31 | in range, 6x above the point |
| Newton seconds, step 2 | 8,300 (6,800 to 10,200) | 7891 (step 1: 7889; D 3.00990625: 7887) | in range, 5% below the point |
| P(gate 2: at most 1e-26) | 0.85 | passes, no restart | hit |

Step 2 did not cut: the residual rose to 1.9e-27, as at W4 (4.38e-28 to 2.08e-27) and unlike W32 (6.8e-28 to 2.5e-28). That is about the 1e-27 noise level of the residual, still far inside the gate. dDelta is 3.8e-31, so the state moved by nothing the residual can see. The factor started 12:45 UTC (forecast 34,000 s, so about 22:15 UTC; the iterations end about 22:40).

## Scored: factor (read 22:24 UTC 12-16; run.log)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,000 (27,000 to 42,000) | 34,659 (D 3.00990625: 34,306, beside a build; alone here) | hit |
| smallest pivot | 3e-5 (1e-6 to 1e-4) | 2.41e-5 | hit |
| largest pivot | 3e3 (5e2 to 1e8) | 4.05e3 | hit |
| sign of M(sigma) | +0 | +0 | hit |

## Scored: iterations and end (read 22:48 UTC 12-16; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam | 8.98568 (8.9850 to 8.9870) | 8.9856775638830455518 | hit (sigma 8.98567 was 7.6e-6 below lam; the fit's earlier misses were 1e-5 and 9e-5) |
| gamma = 1/lam | 0.111288 (0.111279 to 0.111296) | 0.1112882131470409449 | hit |
| iterations to tol 1e-15 | 4 (4 to 7) | 3 (last change +1.4e-16, correction 3.1e-19) | miss, below the range: sigma was within 7.6e-6 of lam, 6x closer than at W32 |
| seconds per iteration | 230 (170 to 330) | 437.4, 364.3, 296.8 | miss, 1.3x to 1.9x above the range for the first two; another job's two single-thread processes (`tsearch.py`, started about 21:37 UTC, 85% CPU each) ran beside them, not mine |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-15) | 2.927e-25 | in range, 29x above the point |
| lam(after Newton) - lam(before), magnitude | 1e-23 (1e-24 to 1e-17) | +6.004e-22 (gamma -7.436e-24) | in range, 60x above the point |
| max resident set | 3.3 GB (2.6 to 4.2) | 3.32 GB | hit |
| whole run | 52,000 s (42,000 to 64,000) | 51,931 s (14:25:31 wall) | hit |
| exit code | 0 | 0 | hit |

Net: two misses, both in the iterations (3 steps instead of 4, and their seconds, the second from outside load). The Newton and factor lines hit; step 2's residual rose (6x above the point) but passed the gate.
