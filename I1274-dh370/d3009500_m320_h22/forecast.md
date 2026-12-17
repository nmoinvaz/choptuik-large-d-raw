# Forecast: gamma at D 3.0095, M 320, 22-node state W45 (written 2026-12-16 before any check line)

Basis: my run at D 3.00959375 (`../d30959375_m320_h22/`, same recipe and build, main 55e8acb2, alone on the machine for the checks, Newton steps and factor): checks plain 1.585e-25, stored 3.227e-25, control 3.280e-4, Newton 7889 and 7891 s (1.386 s per plan step, 5691 plan steps), |F| 2.136e-28 then 1.898e-27 (step 2 rose), factor 34,659 s, pivots 2.41e-5..4.05e3, 3 iterations (437, 364, 297 s; two outside single-thread processes ran beside them), residual 2.9e-25, lam 8.9856775639, wall 51,931 s, 3.32 GB. Before it, D 3.00990625 (main 937cee01c): stored 3.030e-25, Newton 7844 and 7887 s, |F| 6.8e-28 then 2.5e-28, factor 34,306 s, 4 iterations, lam 8.9332455839.
The stored check is the valley-layout offset, not the walk's final |F| (t5 m403): mm5's planchk (raw 92e2a51cad) gives W38 7.6e-25, W41 8.8e-25, W42 3.2e-25 (mine 3.227e-25), not monotone in D; W45 is not in that set. W45's own final |F| is 1.947e-27 (W42's 7.8e-28).
Rate: sigma 9.00169 is t5's quadratic; mine through the lowest 3 or 4 of my rows gives 9.001692. The fit's misses on lam: 9e-5, 1e-5, 7.6e-6 at the last three D. The step from W42 is 3.1e-4 in D (3.00959375 to 3.0095), the shortest so far, so I expect the miss at 1e-5 or less.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 3e-25 | 1e-26 to 5e-24 | own plan: 1.585e-25 at W42, 3.03e-25 at W32 |
| `stored` check | 4e-25 | 3e-26 to 5e-24 | 3.0e-25, 3.2e-25 at W32, W42; planchk's 7.6e-25 to 8.8e-25 at W38, W41 |
| `control` | 3.3e-4 | 1e-5 to 1e-3 | 3.28e-4 at W42, 3.12e-4 at W32 |
| check seconds, each | 30 | 15 to 90 | 39, 20, 20 s at W42 |
| stop rule | go, P 0.95 | | |
| Newton max abs F after step 1 | 4e-28 | 1e-28 to 3e-26 | 2.1e-28 (W42), 6.8e-28 (W32) |
| Newton max abs F after step 2 | 1e-27 | 1e-28 to 1e-26; P(gate: at most 1e-26) 0.85 | 1.9e-27 (W42, rose), 2.5e-28 (W32), 2.1e-27 (W4, rose) |
| Newton seconds per step | 7,900 | 6,800 to 9,500 | 7889 and 7891 s at W42 on this build, alone; more if outside load returns |
| factor seconds | 34,500 | 27,000 to 42,000 | 34,659 s (W42), 34,306 s (W32) |
| smallest / largest pivot | 2.5e-5 / 4e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | 2.41e-5 / 4.05e3 (W42), 2.58e-5 / 3.82e3 (W32) |
| sign of M(sigma) | +0 | | W42, W32, W4 |
| lam | 9.00169 | 9.0014 to 9.0022 | sigma 9.00169; fit misses 7.6e-6 to 9e-5 |
| gamma = 1/lam | 0.111090 | 0.111084 to 0.111094 | |
| iterations to tol 1e-15 | 3 | 3 to 5 | W42: 3 with sigma 7.6e-6 below lam; W32: 4 with 4.6e-5 |
| seconds per iteration | 260 | 170 to 450 | W42: 437, 364, 297 under outside load; W32: 267, 220, 176, 176 alone |
| max abs M(lam)x / max abs x | 3e-26 | 1e-27 to 1e-15 | 2.9e-25 (W42), 6.7e-27 (W32) |
| lam(after Newton) - lam(before), magnitude | 3e-22 | 1e-24 to 1e-17 | 6.0e-22 (W42), 2.3e-23 (W32) |
| max resident set | 3.3 GB | 2.6 to 4.2 | 3.32 GB (W42), 3.29 GB (W32) |
| whole run | 51,500 s (14.3 h) | 42,000 to 64,000 | 51,931 s (W42) |
| exit code | 0 | P 0.9 | |

Timeline from a start at about 22:55 UTC: Newton step 1 about 01:07 UTC 12-17, step 2 about 03:19, factor end about 12:55, run end about 13:20.

## Scored: the checks and the stop rule (read 22:52 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check | 3e-25 (1e-26 to 5e-24) | 4.847e-24 (own plan) | in range, 16x above the point, at the top |
| `stored` check | 4e-25 (3e-26 to 5e-24) | 7.655e-24 | miss, above the range (19x the point, 1.5x the top) |
| `control` | 3.3e-4 (1e-5 to 1e-3) | 3.474e-4 | hit |
| check seconds | 30 (15 to 90) | 66 (plain, own plan), 32, 32 | hit; 1.6x the W42 stored 20 s, with another job's processes beside it |
| stop rule | go | go (stored 7.655e-24, control 3.47e-4), main run started 22:49:18 UTC | hit |

