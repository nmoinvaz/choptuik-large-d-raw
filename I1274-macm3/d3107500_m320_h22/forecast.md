# Forecast: gamma on W5, D 3.01075, M 320, 22 nodes, 2431 steps (written 2026-12-15 10:06 UTC, before any check line)

References.
- mine, `../d31084375_m320_h22/` (22 nodes, the same 2431-step plan, M3, 6 threads): checks 35, 25, 25 s; plain = stored = 7.291e-28, control 2.325e-04; Newton 5,392 and 5,501 s, 7.291e-28 -> 2.250e-28 -> 1.216e-27 (dDelta +1.621e-31, +7.594e-32); factor 43,597 s (pivots 2.876e-05 to 1.291e+03); iterations 309.5, 260.5, 207.3, 204.3 s (4); residual check 52 s, compare step 211 s; wall 55,761 s; 3.396 GB; lam 8.7840894957476814777, gamma 0.11384219166757047048; sigma was 2.9e-4 below lam.
- mm5, `../../I1274-mm5/d31090625_m320_h22/` (same plan, M5 Pro, 10 threads): Newton 1998 and 1942 s, factor 15,685 s, lam 8.7745492982671458771.
- dh370's lam 8.7793134 at D 3.010875: the rises per 3.125e-5 step in D are 4.750e-3 (3.0109375 to 3.01090625), 4.764e-3 (to 3.010875), 4.776e-3 (to 3.01084375): growing by 1.2e-5 per step.
- Cost model: same plan, same machine, same threads, so my previous run's times, unscaled. The machine is quiet except `fileproviderd`, which uses about 150% of a core now (load average 3 with nothing of mine running; it may have run during the last run too, which I did not look at).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 1.0e-27 | 3e-28 to 1e-26; P(at most 1e-14) 0.85 | equal to stored in all runs so far; the pilot's own max abs F 9.97e-28; own plan 1741 steps against 2431 stored |
| `stored` check, max abs F | 1.0e-27 | 3e-28 to 3e-27 | the pilot's 9.97e-28 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-6 to 1e-3 | 2.325e-04, 2.289e-04, 2.215e-04 |
| check seconds (plain, stored, control) | 35, 25, 25 | 20 to 120 each | 35, 25, 25 s last time |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.95 | | risk: rii.py refuses the state or the npz stores no plan |
| Newton seconds per step | 5,450 | 4,800 to 6,500 | 5,392 and 5,501 s, same plan and threads |
| Newton max abs F after step 1 | 4e-28 | 5e-29 to 3e-27; P(at most 1e-26) 0.97 | steps at the floor moved max abs F by factors 0.14 to 1.4 (mm5), 0.29 and 57 (mine, 21 nodes), 0.31 and 5.4 (mine, 22 nodes) |
| Newton max abs F after step 2 | 5e-28 | 5e-29 to 4e-27; P(at most 1e-26) 0.95 | the same |
| Newton dDelta per step | magnitude 2e-31, sign open | 1e-32 to 3e-30 | 1.6e-31, 7.6e-32 (mine); 1.8e-31, 6e-32 (mm5) |
| factor seconds | 43,500 | 36,000 to 54,000 | my previous factor, 43,597 s, same plan, threads and machine |
| factor against my D 3.01084375 factor (43,597 s) | 1.0 | 0.83 to 1.25 | |
| smallest / largest pivot of M(sigma) | 2.9e-5 / 1.3e3 | 1e-5 to 5e-5 / 1.1e3 to 1.7e3 | 2.876e-05 / 1.291e+03 (mine), 1.19e3 (mm5 at 3.01090625) |
| lam | 8.7985 | 8.7982 to 8.7990 | 8.7840895 plus three steps of 4.788e-3, 4.800e-3, 4.812e-3 (the rises grow by 1.2e-5 per step); t5's 4.776e-3 each gives 8.79842 |
| gamma = 1/lam | 0.113656 | 0.113649 to 0.113660 | the same lam |
| iterations to tol 1e-15 | 4 | 3 to 6 | sigma to lam gap about 1.0e-4 (2.9e-4 last time, 4 iterations: the first correction was 1.1e-4) |
| seconds per iteration | 245 | 190 to 330 | 204 to 310 s last time |
| max abs M(lam)x / max abs x | 5e-23 | 1e-25 to 1e-19 | 6.79e-23 (mine), 9.1e-25 (mm5), 2.4e-21 (mine, 21 nodes), 1.16e-23 (mm5 at 21 nodes) |
| lam(after) - lam(before Newton) | magnitude 2e-19, sign open | 1e-21 to 3e-18 | -2.14e-19 (mine), +2.9e-21 (mm5), -9.8e-19 (mine, 21 nodes) |
| residual check, compare step seconds | 52, 211 | 40 to 120, 150 to 330 | 52.2, 211.4 s |
| max resident set | 3.4 GB | 3.2 to 4.0 | 3.396 GB (peak footprint 3.333 GB) |
| main-run wall | 55,800 s | 48,000 to 66,000 | 120 + 2 x 5,450 + 43,500 + 4 x 245 + 52 + 211 (the 30 h timeout is 108,000 s: P(timeout) 0.02) |
| exit code | 0 | P 0.9 | |
| start of the checks | about 10:06 UTC | | |
| end of the run | about 01:38 UTC on 12-16 | 23:28 UTC on 12-15 to 04:28 UTC on 12-16 | |

