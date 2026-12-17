# Forecast: gamma at D 3.009, M 320, 22-node state W61, on win2 (written 2026-12-17 before any check line)

Basis: dh370's runs of the same recipe at D 3.0095 (W45, `../../I1274-dh370/d3009500_m320_h22/`: checks plain 4.847e-24, stored 7.655e-24, control 3.474e-4, 32 s each; Newton 8085 and 7940 s; |F| 3.677e-28 then 1.508e-27; factor 33,958 s, pivots 2.36e-5..6.21e3; 3 iterations of 226, 177, 175 s; peak RSS 3.30 GB; i7-8700, 10 threads, Linux, alone or with two single-thread jobs) and D 3.00959375 (W42: 3.32 GB, factor 34,659 s).
W61 against W45: 2771 tilted steps (W45 2431), own plan 3459 (W45 2531), so the Newton step integrates 1.14 to 1.37 times more, about 10,000 s at dh370's speed. The factor works on M(sigma)'s blocks (22 nodes, M 320), not on the steps: dh370's 34,000 s stays the base.
This machine: Core Ultra 7 265K, 20 cores, Windows 11, BelowNormal, 10 threads, beside the D 100000 job (16 threads at Normal priority, 36 to 46% total CPU). I do not know the speed ratio to dh370 here: first Windows run of rii.py and of a 10-thread hp job beside that load. I take 0.6 of dh370's time with a wide range, and revise after the first check's seconds.
The stored check is the valley-layout offset (t5 m403), not the walk's |F| (W61: 1.700e-27 on the stored plan, 2 steps, 3220 s). Its values: 3.0e-25 (W32), 3.2e-25 (W42), 7.7e-24 (W45); it is not monotone in D.
Rate: sigma 9.08945 (t5, quadratic in (ln(D-3), ln lam) over the lowest 6 M 320 readings from W43; degrees 2 and 3 over 5 to 10 readings give 9.08945 to 9.08946). The fit's misses on lam at dh370's last four D: 9e-5, 1e-5, 7.6e-6, 2.7e-6; this D is 5e-4 below W45, so I expect a miss near 1e-5.
Memory: dh370's resident set was 3.3 GB at M 320, 22 nodes, with the factor in block storage. mm5's run at D 3.00884375 forecasts 5.3 GB in the factor. Here Python's working set plus hp's threads: I take 3.5 GB working set, commit 4.5 GB.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check, max abs F | 5e-24 | 1e-25 to 1e-22 | own plan: 4.8e-24 (W45), 1.6e-25 (W42), 3.0e-25 (W32); W61 has a longer own plan (3459 steps) |
| `stored` check | 5e-24 | 1e-25 to 1e-22 | 7.7e-24 (W45), 3.2e-25 (W42) |
| `control` | 3.4e-4 | 1e-5 to 1e-3 | 3.47e-4 (W45), 3.28e-4 (W42) |
| check seconds, each | 25 | 10 to 120 | 32 s (W45), here a faster core but a loaded machine, first Windows run |
| stop rule | go, P 0.95 | | |
| Newton max abs F after step 1 | 5e-28 | 1e-28 to 1e-25 | 3.7e-28 (W45), 2.1e-28 (W42): the floor of the residual, not proportional to the start |
| Newton max abs F after step 2 | 1.5e-27 | 1e-28 to 1e-26; P(gate: at most 1e-26) 0.85 | 1.5e-27 (W45, rose), 1.9e-27 (W42, rose) |
| Newton seconds per step | 6,000 | 3,000 to 12,000 | dh370 8,000 x 1.2 x 0.6; unknown speed ratio and load |
| factor seconds | 20,000 | 10,000 to 45,000 | dh370 34,000 x 0.6; the block LU at 10 threads beside another job |
| smallest / largest pivot | 2.4e-5 / 6e3 | 1e-6 to 1e-4 / 5e2 to 1e8 | 2.36e-5 / 6.21e3 (W45) |
| sign of M(sigma) | +0 | | W45, W42, W32 |
| lam | 9.0895 | 9.0885 to 9.0905 | sigma 9.08945; miss near 1e-5 |
| gamma = 1/lam | 0.110016 | 0.110004 to 0.110028 | |
| iterations to tol 1e-15 | 3 | 3 to 5 | W45: 3 with sigma 2.7e-6 below lam |
| seconds per iteration | 150 | 80 to 450 | 226, 177, 175 s (W45) x 0.6 to 1 |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-15 | 5.8e-27 (W45), 2.9e-25 (W42) |
| max resident set (python tree) | 3.5 GB | 2.6 to 5.5 GB | 3.30 GB (dh370), 5.3 GB forecast by mm5 at D 3.00884375 |
| commit peak | 4.5 GB | 3 to 8 GB | |
| whole run | 33,000 s (9.2 h) | 17,000 to 75,000 | 2 x 6,000 + 20,000 + 1,000 |
| exit code | 0 | P 0.9 | |

