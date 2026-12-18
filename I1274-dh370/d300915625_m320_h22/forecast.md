# Forecast: gamma at D 3.00915625, M 320, 22-node state W56 (written 2026-12-17 before any check line)

Basis: my run at D 3.0095 (`../d3009500_m320_h22/`, same recipe and build, main 55e8acb2, 2431 tilted steps, own plan 2531, 5691 plan steps): checks plain 4.847e-24, stored 7.655e-24, control 3.474e-4 (32 s each, plain 66 s), Newton 8085 and 7940 s (1.42 and 1.40 s per plan step), |F| 3.677e-28 then 1.508e-27, factor 33,958 s, pivots 2.36e-5..6.21e3, 3 iterations (226, 177, 175 s), residual 5.8e-27, wall 50,816 s, 3.30 GB. Earlier: D 3.00959375 (W42): Newton 7889 and 7891 s, factor 34,659 s; D 3.00990625 (W32): 7844 and 7887 s, factor 34,306 s.
Size of W56 against W45: 2839 tilted steps (W45: 2431), own plan 3050 (W45: 2531). The Newton step integrates the plan, so I scale its time by the plan: 3050/2531 = 1.205, or by the tilted steps 2839/2431 = 1.168; I take 1.19 on W45's 7,940 to 8,085 s (mean 8,010 s), which is about 9,500 s. The factor works on M(sigma)'s blocks (22 nodes, M 320), not on the step count, so I keep 34,500 s with a wider range. The iterations evaluate M(lam) over the plan, so I scale them by 1.19: about 215 s.
The stored check is the valley-layout offset (t5 m403), not the walk's |F|: 3.0e-25 (W32), 3.2e-25 (W42), 7.7e-24 (W45, 3x mm5's point check there, 2.5e-24). The walk's own point check on W56 is 8.937e-27 (stored plan; W45: 2.5e-24). The offset is not monotone in D and I cannot forecast it from W56's point check; I take the W32 to W45 range.
Rate: sigma 9.06159 (t5); my fits over my rows give 9.061588 to 9.061596. The fit's misses on lam so far: 9e-5, 1e-5, 7.6e-6, 2.7e-6 at the last four D. This D is 3.4e-4 below the lowest reading used (3.0095), the largest step of the walk so far (W42 to W45 was 9e-5; W32 to W42 3.1e-4), so I expect the miss near 2e-5.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 4e-25 | 1e-26 to 2e-23 | own plan: 4.8e-24 (W45), 1.6e-25 (W42), 3.0e-25 (W32) |
| `stored` check | 5e-25 | 1e-26 to 2e-23 | 7.7e-24 (W45), 3.2e-25 (W42), 3.0e-25 (W32); the walk's point check on W56 is 8.9e-27 |
| `control` | 3.4e-4 | 1e-5 to 1e-3 | 3.47e-4 (W45), 3.28e-4 (W42) |
| check seconds, each | 40 | 20 to 110 | 32 s (W45 stored), scaled by the plan, plain (own plan) 66 s at W45 |
| stop rule | go, P 0.95 | | |
| plan steps (from the Newton time) | 6,860 | 6,400 to 7,200 | 5691 x 3050/2531 |
| Newton max abs F after step 1 | 5e-28 | 1e-28 to 1e-25 | 3.7e-28 (W45), 2.1e-28 (W42); the floor of the residual |
| Newton max abs F after step 2 | 1.5e-27 | 1e-28 to 1e-26; P(gate: at most 1e-26) 0.85 | 1.5e-27 (W45, rose), 1.9e-27 (W42, rose), 2.5e-28 (W32) |
| Newton seconds per step | 9,500 | 8,000 to 11,500 | 8,010 s (W45) x 1.19 |
| factor seconds | 34,500 | 27,000 to 44,000 | 33,958 (W45), 34,659 (W42), 34,306 (W32) |
| smallest / largest pivot | 2.3e-5 / 6e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | 2.36e-5 / 6.21e3 (W45), 2.41e-5 / 4.05e3 (W42) |
| sign of M(sigma) | +0 | | W45, W42, W32, W4 |
| lam | 9.06161 | 9.0610 to 9.0625 | sigma 9.06159 plus the expected miss of 2e-5 (sign taken from the last four: lam above sigma) |
| gamma = 1/lam | 0.110357 | 0.110339 to 0.110365 | |
| iterations to tol 1e-15 | 3 | 3 to 5 | W45: 3 with sigma 2.7e-6 below lam; W32: 4 with 4.6e-5 |
| seconds per iteration | 215 | 170 to 330 | 226, 177, 175 s (W45) x 1.19; 437 s under outside load |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-15 | 5.8e-27 (W45), 2.9e-25 (W42) |
| lam(after Newton) - lam(before), magnitude | 1e-22 | 1e-24 to 1e-17 | 1.0e-23 (W45), 6.0e-22 (W42) |
| max resident set | 3.4 GB | 2.7 to 4.4 | 3.30 GB (W45); walk's state at W56 used 2.92 GB against W45's 2.81 GB |
| whole run | 55,500 s (15.4 h) | 45,000 to 70,000 | 2 x 9,500 + 34,500 + 3 x 215 + final step + checks |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 13:32 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check | 4e-25 (1e-26 to 2e-23) | 2.493e-24 (own plan) | in range, 6x above the point |
| `stored` check | 5e-25 (1e-26 to 2e-23) | 2.493e-24 (equal to plain) | in range, 5x above the point |
| `control` | 3.4e-4 (1e-5 to 1e-3) | 3.833e-4 | hit |
| check seconds | 40 (20 to 110) | 48 (plain), 23, 22 | hit |
| stop rule | go | go (stored 2.493e-24, control 3.83e-4), main run started 13:31:56 UTC | hit |

