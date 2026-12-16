# Forecast: gamma on mm5's 22-node walk state W29 at D 3.01, M 320 (written 2026-12-15 15:13 UTC, before any check line)

Machine dh170 (i7-7700, 4 cores / 8 threads, AVX2), 8 threads, nice 10, alone (nothing else of mine runs).
Reference runs, all M 320 and 22 nodes, sigma near lam: R1fin at D 3.0109375 here at 4 threads alone for Newton step 2, the factor and the iterations (`../d3109375_m320_h22/`):
Newton steps 28,366 s (beside c) and 10,355 s (alone), factor 46,288 s, iterations 307, 252, 206, 202 s, compare 203 s, wall 86,397 s, peak 3.049 GB, lam 8.7697970654883007274,
gamma 0.11402772407759473957, 4 iterations at sigma 4.0e-4 below lam. mm5's 22-node F at D 3.01090625 (10 threads): Newton 1,998 and 1,942 s, factor 15,685 s, iterations 171-228 s.
My job 2 (D 3.028 M 320 21 nodes, 8 threads, contended by builds): factor 40,646 s. 8 threads on 4 cores gain about 1.3 over 4 threads, not 2.
Input W29: D 3.01, M 320, 22 nodes, 2431 tilted steps (own plan 2057), converged at 5 Newton calls, |F| 5.485e-27, Delta 2.0645998659857332494488082943608390899884169593752.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 5.5e-27 | 3e-27 to 1e-9; P(at most 1e-14) 0.7 | equal to the stored one at D 3.01090625 and D 3.0109375, where the own plan also had fewer steps |
| `stored` check, max abs F | 5.5e-27 | 3e-27 to 1e-26 | W29's own |F| 5.485e-27 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.4e-4 | 1e-6 to 1e-3 | 2.213e-4 (D 3.0109375), 2.289e-4 (3.01090625); the margin here is a little smaller (3.5e-4 against 5.7e-4) |
| check seconds (plain, stored, control) | 70, 45, 60 | 30 to 200 | 213, 128, 185 s at 4 threads beside c; alone and at 8 threads about 3 times less |
| stop rule | go, P 0.9 | | risk: the chart at D 3.01 sits closer to its margin |
| Newton seconds per step | 8,000 | 6,000 to 10,500 | 10,355 s at 4 threads alone, divided by the 8-thread gain 1.3 |
| Newton max abs F after step 1 | 1.5e-27 | 3e-28 to 1.2e-26 | start 5.5e-27, three higher than the last two runs' 2.5e-27 |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 | 2e-28 to 1e-26; P(below 1e-26 after each step) 0.8 | 4.9e-28 and 6.7e-28 at D 3.0109375 |
| Newton dDelta per step | magnitude 3e-31, sign open | 3e-32 to 1e-29 | +7.9e-32 and -3.6e-31 at D 3.0109375 |
| factor seconds, 8 threads | 36,000 | 27,000 to 48,000 | 46,288 s at 4 threads alone, over 1.3 |
| pivots smallest / largest | 2.9e-5 / 1.3e3 | 1e-5 to 6e-5 / 7e2 to 3e3 | 2.89e-5 / 1.31e3 at D 3.0109375 and D 3.01090625 |
| iterations to tol 1e-15 | 5 | 4 to 6 | sigma 8.9176 from t5's fit, lam itself 8.9177; the 21-node runs started 4e-4 off and needed 4 |
| seconds per iteration | 210 | 150 to 300 | 307, 252, 206, 202 s at 4 threads |
| lam | 8.9177 | 8.9170 to 8.9190 | t5's fit gives sigma 8.91777 (degree 2 and 3 over 5-10 readings: 8.9175 to 8.9178; one outlier 8.9189); lam about 1e-4 above it |
| gamma = 1/lam | 0.112137 | 0.11211 to 0.11215 | 1/8.9177; the 21-node rows' dgamma/dD about 1.97 from D 3.0109375 gives 0.11218 and is steeper than the fit |
| max abs M(lam)x / max abs x | 3e-22 | 1e-25 to 1e-15 | 3.286e-22 at D 3.0109375 |
| lam(after) - lam(before Newton) (compare step) | magnitude 1e-19 | 1e-21 to 1e-17 | +1.031e-18 at D 3.0109375, 2.9e-21 at 3.01090625 |
| max resident set | 3.3 GB | 3.0 to 4.2 | 3.049 GB at 4 threads; 8 threads add buffers |
| total wall | 53,000 s (14.7 h) | 40,000 to 70,000 | checks 175 + 2 Newton 16,000 + factor 36,000 + 5 iterations 1,050 + residual 250 + compare 210 |
| exit code | 0 | P 0.9 | |
| end of the run | about 05:57 UTC 16 Dec | 02:20 to 10:40 | starts 15:13 |

Pass (t5): the control fires (above 1e-10), the stored check is at most 1e-14, each Newton step ends below 1e-26, the iterations reach 1e-15 within the 16-step cap.

## Scored: the checks (read 15:16 UTC 15 Dec; rule decided 15:15:53 UTC: go)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` max abs F | 5.5e-27 (3e-27 to 1e-9) | 8.596e-25 | inside the range, 160 times above the point |
| `stored` max abs F | 5.5e-27 (3e-27 to 1e-26) | 8.595e-25 | miss: 160 times above the forecast and 160 times above W29's own |F| 5.485e-27, though far under the 1e-14 limit; plain and stored agree to 4 digits, so the plan is not the cause (cause (t5, 15:17 UTC): rii.py matches at the valley node (match 6), mm5's walk solver at the state's match node; the 21-node D 3.0109375 read 2.504e-27) |
| `control` max abs F | 2.4e-4 (1e-6 to 1e-3) | 2.832e-04 | hit, 18% above |
| check seconds (plain, stored, control) | 70, 45, 60 | 42, 30, 30 | hit, 0.5 to 0.7 of the point |
| stop rule | go, P 0.9 | go | hit |

