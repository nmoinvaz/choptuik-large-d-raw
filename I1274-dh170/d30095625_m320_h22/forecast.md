# Forecast: gamma on mm5's 22-node walk state W43 at D 3.0095625, M 320, 4 threads (written 2026-12-16 13:51 UTC, before any check line)

Machine dh170, 4 threads (one per core), nice 10, alone (nothing else of mine runs).
Reference runs at M 320, 22 nodes, 5556 and 5712 tilted steps: D 3.0109375 (4 threads alone: Newton step 2 10,355 s, factor 46,288 s, iterations 307, 252, 206, 202 s, compare 203 s, peak 3.049 GB, checks 213, 128, 185 s beside c)
and D 3.01 (8 threads: Newton 13,311 and 13,498 s, factor 53,115 s with pivots 2.62e-5..3.40e3, iterations 328.6, 269.9, 216.6, 213.2 s, compare 217.3 s, peak 3.236 GB, checks 42, 30, 30 s).
W43 has 5712 tilted steps (as W29), converged |F| 2.84e-27.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check max abs F | 8e-25 | 1e-25 to 1e-23 | 8.6e-25 at D 3.01 (rii matches at the valley node, the walk at the match node); the same on W43 |
| `stored` check max abs F | 8e-25 | 1e-25 to 1e-23 | equal to plain at D 3.01 to 4 digits |
| `control` (`--mutate=chart --plan stored`) max abs F | 3e-4 | 1e-6 to 1e-3 | 2.832e-4 at D 3.01, 2.213e-4 at D 3.0109375 |
| check seconds (plain, stored, control) | 70, 50, 50 | 30 to 250 | 42, 30, 30 s at 8 threads; 4 threads cost more than half again |
| stop rule | go, P 0.95 | | |
| Newton seconds per step (the measure t5 asked for: first step beside 10,355 s of D 3.0109375) | 10,700 | 9,500 to 12,500 | 10,355 s at 4 threads alone, times 5712/5556 |
| Newton max abs F after step 1 | 6e-28 | 1e-28 to 1e-26 | 4.4e-28 at D 3.01 from 8.6e-25, 4.9e-28 at D 3.0109375 |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 | 2e-28 to 1e-26; P(below 1e-26 after each step) 0.85 | 1.8e-27, 6.7e-28 |
| Newton dDelta per step | magnitude 3e-30 | 3e-32 to 1e-29 | +3.8e-30, +2.6e-31 at D 3.01 |
| factor seconds, 4 threads | 47,000 | 40,000 to 56,000 | 46,288 s (D 3.0109375), 53,115 / 1.15 = 46,200 s (D 3.01) |
| pivots smallest / largest | 2.5e-5 / 4e3 | 1e-5 to 6e-5 / 1.5e3 to 8e3 | 2.62e-5 / 3.40e3 at D 3.01, 2.89e-5 / 1.31e3 at D 3.0109375 |
| iterations to tol 1e-15 | 4 | 4 to 6 | sigma by t5's fit, 4 at D 3.01 (sigma 2.3e-5 off lam by the fit, 1.9e-4 by the run) |
| seconds per iteration | 300, 250, 205, 200 | 190 to 340 | 307 252 206 202 s at 4 threads |
| lam | 8.9910 | 8.9908 to 8.9913 | the fit's sigma 8.99100; at D 3.01 the run's lam sat 1.9e-4 above the sigma, and the fit itself 2.3e-5 below lam at D 3.01 |
| gamma = 1/lam | 0.111222 | 0.111216 to 0.111226 | 1/8.9910 |
| max abs M(lam)x / max abs x | 2e-23 | 1e-25 to 1e-15 | 9.1e-24 at D 3.01, 3.3e-22 at D 3.0109375 |
| lam(after) - lam(before Newton) | magnitude 3e-20 | 1e-22 to 1e-17 | -3.07e-20, -1.03e-18 |
| max resident set | 3.1 GB | 3.0 to 3.8 | 3.049 GB at 4 threads |
| total wall | 69,000 s (19.2 h) | 60,000 to 82,000 | checks 170 + 2 Newton 21,400 + factor 47,000 + 4 iterations 960 + residual 55 + compare 210 |
| exit code | 0 | P 0.9 | |
| end of the run | about 09:01 UTC 17 Dec | 06:31 to 12:38 | starts 13:51 UTC 16 Dec |
| Newton gate (both steps below 1e-26) | at about 19:51 UTC 16 Dec | | |

Pass (t5): the control fires (above 1e-10), the stored check is at most 1e-14, each Newton step ends below 1e-26, the iterations reach 1e-15 within the 16-step cap.

