# Forecast: gamma at D 3.00884375 (W66), M' 320 on #1302's stretched grid, 22-node stage 3 seed state (written 2026-12-21 before any check line)

Basis: my W98 run on the same grid, M' and recipe (`../d300784375_a320_h22/`, same build, 10 threads, finished 2026-12-21 02:42 UTC): checks 19 to 25 s, all reading the state's own 2.132e-27 (no valley-match offset); control 8.723e-5; Newton 7408 and 7287 s (cuts 1.1x and 22x); factor 32,215 s, pivots 3.42e-5 to 6.85e4; iterations 176.5, 145.5, 113.8, 113.2 s; wall 47,622 s; 3.26 GB; sigma 9.3095 was 2.650e-4 below lam (4 iterations).
W66 is a different kind of input from W98: a converged M' 320 solve of the stage 3 seed (`A320_D3.008844_M320` rechartered to the W66 state; map [1.94, 0.42], 21 stored segments), not a walk point, so its own |F| is not known to me. Its D is the lowest stored uniform reading, and dh170 reads the same point at M' 256 (`I1274-dh170/d300884375_a256_h22`), so the pair gives W66's M' error.
lam: t5's registered sigma is 9.1179: the uniform M 320 lam at W66 (9.11774) plus the 1.68e-4 by which the stretched M' 256 grid sat above uniform M 320 at W56. At W98 the stretched M' 320 lam lay 2.65e-4 above the uniform-fit sigma, so I put lam 2e-4 above sigma.

| quantity | forecast | range | basis |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | P 0.9 | the order; map None or another chart stops the chain |
| `stored` check, max abs F | 5e-27 | 1e-28 to 1e-24 | 2.132e-27 at W98; this state's own value is unknown |
| `plain` check | equal to stored | | the stored plan is the own plan (W98, a256) |
| `control` | 1e-4 | 1e-6 to 1e-2; must be above 1e-10 | 8.7e-5 (W98), 1.25e-4 (a256) |
| check seconds, each | 22 | 12 to 60 | 19 to 25 s (W98) |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 3e-27 | 1e-28 to 3e-26; P(gate 1 stops: cut under 3x AND above 1e-26) 0.1 | W98 cut 1.1x from 2.1e-27 |
| Newton max abs F after step 2 | 3e-28 | 1e-28 to 1e-26; P(gate 2: at most 1e-26) 0.9 | 8.8e-29 (W98) after 22x |
| Newton seconds per step | 7,350 | 6,500 to 8,500 | 7408 and 7287 s (W98), same plan size |
| factor seconds | 32,200 | 28,000 to 40,000 | 32,215 s (W98) |
| smallest / largest pivot | 3e-5 / 5e4 | 1e-7 to 1e-3 / 1e2 to 1e8 | 3.42e-5 / 6.85e4 (W98) |
| sign of M(sigma) | +0 | P 0.9 | every run so far |
| lam | 9.1181 | 9.1170 to 9.1195; more than 0.01 from sigma stops | sigma 9.1179 + 2e-4 |
| gamma = 1/lam | 0.1096720 | 0.1096552 to 0.1096852 | |
| iterations to tol 1e-15 | 4 | 3 to 6; more than 6: report at once | 4 at W98 (sigma 2.65e-4 off) |
| seconds per iteration | 140 | 100 to 200 | 176.5, 145.5, 113.8, 113.2 s (W98) |
| max abs M(lam)x / max abs x | 1e-22 | 1e-27 to 1e-15 | 3.5e-22 (W98) |
| lam(after Newton) - lam(before), magnitude | 1e-19 | 1e-24 to 1e-17 | 1.9e-19 (W98) |
| max resident set | 3.3 GB | 3.0 to 3.8 | 3.26 GB (W98) |
| whole run | 47,500 s (13.2 h) | 42,000 to 56,000 | 2 x 7,350 + 32,200 + 4 x 140 + final step + checks; the timeout is 30 h |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 02:47 UTC 12-21; checks.log, checks_out.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check line prints | ` M 320 map [1.94, 0.42] ... chart designed` | all three print it; the guard passed | hit |
| `stored` check (match 6) | 5e-27 (1e-28 to 1e-24) | 7.733e-26 | in range, 15x above the point, above the gate's 1e-26 |
| `plain` check | equal to stored | 7.732e-26 | hit (1 digit off in the last place: the own plan differs from the stored in the last digit) |
| `control` | 1e-4 (1e-6 to 1e-2) | 3.804e-5 | in range |
| check seconds | 22 (12 to 60) | 22, 19, 19 | hit |
| stop rule | go | go (stored 7.733e-26, control 3.80e-5), main run started 02:44:55 UTC | hit |
| `--match out` check (not forecast; run because the stored check is above 1e-26) | | 5.474e-27 (`match None`, 2 threads, nice 19, 160 s) | the state's own value; the match-6 reading is 14x above it, the valley-match offset seen on W56 (a256, a320) and not on W98 |

