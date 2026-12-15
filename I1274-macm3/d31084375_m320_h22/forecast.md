# Forecast: gamma on W2, D 3.01084375, M 320, 22 nodes, 2431 steps (written 2026-12-14 14:20 UTC, before any check line)

References.
- mm5, `../../I1274-mm5/d31090625_m320_h22/` (22 nodes, same 2431-step plan, M5 Pro, 10 threads beside an 8-thread pilot): checks 23, 16, 20 s; plain 1.234e-27 equal to stored; control 2.289e-04; Newton steps 1998 and 1942 s, |F| 1.234e-27 -> 1.660e-28 -> 5.514e-28; factor 15,685 s (pivots 2.89e-05 to 1.19e+03); iterations 228, 213, 212, 172, 170 s (5); residual check 44 s, compare 174 s; wall 20,859 s; 4.002 GB; lam 8.7745492982671458771.
- mine, `../d3109375_m320/` (21 nodes, 5239 steps, M3, 8 threads): checks 47, 39, 23 s; plain = stored = 1.272e-28, control 2.215e-04; Newton 5,118 and 5,296 s; factor 38,000 s (pivots 2.89e-05 to 1.31e+03); iterations 290, 242, 193, 191 s (4); wall 49,608 s; 3.67 GB. Also `../d3022_m320/`: 2772 steps, factor 23,268 s, Newton 3,323 s, iteration 145 s.
- Cost models for this run's factor (2431 steps, 22 nodes, 6 threads on the M3). Linear in steps: 38,000 x 2431/5239 x 1.06 (the 22nd node) x 1.2 (8 to 6 threads) = 22,400 s. Steps to the power 0.5, which fits my D 3.022 and D 3.035 factors: 38,000 x 0.681 x 1.06 x 1.2 = 32,900 s. I forecast the middle. Newton per step: about 1.1 s per step on 8 threads times 2431 x 1.06 x 1.2.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 7.3e-28 | 3e-28 to 1e-26; P(at most 1e-14) 0.85 | equal to stored at mm5's 22-node state and at my D 3.0109375; here the own plan has 1695 steps against 2431 stored |
| `stored` check, max abs F | 7.3e-28 | 3e-28 to 3e-27 | the pilot's own |F| 7.29e-28 on the stored plan |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-6 to 1e-3 | 2.289e-04 (mm5), 2.215e-04 (mine) |
| check seconds (plain, stored, control) | 40, 25, 40 | 20 to 120 each | 47, 23, 39 s on this machine |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.95 | | risk: rii.py refuses the state or the npz stores no plan |
| Newton seconds per step | 3,400 | 2,600 to 4,600 | see the cost models |
| Newton max abs F after step 1 | 4e-28 | 5e-29 to 3e-27; P(at most 1e-26) 0.97 | steps at the floor moved |F| by factors 0.14 to 1.4 (mm5) and 0.29 and 57 (mine, 3.65e-29 -> 2.07e-27) |
| Newton max abs F after step 2 | 5e-28 | 5e-29 to 4e-27; P(at most 1e-26) 0.95 | the same |
| Newton dDelta per step | magnitude 3e-31, sign open | 1e-32 to 3e-30 | 1.8e-31, 6e-32 (mm5); 7.3e-31, 6.1e-31 (mine) |
| factor seconds | 27,000 | 20,000 to 38,000 | the middle of 22,400 and 32,900; P(shorter than 38,000 s, my D 3.0109375 factor) 0.9 |
| factor against my D 3.0109375 factor (38,000 s) | 0.71 | 0.52 to 1.0 | |
| smallest / largest pivot of M(sigma) | 2.9e-5 / 1.25e3 | 1e-5 to 5e-5 / 7e2 to 2.5e3 | 2.89e-5 in all three runs; 1.19e3 (mm5), 1.31e3 (mine) |
| lam | 8.7843 | 8.7835 to 8.7860 | 8.774549 at 3.01090625 plus two steps of 4.75e-3 to 5.0e-3 (the 21-node step from 3.0109375 to 3.01090625 was 4.750e-3) |
| gamma = 1/lam | 0.113840 | 0.113810 to 0.113860 | -1.26e-4 against mm5's 0.113965967 at 3.01090625 |
| iterations to tol 1e-15 | 5 | 4 to 7 | sigma to lam gap about 5e-4 (3.9e-4 and 5.9e-4 in the two references: 4 and 5 iterations) |
| seconds per iteration | 190 | 110 to 330 | 145 to 290 s (mine, 2772 and 5239 steps), 170 to 228 s (mm5) |
| max abs M(lam)x / max abs x | 1e-23 | 1e-26 to 1e-19 | 9.1e-25 (mm5), 2.4e-21 (mine), 1.16e-23 (mm5 at 21 nodes) |
| lam(after) - lam(before Newton) | magnitude 1e-20, sign open | 1e-22 to 1e-18 | +2.9e-21 (mm5), -9.8e-19 (mine) |
| residual check, compare step seconds | 60, 200 | 40 to 120, 130 to 330 | 44, 174 s (mm5); about 190 s (mine) |
| max resident set | 4.0 GB | 3.3 to 4.8 | 4.002 GB (mm5, 22 nodes), 3.67 GB (mine) |
| total wall | 35,000 s | 26,000 to 52,000 | 120 + 2 x 3,400 + 27,000 + 5 x 190 + 300 |
| exit code | 0 | P 0.9 | |
| start of the checks | about 15:25 UTC | | after the #1153 b pilot ends (about 15:18), its push and the report |
| end of the run | about 01:15 UTC on 2026-12-15 | 22:45 to 05:30 | |