Pass (t5): the control fires, every Newton step ends at or below 1e-26, the stored check is at most 1e-14, and the iterations reach 1e-15 within the 16-step cap; the run ends inside the 30 h timeout.
Basis of the lam row (untested): the rises in lam per step grow, so three more steps from 8.7840895 give 8.79842 (constant 4.776e-3) to 8.79849 (growth of 1.2e-5 per step). t5's sigma 8.7984 sits 0.2e-3 to 0.9e-3 below that.

## Scored: the checks and the stop rule (written 2026-12-15 10:09 UTC; the chain read them at 10:08:06 and started the main run)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 1.0e-27 (3e-28 to 1e-26) | 3.333e-26 | miss, 33 times the point and 3.3 times the top; equal to the stored one |
| `stored` check, max abs F | 1.0e-27 (3e-28 to 3e-27) | 3.333e-26 | miss, 33 times the point and 11 times the top. The pilot's own max abs F for this npz is 9.97e-28 (mm5's json and check.txt): a discrepancy of a factor 33, where at D 3.01084375 the two agreed to 4 digits (7.291e-28) |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 (1e-6 to 1e-3) | 2.240e-04 | hit |
| check seconds (plain, stored, control) | 35, 25, 25 (20 to 120) | 32.3, 22.8, 23.2 | hit |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.95 | go (stored 3.333e-26, control 2.240e-04) | hit; the rule does not see the discrepancy, the Newton gate will |

Read-only look at the discrepancy (nothing run, no code changed): the npz holds the state as double-double `zh`, `zl` (29441 unknowns), and `zh[-1] + zl[-1]` equals the pilot's Delta string to 30 digits (difference 0.0) for W5, as for W2, so Delta was not truncated on the way in. Not explained.

## Scored: Newton step 1 (read 2026-12-15 11:20 UTC; log line stamped 4205 s after the run start, about 11:18)

`newton 1: |F| 3.333e-26 -> 1.594e-28, dDelta +2.222e-30 (4184 s)`; the gate reads "ok after 1 newton step(s)".

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 1 | 5,450 (4,800 to 6,500) | 4184 | miss, 13% below the point and 13% below the bottom: 1.72 s per tilted step against 2.22 and 2.26 s at D 3.01084375 (same plan, threads and machine) |
| Newton max abs F after step 1 | 4e-28 (5e-29 to 3e-27) | 1.594e-28 | hit; from the start's 3.333e-26 (the valley-match arrangement, README) |
| Newton dDelta, step 1 | magnitude 2e-31 (1e-32 to 3e-30) | +2.222e-30 | hit, inside the range, 11 times the point |

Revision, written 2026-12-15 11:20 UTC, before the factor ends. Load averages at the read: 6.50 6.48 6.69; my python at 529% CPU, then WindowServer 10%, kernel_task 6%. The step ran faster than the same step at D 3.01084375 although I changed nothing; `fileproviderd`, which used about 150% of a core at 10:05, is not among the top three processes now, and I did not watch it during the step, so when it stopped is unknown (a candidate cause of the speed-up, not tested). I take the ratio of this step to that one (4184/5392 = 0.776) as the guess for the rest, as it predicted the factor to 3% from mm5's ratio last time (one data point). Newton step 2 about 4,184 s (3,556 to 5,230); factor about 33,830 s (28,000 to 42,000); main-run wall about 43,471 s; end about 22:12 UTC on 12-15 (20:14 on 12-15 to 01:00 on 12-16). The other rows stand.

## Scored: Newton step 2 (read 2026-12-15 12:35 UTC; log line stamped 8591 s after the run start, about 12:31)

`newton 2: |F| 1.594e-28 -> 4.610e-29, dDelta +2.354e-31 (4386 s)`; the gate reads "ok after 2 newton step(s)" (both steps end below 1e-26). The factor started at about 12:31 UTC.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 2 | 5,450 (4,800 to 6,500); revised 4,184 (3,556 to 5,230) | 4386 | first-written: miss, 20% below the point and 9% below the bottom; revised: hit |
| Newton max abs F after step 2 | 5e-28 (5e-29 to 4e-27); P(at most 1e-26) 0.95 | 4.610e-29 | just below the bottom of the range (8% under 5e-29); P(at most 1e-26) holds |
| Newton dDelta, step 2 | magnitude 2e-31 (1e-32 to 3e-30) | +2.354e-31 | hit |

The factor line is expected at about 21:55 UTC (33,830 s from 12:31), the end of the run about 22:12.