The stored check starts above 1e-26, so Newton step 1 must cut it by 3x or end at or below 1e-26 to pass gate 1. Step 1 is due about 04:50 UTC.

## Scored: Newton steps 1 and 2 (read 06:50 UTC 12-21; run.log, gate.out; both gates pass, factor starts 06:50)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 3e-27 (1e-28 to 3e-26) | 5.948e-28 (from 7.733e-26, a 130x cut), dDelta +2.825e-31 | in range, 5x below the point |
| Newton step 2: max abs F after | 3e-28 (1e-28 to 1e-26) | 1.294e-28 (cut 4.6x), dDelta -1.594e-31 | in range |
| gate 1 (P(stop) 0.1) | pass | passes (cut 130x) | hit |
| gate 2 (P 0.9) | pass | passes (1.294e-28) | hit |
| Newton seconds per step | 7,350 (6,500 to 8,500) | 7350 and 7318 | hit |

The factor started 06:50 UTC; at W98's 32,215 s it ends about 15:47 UTC, the run about 16:15 UTC. At 4 h 05 min: 1.93 GB RSS, 986% CPU.

## Scored: factor, iterations and end (read 16:14 UTC 12-21; run.log, stamps.log, exit 0)

The zlib-ng session's jobs (README, "Contention") overlap the factor (06:50 to 16:01:09 UTC; 2,373 s of listed units between 08:04 and 09:25, plus a compile 15:59:53-16:00:27) and iterations 1 to 3 (16:01 to 16:09:17). Contention, not a freeze.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 32,200 (28,000 to 40,000) | 33,083 | hit (+2.7%; W98's 32,215 s ran alone; the jobs overlapped about 2,400 s of this one, so the gap is not separable from them) |
| smallest / largest pivot | 3e-5 / 5e4 | 3.38e-5 / 5.91e3 | smallest hit; largest in range (1e2 to 1e8), 8.5x below the point |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.1181 (9.1170 to 9.1195) | 9.1179373104560294967 | in range, 1.6e-4 below the point; sigma 9.1179 was 3.73e-5 below lam (I forecast 2e-4) |
| gamma = 1/lam | 0.1096720 (0.1096552 to 0.1096852) | 0.10967392798952962464 | in range, 1.9e-7 below the point |
| iterations to tol 1e-15 | 4 (3 to 6) | 4 (changes +3.731e-5, -2.096e-9, +1.799e-14, -3.809e-19) | hit |
| seconds per iteration | 140 (100 to 200) | 204.6, 183.6, 132.1, 117.2 | hit for the last two; the first is 2% above the range and the second in it by 8%, both with jobs running beside them (W98: 176.5, 145.5, 113.8, 113.2; step 4 without a job is +4 s) |
| max abs M(lam)x / max abs x | 1e-22 (1e-27 to 1e-15) | 2.009e-27 | in range, at the low edge, 5e4x below the point (W98 gave 3.5e-22) |
| lam(after Newton) - lam(before), magnitude | 1e-19 (1e-24 to 1e-17) | -9.283e-24 (gamma +1.117e-25) | in range, 1e4x below the point |
| max resident set | 3.3 GB (3.0 to 3.8) | 3.26 GB | hit |
| whole run | 47,500 s (42,000 to 56,000) | 48,554 s (13:29:14 wall, 977% CPU; start 02:44:55 UTC 12-21) | hit (+2.2%) |
| exit code | 0 | 0 | hit |

Net: no miss outside a range. The point misses are lam (1.6e-4 below: the stretched M' 320 lam lies 3.73e-5 above sigma at W66, against 2.65e-4 at W98, so the +1.68e-4 shift in sigma was nearly right here) and the two residuals, which came out 1e4x to 5e4x below my W98-based points because this state's own |F| after Newton (1.29e-28) is far under W98's floor of the lam solve (3.5e-22 at W98).