Pass (t5): the control fires, every Newton step ends at or below 1e-26, the stored check is at most 1e-14, and the iterations reach 1e-15 within the 16-step cap.
Basis of the lam row (untested): the lam steps per 3.125e-5 in D grow toward the wall, so two more steps from 8.774549 give 8.7842 to 8.7850. t5's sigma 8.7838 sits 0.5e-3 below the point.

## Scored: the checks and the stop rule (written 2026-12-14 15:24 UTC; the chain read them at 15:24:10 and started the main run)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 7.3e-28 (3e-28 to 1e-26) | 7.291e-28 | hit; equal to the stored one although the own plan has 1695 steps against 2431 |
| `stored` check, max abs F | 7.3e-28 (3e-28 to 3e-27) | 7.291e-28 | hit (equal to the pilot's |F| 7.291e-28) |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 (1e-6 to 1e-3) | 2.325e-04 | hit (2.289e-04 at D 3.01090625) |
| check seconds (plain, stored, control) | 40, 25, 40 (20 to 120) | 35, 25, 25 | hit |
| stop rule | go, P 0.95 | go (stored 7.291e-28, control 2.325e-04) | hit |

## Scored: Newton step 1 (read 2026-12-14 16:55 UTC; log line stamped 5418 s after the run start, about 16:54)

`newton 1: |F| 7.291e-28 -> 2.250e-28, dDelta +1.621e-31 (5392 s)`; the gate reads "ok after 1 newton step(s)".

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 1 | 3,400 (2,600 to 4,600) | 5,392 | miss, 17% above the top: 2.22 s per tilted step at 6 threads. I scaled my 8-thread rate of about 1.1 s per step by 1.2 for 6 threads; the h22re pilot had just shown 2.1 s per step at 6 threads on this machine and I did not carry it over |
| Newton max abs F after step 1 | 4e-28 (5e-29 to 3e-27) | 2.250e-28 | hit |
| Newton dDelta, step 1 | magnitude 3e-31 (1e-32 to 3e-30) | +1.621e-31 | hit |

Revision, written 2026-12-14 16:55 UTC, before the factor ends (the load average showed 7 to 11 during the step; python used 4.7 cores; no other process above 15%): at 6 threads this machine costs about 2.2 times my 8-thread rates for the Newton step. If the factor loses as much, it takes 2431/5239 x 38,000 x 1.06 x 2.2 = 41,000 s; if it loses 1.2 as forecast, 27,000 s. New forecast: Newton step 2 5,400 s (4,800 to 6,200); factor 38,000 s (27,000 to 52,000), that is 1.0 of my D 3.0109375 factor (0.7 to 1.4); iterations 250 s each (150 to 420); total 50,000 s (38,000 to 68,000); the end about 05:25 UTC on 2026-12-15 (02:15 to 10:30). The other rows stand.

## Scored: Newton step 2 (read 2026-12-14 18:30 UTC; log line stamped 10,919 s after the run start, about 18:26)

`newton 2: |F| 2.250e-28 -> 1.216e-27, dDelta +7.594e-32 (5501 s)`; the gate reads "ok after 2 newton step(s)" (both steps end below 1e-26). The factor started at about 18:26 UTC.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 2 | 5,400 as revised (4,800 to 6,200); first written 3,400 (2,600 to 4,600) | 5,501 | hit for the revised value, miss for the first-written one |
| Newton max abs F after step 2 | 5e-28 (5e-29 to 4e-27); P(at most 1e-26) 0.95 | 1.216e-27 | hit; below t5's bar of 1e-26 by 8 times |
| Newton dDelta, step 2 | magnitude 3e-31 (1e-32 to 3e-30) | +7.594e-32 | hit |

The factor line is expected at about 05:00 UTC on 2026-12-15 (38,000 s from 18:26), the end of the run about 05:25.

## Scored: the factor and the rest of the run (read 2026-12-15 06:56 UTC; `chain.out`: main run ended 06:53:53, rc 0; every number below is printed by `score.py` from `rii_m320_block` and `rii_m320_block.log`)

Result: lam 8.7840894957476814777, gamma 0.11384219166757047048, max abs M(lam)x / max abs x 6.790e-23, 4 steps, the corrections 1.079e-04, 2.298e-10, 1.594e-14, 2.958e-18 (tol 1e-15).

| quantity | forecast (revised in brackets) | actual | verdict |
|---|---|---|---|
| factor seconds | 27,000 (20,000 to 38,000) [38,000 (27,000 to 52,000)] | 43,597 | first-written: miss, 15% above the top; revised: hit, 15% above the point. 17.93 s per tilted step against 7.25 s in my D 3.0109375 run (5239 steps): the cost does not follow the step count across plans, so both cost models failed |
| factor against my D 3.0109375 factor (38,000 s) | 0.71 (0.52 to 1.0) [1.0 (0.7 to 1.4)] | 1.147 | first-written: miss; revised: hit |
| smallest / largest pivot of M(sigma) | 2.9e-5 / 1.25e3 | 2.876e-05 / 1.291e+03 | hit |
| lam | 8.7843 (8.7835 to 8.7860) | 8.78408950 | hit; 4.770e-3 per 3.125e-5 step in D from mm5's 8.774549 (forecast 4.75e-3 to 5.0e-3), 2.895e-4 above t5's sigma 8.7838 (forecast gap 5e-4) |
| gamma = 1/lam | 0.113840 (0.113810 to 0.113860) | 0.113842192 | hit; -1.2378e-4 against mm5's 0.113965967 at 3.01090625 (forecast -1.26e-4) |
| iterations to tol 1e-15 | 5 (4 to 7) | 4 | hit, at the bottom |
| seconds per iteration | 190 (110 to 330) | 309.5, 260.5, 207.3, 204.3; mean 245.4 | hit, 29% above the point |
| max abs M(lam)x / max abs x | 1e-23 (1e-26 to 1e-19) | 6.790e-23 | hit |
| lam(after) - lam(before Newton) | magnitude 1e-20, sign open (1e-22 to 1e-18) | -2.141e-19; gamma +2.775e-21 | hit, 21 times the point |
| residual check, compare step seconds | 60, 200 (40 to 120, 130 to 330) | 52.2, 211.4 | hit |
| max resident set | 4.0 GB (3.3 to 4.8) | 3.396 GB (peak footprint 3.333 GB) | hit, at the bottom |
| total wall | 35,000 s (26,000 to 52,000) [50,000 (38,000 to 68,000)] | 55,761 s (15.49 h) | first-written: miss; revised: hit, 12% above the point |
| exit code | 0 | 0 | hit |
| end of the run | about 01:15 UTC on 2026-12-15 (22:45 to 05:30) [about 05:25 (02:15 to 10:30)] | 06:53 UTC | first-written: miss by 1 h 23 min above the top; revised: hit |

Pass (t5): the control fired (2.325e-04), every Newton step ended at or below 1e-26 (2.250e-28, 1.216e-27), the stored check was at most 1e-14 (7.291e-28), and the iterations reached 1e-15 in 4 steps (cap 16). All four hold.

What the misses say.
- The Newton steps and the factor lost the same factor against mm5's run of the same plan (22 nodes, 2431 steps, M5 Pro, 10 threads): 2.70 and 2.83 for the Newton steps, 2.78 for the factor (43,597 against 15,685 s). Scaling mm5's factor by the first Newton ratio would have given 42,329 s, 3% below the actual. One data point: I take it as the method to try on the next run of a plan another machine has run, not as a law.
- Against my own D 3.0109375 run the Newton steps cost 1.05 and 1.04 times as much (5,392 and 5,501 against 5,118 and 5,296 s) and the factor 1.147 times, though the plan has 2431 steps against 5239: the cost per tilted step is not a constant across plans, and my linear and square-root models in steps were wrong. The cause of the 2.2 s per step at 6 threads is not established: this run changed the plan (22 nodes, 2431 steps) and the thread count (6 against 8) together, and I ran no control that changes one.
- The process used 5.85 cores on average (user + sys over real).