Checks took 103 s in all (the unit's own rule line at 15:15:53). The main run started then; `i1274w29w` (watch_newton.sh, tested on a planted line: stops a dummy unit on 2.1e-25, quiet on 3.7e-29) watches its Newton lines.

## Scored: Newton steps (read 23:43 UTC 15 Dec)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1 seconds | 8,000 (6,000 to 10,500) | 13,311 | miss, 1.66 times the point and 1.27 times the top of the range |
| Newton step 2 seconds | 8,000 (6,000 to 10,500) | 13,498 | miss, 1.69 times; 13 of its minutes overlapped the m55e build (niced), not enough to matter |
| Newton max abs F after step 1 | 1.5e-27 (3e-28 to 1.2e-26) | 4.404e-28 | inside, 0.3 of the point |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 (2e-28 to 1e-26) | 1.829e-27 | inside; gate passes |
| Newton dDelta per step | magnitude 3e-31 | +3.829e-30, +2.618e-31 | step 1 above the range (10 times the top), step 2 inside |

Why the steps ran long (t5's question, 23:43 UTC): nothing else of mine ran in step 1's hours (15:16 to 19:00 UTC; this chain, its watcher and idle waiters), and the m55e build overlapped only the last 13 minutes of step 2. The load average is 8.6 to 9.5 on 8 threads (i.e. this job alone); the process runs 8 worker threads at about 94% each; the clock is 3.8 GHz, governor performance, turbo on. The work is 2.8% more than D 3.0109375's (5712 tilted steps against 5556). So the forecast's premise was wrong: 8 threads on 4 cores (hyper-threads) did not gain 1.3 over 4 threads alone, they lost 1.25 (13,311 s against 10,355 s at 4 threads alone, 1.03 times the work). Not tested: only a 4-thread run of the same step would separate hyper-thread contention from anything else.

## Scored: the factor (read 13:28 UTC 16 Dec; the line came at 79,954 s of the run, 13:28:27 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds, 8 threads | 36,000 (27,000 to 48,000) | 53,115 | miss, 1.48 times the point and above the range; the 4-thread factor of D 3.0109375 was 46,288 s, so 8 hyper-threads cost 1.15 times here (the Newton steps cost 1.25 times) |
| factor seconds, my 23:50 UTC hc estimate | 58,000 (46,000 to 58,000) | 53,115 | inside; 8% below the point |
| pivots smallest | 2.9e-5 (1e-5 to 6e-5) | 2.62e-5 | hit |
| pivots largest | 1.3e3 (7e2 to 3e3) | 3.40e3 | miss, 2.6 times the point and above the range (2.89e-5 / 1.31e3 at D 3.0109375) |
| sign, ln\|det\| | sign +0, nan as at D 3.0109375 | sign +0, nan | hit |

## Scored: the end (read 13:50 UTC 16 Dec; the unit ended 13:50:07 UTC, rc 0)

Result: lam 8.9177931589197778307, gamma 0.11213536602379899876, sigma 8.9176, 4 iterations to correction 6.674e-19 (tol 1e-15), max|M(lam) x| / max|x| 9.098e-24, wall 81,254 s (22:34:14), peak resident set 3.236 GB, cpu 763%.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| iterations to tol 1e-15 | 5 (4 to 6) | 4 (corrections 6.050e-5, 8.738e-11, 4.958e-15, 6.674e-19) | hit, at the low edge |
| seconds per iteration | 210 (150 to 300) | 328.6, 269.9, 216.6, 213.2 (the first carries 6 evaluations, the second 5) | first misses the range, the last two hit |
| lam | 8.9177 (8.9170 to 8.9190) | 8.9177931589 (sigma + 1.932e-4) | hit, 9.3e-5 above the point |
| gamma = 1/lam | 0.112137 (0.11211 to 0.11215) | 0.1121353660 | hit, 1.6e-6 below the point |
| max abs M(lam)x / max abs x | 3e-22 (1e-25 to 1e-15) | 9.098e-24 | inside, 33 times below the point |
| lam(after) - lam(before Newton) | magnitude 1e-19 (1e-21 to 1e-17) | -3.066e-20 (the step moves lam by +3.066e-20; gamma +3.855e-22) | inside, 3 times below |
| compare step seconds | | 217.3 | |
| max resident set | 3.3 GB (3.0 to 4.2) | 3.236 GB | hit |
| total wall | 53,000 s (40,000 to 70,000) | 81,254 | miss, 1.53 times the point and 1.16 times the top of the range; the Newton steps (26,809 s against 16,000) and the factor (53,115 against 36,000) are the whole miss |
| exit code | 0 | 0 | hit |
| end of the run | about 06:00 UTC 16 Dec (range 02:00 to 10:00) | 13:50 UTC 16 Dec | miss |

Pass (t5): the control fired (2.832e-04), Newton |F| 4.404e-28 and 1.829e-27 are below 1e-26, the iterations reached 1e-15 within the 16-step cap (4). All three hold.
Cost of 8 threads on 4 cores (hyper-threads), against the 4-thread alone runs of D 3.0109375 (5556 tilted steps; W29 has 5712): Newton step 13,311 and 13,498 s against 10,355 s (1.29 and 1.30; 1.25 on the work), factor 53,115 against 46,288 s (1.15), iterations 328.6 to 213.2 against 306.9 to 201.7 s (1.07 to 1.06).