Timeline: start after the build; checks in about 3 min; Newton 1 about 1.7 h in, Newton 2 about 3.3 h, factor end about 8.9 h, run end about 9.2 h.

## Scored: Newton step 1 (read 16:23 UTC; rii_m320_block.log, gate.out; gate 1 passes)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 5e-28 (1e-28 to 1e-25) | 4.198e-28 (from 3.924e-25, a 935x cut), dDelta -2.670e-28 | hit |
| Newton seconds, step 1 | 6,000 (3,000 to 12,000) | 2283 | miss, below the range (2.6x faster than the point): dh370's 8,085 s x 1.2 would be 9,700 s, so this machine runs at about 0.24 of dh370's time at 10 threads, not 0.6 |
| gate 1 (cut at least 3x) | | passes | pass |
| resident set so far | 3.5 GB | 1.38 GB (commit 1.35 GB), cpu 22,490 s in 2,439 s | below the point; the factor is what sets the peak |

Revision, made before step 2's line and before the factor: speed ratio 0.24 of dh370. Step 2 about 2,300 s (due about 17:01 UTC); factor 34,000 x 0.24 = 8,200 s, I take 9,000 s (5,000 to 20,000; the factor's blocks are memory-bound and may not scale as the Newton step does); iterations 3 x 60 s (40 to 250); whole run about 15,500 s (4.3 h; 9,500 to 35,000), ending about 20:00 UTC. Memory in the factor is unchanged: 3.5 GB (2.6 to 5.5).

## Scored: Newton step 2 (read 17:00 UTC; gate 2 passes, the factor starts)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 2: max abs F after | 1.5e-27 (1e-28 to 1e-26) | 4.634e-28 (from 4.198e-28, rose 1.1x), dDelta +8.785e-31 | hit |
| Newton seconds, step 2 | 2,300 (revised) | 2259 (step 1: 2283) | hit |
| P(gate 2: at most 1e-26) | 0.85 | passes, no restart | hit |
| resident set at the factor's start | 3.5 GB | 1.84 GB (commit 1.81 GB) so far | factor still forming |

The factor started about 16:59 UTC; forecast 9,000 s, so the factor ends about 19:30 UTC, iterations after it.

## Scored: factor, iterations and end (read 20:40 UTC; rii_m320_block, rii_m320_block.log, chain.exit; exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 9,000 revised (5,000 to 20,000); first 20,000 (10,000 to 45,000) | 12,331 | hit (1.37x the revised point) |
| smallest / largest pivot | 2.4e-5 / 6e3 | 2.19e-5 / 1.254e4 | hit, the largest 2x above the point |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.0895 (9.0885 to 9.0905) | 9.089462219133499276 (sigma 9.08945 was 1.72e-5 below) | hit; miss of the fit 1.7e-5 (forecast near 1e-5) |
| gamma = 1/lam | 0.110016 (0.110004 to 0.110028) | 0.11001750993529408740 | hit |
| iterations to tol 1e-15 | 3 (3 to 5) | 3 (changes +1.222e-5, -2.275e-10, +6.2e-16; corrections 3.0e-6, 3.2e-13, 1.5e-18) | hit |
| seconds per iteration | 60 revised (40 to 250); first 150 (80 to 450) | 260.7, 209.3, 157.0 | first range hit; revised range missed by 4% on the first (the iterations ran at 0.6 to 1.0 of dh370's, not 0.24) |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-15) | 1.542e-23 | in range, 1,500x above the point; dh370's W45: 5.8e-27 (W45's state |F| 1.5e-27, here 4.6e-28) |
| lam(after Newton) - lam(before), magnitude | 3e-22 (1e-24 to 1e-17) | +4.314e-21 (gamma -5.222e-23) | hit |
| max resident set (python tree) | 3.5 GB (2.6 to 5.5) | 2.51 GB working set | miss, below the range |
| commit peak | 4.5 GB (3 to 8) | 2.49 GB | miss, below the range |
| whole run | 15,500 s revised (9,500 to 35,000); first 33,000 (17,000 to 75,000) | main run 17,719 s (15:43:33 to 20:38:52 UTC); wall 17,863 s with the checks; cpu 167,945 s | hit |
| exit code | 0 | 0 | hit |

The residual of the converged iterate is the one value that sits far from W45's. The iteration is the same code with the same tolerance, the factor's pivots are of the same size, and the state's own |F| is lower, so I do not have the cause; the difference to dh370's value is recorded here, not explained. lam changes by 4.3e-21 between the products at the state before and after the Newton steps, so the residual does not move lam at the quoted digits.
Net misses: the Newton and factor speed (2.6x and 1.4x off the first forecast, in the direction of this machine being faster), the memory (below), the residual (in range but far from the point).
