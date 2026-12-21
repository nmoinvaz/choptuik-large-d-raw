# Forecast: gamma at D 3.00784375, M' 320 on #1302's stretched grid, 22-node state W98 (written 2026-12-20 before any check line)

Basis: my a256 run on the same grid at M' 256 (`../d300915625_a256_h22/`, same build, recipe and 10 threads): checks 10 to 13 s; stored 1.317e-26 against the state's own 6.81e-28 (the valley-match offset, `--match out` gives the state's value); Newton 3683 and 3691 s with cuts 68x and 1.8x; factor 16,592 s; iterations 103.6, 88.5, 70.0, 71.2 s; wall 24,398 s; 2.16 GB; sigma 9.06181 was 4.6e-5 above lam (4 iterations). Scaling to M' 320 is (320/256)^3 = 1.953 on time and (320/256)^2 = 1.5625 on memory. The uniform M 320 W56 run (Newton 8617 and 8718 s, factor 36,559 s, iterations 201 to 258 s, 3.26 GB) is the upper check on the time: a256 ran at 0.35 to 0.45 of it.
The state is W98 of #1302's stage 3 (`w98s3_D3.007844_M320.npz`, 22 nodes, map [1.94, 0.42], designed chart, plan stored), with the solver's own |F| 2.13e-27 (order) on `--match out`.
lam: t5's registered sigma is 9.3095, from a fit of lam against Delta to the 16 uniform M 320 rows (degree 3 gives 9.30950, degree 2 gives 9.30808, so ±0.002). At W56 the stretched M' 256 lam lay 1.68e-4 above the uniform M 320 one (9.061764 against 9.061596), so the stretched M' 320 lam is likely a little above the uniform fit, by about 1e-4.

| quantity | forecast | range | basis |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | P 0.9 | the order; map None or another chart stops the chain |
| `stored` check, max abs F | 2e-26 | 1e-27 to 1e-24 | match-6 offset: 1.317e-26 at a256, 1.134e-26 at dh170's a320 (W56); this state's own value is 2.13e-27 |
| `plain` check (own plan) | equal to stored | | the stored plan is the own plan (a256) |
| `control` | 1.5e-4 | 1e-6 to 1e-2; must be above 1e-10 | 1.254e-4 (a256) |
| `--match out` check | 2.13e-27 | 2.0e-27 to 2.3e-27 | the order's value for the state |
| check seconds, each | 22 | 12 to 60 | 10 to 13 s at a256 x 1.95 |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 3e-28 | 1e-28 to 3e-27; P(gate 1 stops: cut under 3x AND above 1e-26) 0.05 | 1.9e-28 after a 68x cut at a256 |
| Newton max abs F after step 2 | 2e-28 | 1e-28 to 3e-27; P(gate 2: at most 1e-26) 0.95 | 1.06e-28 at a256 |
| Newton seconds per step | 7,200 | 6,000 to 9,500 | 3,687 s x 1.953 |
| factor seconds | 32,400 | 27,000 to 42,000 | 16,592 s x 1.953 |
| smallest / largest pivot | 3e-5 / 5e3 | 1e-7 to 1e-3 / 1e2 to 1e8 | 4.67e-5 / 4.02e3 (a256), 2.14e-5 / 1.03e4 (uniform M 320) |
| sign of M(sigma) | +0 | P 0.9 | every run so far |
| lam | 9.3096 | 9.3075 to 9.3115 (t5's ±0.002 about 9.3095); above 9.3195 or below 9.2995 stops | 9.3095 + 1e-4 (above) |
| gamma = 1/lam | 0.107416 | 0.107394 to 0.107440 | |
| iterations to tol 1e-15 | 4 | 3 to 6; more than 10: report at once | 4 at a256 with sigma 4.6e-5 off; 6 expected at 2e-3 off (t5) |
| seconds per iteration | 170 | 120 to 260 | 70 to 104 s at a256 x 1.953; 201 to 258 s at uniform M 320 |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-15 | 5.3e-27 (a256) |
| lam(after Newton) - lam(before), magnitude | 3e-23 | 1e-24 to 1e-17 | 2.5e-23 (a256) |
| max resident set | 3.4 GB | 3.0 to 4.0 | 2.16 GB x 1.5625 |
| whole run | 48,000 s (13.3 h) | 40,000 to 60,000 | 2 x 7,200 + 32,400 + 4 x 170 + final step + checks; the timeout is 30 h |
| exit code | 0 | P 0.9 | |

## Scored: the checks, the stop rule and the `--match out` check (read 13:31 UTC 12-20; checks.log, checks_out.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | all three print it (plain, stored, control); the guard passed | hit |
| `stored` check | 2e-26 (1e-27 to 1e-24) | 2.132e-27 | in range, 9x below the point: there is no match-6 offset on this state, the check reads the state's own value |
| `plain` check | equal to stored | 2.132e-27 | hit |
| `control` | 1.5e-4 (1e-6 to 1e-2) | 8.723e-5 | in range |
| `--match out` check | 2.13e-27 (2.0 to 2.3e-27) | 2.132e-27 (`match None`, 2 threads, nice 19, 156 s) | hit; equal to the match-6 reading |
| check seconds | 22 (12 to 60) | 25, 19, 19 | hit |
| stop rule | go | go (stored 2.132e-27, control 8.72e-5), main run started 13:28:42 UTC | hit |

Gate 1 passes if Newton step 1 ends at or below 1e-26 (the start is 2.1e-27), so the gate cannot stop the unit unless the step raises |F| above 1e-26. Step 1 is due about 15:30 UTC.

## Scored: Newton steps 1 and 2 (read 17:34 UTC 12-20; run.log, gate.out; both gates pass, factor starts 17:34)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 3e-28 (1e-28 to 3e-27) | 1.939e-27 (from 2.132e-27, a 1.1x cut), dDelta +2.184e-31 | in range, above the point: the state starts at 2.1e-27, so little is left to cut |
| Newton step 2: max abs F after | 2e-28 (1e-28 to 3e-27) | 8.835e-29 (cut 22x), dDelta -1.596e-31 | just below the range, 2.3x under its low edge |
| gate 1 (P(stop) 0.05) | pass | passes (1.939e-27, below 1e-26) | hit |
| gate 2 (P 0.95) | pass | passes (8.835e-29) | hit |
| Newton seconds per step | 7,200 (6,000 to 9,500) | 7408 and 7287 | hit (+2.9%, +1.2%) |

The factor started 17:34 UTC. At 1.953 x a256's 16,592 s (32,400 s) it ends about 02:35 UTC 21 Dec, the iterations and the last step after that; the run ends about 03:00 UTC. Memory at 4 h 05 min: 1.89 GB RSS, 977% CPU, still in Newton/factor start.

## Scored: factor, iterations and end (read 02:42 UTC 12-21; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 32,400 (27,000 to 42,000) | 32,215 | hit (-0.6%) |
| smallest / largest pivot | 3e-5 / 5e3 | 3.42e-5 / 6.85e4 | smallest hit; largest in range (1e2 to 1e8), 14x above the point |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.3096 (9.3075 to 9.3115) | 9.3097648933749613396 | in range, 1.6e-4 above the point; sigma 9.3095 was 2.650e-4 below lam |
| gamma = 1/lam | 0.107416 (0.107394 to 0.107440) | 0.10741409814888263751 | in range, 1.9e-6 below the point |
| iterations to tol 1e-15 | 4 (3 to 6) | 4 (changes +2.650e-4, -9.642e-8, +6.897e-12, -1.071e-15; last correction 1.683e-18) | hit |
| seconds per iteration | 170 (120 to 260) | 176.5, 145.5, 113.8, 113.2 | hit for the first two, the last two below the range by 5% |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-15) | 3.476e-22 | in range, 3.5e4x above the point |
| lam(after Newton) - lam(before), magnitude | 3e-23 (1e-24 to 1e-17) | -1.885e-19 (gamma +2.174e-21) | in range, 6,000x above the point |
| max resident set | 3.4 GB (3.0 to 4.0) | 3.26 GB | hit |
| whole run | 48,000 s (40,000 to 60,000) | 47,622 s (13:13:42 wall, 980% CPU; start 13:28:42 UTC 12-20) | hit (-0.8%) |
| exit code | 0 | 0 | hit |

Net: no miss outside a range. The point misses are lam (1.6e-4 above, where the forecast put it 1e-4 above t5's sigma and it lies 2.65e-4 above) and the two residuals (max|M(lam)x| and the Newton shift of lam), both about 1e-22 to 1e-19 where I forecast 1e-26 to 1e-23: the a320 state has a 1e-27 floor, not the 1e-26 of the a256 run's residual. The time rows scale by (320/256)^3 to within 3%.