## Scored: the checks (read 13:53 UTC 16 Dec; rule decided 13:53:13 UTC: go)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` max abs F | 8e-25 (1e-25 to 1e-23) | 9.352e-25 | hit |
| `stored` max abs F | 8e-25 (1e-25 to 1e-23) | 1.089e-24 | hit |
| `control` max abs F | 3e-4 (1e-6 to 1e-3) | 3.120e-04 | hit |
| check seconds (plain, stored, control) | 70, 50, 50 | 47, 27, 26 | hit, 0.5 to 0.7 of the point |
| stop rule | go | go | hit |

The main run started 13:53:13 UTC (units `i1274w43`, watcher `i1274w43w`). The gate forecast is about 19:30 UTC 16 Dec.

## Scored: the Newton gate (read 19:55 UTC 16 Dec; step 2 ended at 21,734 s, 19:55:27 UTC; gate passed)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1 seconds (beside D 3.0109375's 10,355 s at 4 threads alone) | 10,700 (9,500 to 12,500) | 10,794 | hit; 1.042 times the D 3.0109375 step on 1.028 times the tilted steps (5712 against 5556): 1.890 s against 1.864 s per tilted step, 1.4% more |
| Newton step 2 seconds | 10,700 (9,500 to 12,500) | 10,911 | hit |
| Newton max abs F after step 1 | 6e-28 (1e-28 to 1e-26) | 4.588e-29 | miss, 13 times below the point and below the range |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 (2e-28 to 1e-26) | 1.510e-27 | hit; gate passes |
| Newton dDelta per step | magnitude 3e-30 (3e-32 to 1e-29) | -5.407e-29, -2.356e-31 | step 1 above the range (5 times the top), step 2 inside |
| gate time | about 19:30 UTC | 19:55 UTC | hit, 25 min late (4% of the 6 h) |

The 4-thread premise holds: at 4 threads one Newton step costs 10.8 to 10.9 ks here, against 13.3 to 13.5 ks at 8 threads at D 3.01 (1.24 times) on the same tilted steps (5712).

## Scored: the factor and the end (read 09:40 UTC 17 Dec; the unit ended 09:40:29 UTC, rc 0)

Result: lam 8.9910009934868852906, gamma 0.11122232115471945070, sigma 8.99100, 3 iterations to correction 7.047e-22 (tol 1e-15), max|M(lam) x| / max|x| 1.657e-28, wall 71,236 s (19:47:16), peak resident set 3.080 GB, cpu 392%.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds, 4 threads | 47,000 (40,000 to 56,000) | 48,559 | hit, 3% above the point (46,288 s at D 3.0109375) |
| pivots smallest / largest | 2.5e-5 / 4e3 (1e-5 to 6e-5 / 1.5e3 to 8e3) | 2.39e-5 / 5.79e3 | hit, both |
| sign, ln\|det\| | sign +0, nan | sign +0, nan | hit |
| iterations to tol 1e-15 | 4 (4 to 6) | 3 (corrections 2.846e-7, 2.176e-15, 7.047e-22) | miss, one below the range: sigma sat 9.9e-7 below lam, 200 times closer than at D 3.01 (1.9e-4) |
| seconds per iteration | 300, 250, 205, 200 (190 to 340) | 261.3, 209.8, 211.5 | hit |
| lam | 8.9910 (8.9908 to 8.9913) | 8.99100099349 (sigma + 9.935e-7) | hit, 1.0e-6 above the point; t5's fit predicted it to 1.1e-7 relative |
| gamma = 1/lam | 0.111222 (0.111216 to 0.111226) | 0.1112223211547 | hit, 3.2e-7 above the point |
| max abs M(lam)x / max abs x | 2e-23 (1e-25 to 1e-15) | 1.657e-28 | miss, 1.2e5 times below the point and below the range: with sigma this close the first step starts at 1e-6, not 2e-4 |
| lam(after) - lam(before Newton) | magnitude 3e-20 (1e-22 to 1e-17) | +1.792e-25 (gamma -2.217e-27) | miss, below the range |
| compare step seconds | | 206.8 | |
| max resident set | 3.1 GB (3.0 to 3.8) | 3.080 GB | hit |
| total wall | 69,000 s (60,000 to 82,000) | 71,236 | hit, 3% above the point |
| exit code | 0 | 0 | hit |
| end of the run | about 09:00 UTC 17 Dec (08:00 to 12:30) | 09:40 UTC 17 Dec | hit |

Pass (t5): the control fired (3.120e-04), Newton |F| 4.588e-29 and 1.510e-27 are below 1e-26, the iterations reached 1e-15 within the 16-step cap (3). All three hold.
The three misses share one cause: sigma from the fit was close to lam (9.9e-7), so the iteration, its residual and the compare step are all smaller than at D 3.01 and D 3.0109375, where sigma sat 1.9e-4 and 3.97e-4 off. My forecast used the earlier distances.
Four threads against eight (same 5712 tilted steps, D 3.01 at 8 threads): Newton step 10,794 and 10,911 s against 13,311 and 13,498 s (1.23 times), factor 48,559 against 53,115 s (1.09 times), iterations 261.3 to 211.5 against 328.6 to 213.2 s.