Plain and stored agree to four digits, so the stored plan is the state's own plan here. Newton step 1 is due about 16:10 UTC, step 2 about 18:50, the factor end about 04:25 UTC 12-18, the run end about 05:00.

## Scored: Newton steps 1 and 2 (read 18:22 UTC; run.log, gate.out; both gates pass, factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 5e-28 (1e-28 to 1e-25) | 1.043e-27 (from 2.493e-24, a 2,390x cut), dDelta +1.399e-28 | hit, 2x above the point |
| Newton step 2: max abs F after | 1.5e-27 (1e-28 to 1e-26) | 8.247e-28 (cut 1.26x, did not rise), dDelta -5.140e-31 | hit |
| Newton seconds per step | 9,500 (8,000 to 11,500) | 8617 and 8718 | hit, 9% below the point |
| P(gate 2: at most 1e-26) | 0.85 | passes, no restart | hit |
| gate 1 (cut at least 3x) | | passes | pass |

Newton time is 1.076 times W45's mean (8,010 s), not the 1.19 I scaled by from the plan steps: about 6,150 plan steps at 1.40 s, so the stored plan grew less than the own plan's 3050/2531. The factor started about 18:20 UTC; at 34,500 s it ends about 03:55 UTC 12-18 and the run about 04:15.

## Scored: factor, iterations and end (read 04:47 UTC 12-18; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,500 (27,000 to 44,000) | 36,559 (W45: 33,958) | in range, +6% |
| smallest / largest pivot | 2.3e-5 / 6e3 | 2.14e-5 / 1.03e4 | hit; largest 1.7x above the point |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.06161 (9.0610 to 9.0625) | 9.0615961895821004221 | hit; sigma 9.06159 was 6.19e-6 below lam (expected miss 2e-5, so 3x smaller) |
| gamma = 1/lam | 0.110357 | 0.11035583346228515356 | hit (inside 0.110339 to 0.110365) |
| iterations to tol 1e-15 | 3 | 3 (last change +8.0e-17, correction 1.9e-19) | hit |
| seconds per iteration | 215 (170 to 330) | 257.7, 253.7, 201.0 | hit |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-15) | 5.331e-25 | in range, 50x above the point |
| lam(after Newton) - lam(before), magnitude | 1e-22 (1e-24 to 1e-17) | +2.800e-22 (gamma -3.410e-24) | hit |
| max resident set | 3.4 GB (2.7 to 4.4) | 3.26 GB | hit |
| whole run | 55,500 s (45,000 to 70,000) | 54,882 s (15:14:42 wall, 973% CPU) | hit |
| exit code | 0 | 0 | hit |

Net: no misses outside the ranges. The point misses were the stored check (5x above), the factor (+6%), and the residual (50x above); Newton seconds were 9% below.
