# Forecast: gamma at D 3.00696875, M' 320 on #1302's stretched grid, 21-node state W126 (written 2026-12-21 before any check line)

Basis: my W98 run on the same grid at M' 320 (`../d300784375_a320_h22/`, build 55e8acb2, 22 nodes, 10 threads): checks 19 to 25 s; Newton 7408 and 7287 s; factor 32,215 s; iterations 176.5, 145.5, 113.8, 113.2 s (4, from sigma 2.65e-4 off); wall 13:13:42 (47,622 s) with two Newton steps; 3.26 GB; W66 (same recipe) 13.5 h, 3.26 GB. This run has one Newton step, which takes about 7,300 s off W98's wall: 40,300 s (11.2 h).
Two differences from W98: the build is main b97a4b18 (kernel and Taylor-step changes since 55e8acb2, so every time below has a wider range than W98's scatter of 3%), and the state has 21 nodes against 22 (about 4% less to factor, at most).
The state is W126 of #1302's stage 4 (`w126s4r_D3.006969_M320.npz`), walk |F| 3.613e-28, margin_min 1.84e-3. On W98 the stored check read the state's own |F| (no valley-match offset), on W66 and W56 it read 13 to 14x above it.
lam: t5's sigma is 9.4951, a degree-3 fit to five stretched M' 320 rows, degree 2 gives 9.4936 (±0.002, a spread over fit degree). At W98 lam was 2.65e-4 above the (uniform-row) sigma; here sigma is a stretched-row extrapolation 24 steps beyond the last row, so I expect an offset of up to 1e-3.

| quantity | forecast | range | basis |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | P 0.9 | the order; map None or another chart stops the chain |
| `stored` check, max abs F | 3.6e-28 | 3e-28 to 5e-27; P(equal to the state's own) 0.5 | W98 equal to own; W66 14x, W56 13x |
| `plain` check | equal to stored | | stored plan is the own plan |
| `control` | 1e-4 | 1e-6 to 1e-2; must be above 1e-10 | 8.7e-5 (W98) |
| `--match out` check | 3.6e-28 | 3.3e-28 to 4.0e-28 | the walk record's value |
| check seconds, each | 22 | 12 to 60 | 19 to 25 s (W98) |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 3e-28 | 1e-28 to 3e-27; P(gate stops: above 1e-26) 0.03 | W98 cut 1.1x from 2.1e-27; the start is 3.6e-28 |
| Newton seconds, step 1 | 7,300 | 5,500 to 9,500 | 7408 and 7287 s (W98); new build |
| factor seconds | 31,000 | 22,000 to 40,000 | 32,215 s (W98) x 0.96 for 21 nodes; new build |
| smallest / largest pivot | 3e-5 / 7e4 | 1e-7 to 1e-3 / 1e2 to 1e8 | 3.42e-5 / 6.85e4 (W98) |
| sign of M(sigma) | +0 | P 0.9 | every run so far |
| lam | 9.4951 | 9.4931 to 9.4971 (t5's ±0.002); above 9.5051 or below 9.4851 stops | the order's sigma; offset up to 1e-3 |
| gamma = 1/lam | 0.105317 | 0.105295 to 0.105339 | |
| iterations to tol 1e-15 | 4 | 3 to 6; more than 10: report at once | 4 at W98 (2.65e-4 off); 5 expected at 1e-3 off |
| seconds per iteration | 130 | 90 to 260 | 113 to 176 s (W98) |
| max abs M(lam)x / max abs x | 3e-22 | 1e-26 to 1e-15 | 3.48e-22 (W98) |
| lam(after Newton) - lam(before), magnitude | 1e-19 | 1e-24 to 1e-17 | -1.9e-19 for two steps (W98) |
| max resident set | 3.3 GB | 3.0 to 3.6 | 3.26 GB (W98) |
| whole run | 39,500 s (11.0 h) | 30,000 to 50,000 | 75 s checks + 7,300 + 31,000 + 4 x 130 + final step; timeout 30 h |
| exit code | 0 | P 0.9 | |

t5's estimate of 10.5 h is inside the range. Start at 21:00 UTC gives an end near 08:00 UTC 22 Dec (07:30 at 10.5 h).

## Scored (read 2026-12-22 06:50 UTC; checks.log, checks_out.log, gate.out, run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | all three (match 5); guard passed | hit |
| `stored` check | 3.6e-28 (3e-28 to 5e-27) | 3.613e-28 | hit, equal to the state's own value |
| `plain` check | equal to stored | 3.613e-28 | hit |
| `control` | 1e-4 (1e-6 to 1e-2) | 3.756e-5 | in range |
| `--match out` check | 3.6e-28 | 3.613e-28 (`match None`, 2 threads, 141 s) | hit |
| check seconds | 22 (12 to 60) | 21, 17, 17 | hit |
| stop rule | go | go (stored 3.613e-28, control 3.756e-5) | hit |
| Newton step 1: max abs F after | 3e-28 (1e-28 to 3e-27) | 4.449e-28 (a 1.23x rise), dDelta +1.372e-30 | in range, above the point |
| gate 1 (P(stop) 0.03) | pass | passes | hit |
| Newton seconds | 7,300 (5,500 to 9,500) | 5589 | in range at its low edge: 23% under W98's 7287 to 7408 s, the b97a4b18 build is faster |
| factor seconds | 31,000 (22,000 to 40,000) | 29,920 | in range (-3.5%); 7% under W98's 32,215 s, nearly all the 21-node saving |
| pivots | 3e-5 / 7e4 | 3.61e-5 / 4.92e2 | smallest hit; largest in range but 140x under the point (W98 6.85e4) |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.4951 (9.4931 to 9.4971) | 9.4952434562908996823 (+1.43e-4 from sigma) | in range |
| gamma | 0.105317 | 0.10531588838172109334 | in range |
| iterations | 4 (3 to 6) | 4 | hit |
| seconds per iteration | 130 (90 to 260) | 154.9, 129.1, 104.6, 103.3 | hit |
| max abs M(lam)x / max abs x | 3e-22 | 7.553e-23 | in range |
| lam(after Newton) - lam(before) | 1e-19 | -2.757e-19 | in range |
| max resident set | 3.3 GB | 3.21 GB | hit |
| whole run | 39,500 s | 36,150 s (10:02:30) | in range (-8.5%); t5's 10.5 h estimate was 4.4% over |
| exit code | 0 | 0 | hit |