The miss: mm5's commit message for W45 and W46 (a44acf558) gives the per-point checks' own |F| as 2.534e-24 and 6.593e-24, so the valley offset is up an order of magnitude from W42's 3.2e-25 (the planchk set W37-W44 had no W45); I forecast from W32 and W42 alone and read past it. Stored is 7.655e-24, 2.4e-5 of 1e-14, so the rule is not near its bound. Revision of the Newton step 1 forecast, made before its line: the cuts so far (1511x at W42, 443x at W32) land at the residual's floor, 2e-28 to 7e-28, not proportionally below the start, so I keep that floor for a start 24x higher and widen the top: step 1 max abs F 1e-27 (2e-28 to 1e-25; was 4e-28, 1e-28 to 3e-26); step 2 stays 1e-27 (1e-28 to 1e-26) with P(gate) 0.8 (was 0.85). Step 1 is due about 01:00 UTC 12-17.

## Scored: Newton step 1 (read 01:07 UTC 12-17; run.log, gate.out; gate 1 passes)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 1e-27 revised (2e-28 to 1e-25); first 4e-28 (1e-28 to 3e-26) | 3.677e-28 (from 7.655e-24, a 20,800x cut), dDelta -3.814e-27 | hit on both; the floor held: 2.1e-28 (W42), 3.7e-28 here |
| Newton seconds, step 1 | 7,900 (6,800 to 9,500) | 8085 (W42: 7889, 7891; +2.5%) | in range; the outside `tsearch.py` pair (85% CPU each) ran the whole step |
| gate 1 (cut at least 3x) | | passes | pass |

dDelta is 3.8e-27 against W42's 1.5e-28: the start's offset is larger, and the step moved Delta by the amount that the offset implies. Step 2 is due about 03:22 UTC.

## Scored: Newton step 2 (read 03:20 UTC 12-17; run.log, gate.out; gate 2 passes, factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 2: max abs F after | 1e-27 (1e-28 to 1e-26) | 1.508e-27 (from 3.677e-28: it rose 4.1x), dDelta +5.830e-32 | hit |
| Newton seconds, step 2 | 7,900 (6,800 to 9,500) | 7940 (step 1: 8085; W42: 7889, 7891) | hit |
| P(gate 2: at most 1e-26) | 0.8 | passes, no restart | hit |

The residual rose again, as at W42 (2.1e-28 to 1.9e-27) and W4: the noise level of about 1e-27. dDelta is 5.8e-32, the smallest yet. The factor started 03:19 UTC (forecast 34,500 s, so about 12:55 UTC; the iterations end about 13:20).

## Scored: factor (read 12:45 UTC 12-17; run.log)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,500 (27,000 to 42,000) | 33,958 (W42: 34,659, W32: 34,306) | hit |
| smallest pivot | 2.5e-5 (1e-6 to 1e-4) | 2.36e-5 | hit |
| largest pivot | 4e3 (5e2 to 1e8) | 6.21e3 | hit, 1.6x above the point |
| sign of M(sigma) | +0 | +0 | hit |

## Scored: iterations and end (read 12:58 UTC 12-17; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| lam | 9.00169 (9.0014 to 9.0022) | 9.0016927127268573684 | hit (sigma 9.00169 was 2.7e-6 below lam; the fit's last misses: 9e-5, 1e-5, 7.6e-6, now 2.7e-6). My 3-row and 4-row quadratics gave 9.0016921 and 9.0016920 (7e-7 and 7e-7 below), the 4-row cubic 9.0016926 (1e-7 below) |
| gamma = 1/lam | 0.111090 (0.111084 to 0.111094) | 0.11109021735280639482 | hit |
| iterations to tol 1e-15 | 3 (3 to 5) | 3 (last change +6.6e-18, correction 1.5e-20) | hit |
| seconds per iteration | 260 (170 to 450) | 226.1, 177.4, 175.4 | hit |
| max abs M(lam)x / max abs x | 3e-26 (1e-27 to 1e-15) | 5.797e-27 | hit, 5x below the point |
| lam(after Newton) - lam(before), magnitude | 3e-22 (1e-24 to 1e-17) | +1.003e-23 (gamma -1.238e-25) | in range, 30x below the point |
| max resident set | 3.3 GB (2.6 to 4.2) | 3.30 GB | hit |
| whole run | 51,500 s (42,000 to 64,000) | 50,816 s (14:06:56 wall) | hit |
| exit code | 0 | 0 | hit |

Net: one miss, the stored check at the start (7.655e-24 against a range to 5e-24; I read past mm5's own |F| 2.534e-24 for W45). Everything after it hit or was in range, with the outside `tsearch.py` load gone by the iterations (226, 177, 175 s).
