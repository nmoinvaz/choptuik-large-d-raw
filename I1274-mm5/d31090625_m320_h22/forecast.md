# Forecast: gamma on the 22-node state of D 3.01090625, M 320 (written 2026-12-14 06:00 UTC, before any check line)

Reference run: `../d31090625_m320/` (21 nodes, same sigma, 10 threads beside the 8-thread pilot of h22's F): checks 40, 40 and 22 s, Newton steps 1861 and 1826 s, factor 14,767 s, 5 iterations of 256, 215, 170, 171 and 170 s, residual check 42 s, compare step 171 s, wall 19,688 s, max resident set 3.736 GB, lam 8.7745424595647638298, gamma 0.11396605630529960988.
Beside this run: R1 then R2 of #1153 h22 (8 threads each in turn), then the 22-node walk (8 threads), so the 18 cores are full for the whole run, as they were for the reference.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information only), max abs F | 1e-9 | 1e-14 to 1e-4; P(at most 1e-14) 0.3 | the pilot printed "own plan 1666 tilted steps, 2431 used"; rii.py's docstring: a fresh plan read 6.4e-7 against 8.8e-28 on the stored plan at D 3.011 |
| `stored` check, max abs F | 1.2e-27 | 3e-28 to 1e-26 | F's own |F| 1.23e-27 on its stored plan; the 21-node job's stored check equalled the pilot's value (6.269e-29) |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 | 1e-6 to 1e-3 | 2.290e-04 at 21 nodes |
| check seconds (plain, stored, control) | 45, 30, 45 | 25 to 90 each | 40, 22, 40 s at 21 nodes |
| stop rule (stored at most 1e-14, control above 1e-10) | go, P 0.93 | | risks: rii.py refuses 22 nodes, or the npz stores no plan (P 0.07) |
| Newton seconds per step | 1950 | 1700 to 2500 | 1861, 1826 s at 21 nodes, 22 nodes cost 5% more |
| Newton max abs F after step 1 | 1e-27 | 3e-28 to 1e-26 | the state sits at the step's noise (1.2e-27); at 21 nodes a step raised 6e-29 to 1.0e-27 |
| Newton max abs F after 2 steps | 5e-28 | 3e-29 to 1e-26; P(below 1e-26) 0.9 | t5's pass bar is below 1e-26 |
| Newton dDelta per step | magnitude 1e-29, sign open | 1e-31 to 1e-27 | F's call 4 moved Delta by 6.6e-22 from |F| 2.9e-20, linear in |F| gives 3e-29 |
| factor seconds | 15,500 | 13,500 to 20,000 | 14,767 s at 21 nodes, 22 nodes add 4.8% blocks |
| smallest / largest pivot of M(sigma) | 2.9e-5 / 1.2e3 | 1e-5 to 5e-5 / 7e2 to 2.5e3 | 2.89e-5 / 1.16e3 at 21 nodes |
| iterations to tol 1e-15 | 5 | 4 to 7 | the same sigma, lam about 1.2e-5 further |
| seconds per iteration | 205 | 150 to 290 | 256, 215, 170, 171, 170 at 21 nodes |
| gamma22 - gamma21 | -1.6e-7 | magnitude 1e-8 to 3e-6; P(negative) 0.75 | see below; t5: magnitude 1e-7 (1e-9 to 3e-6) |
| lam22 - lam21 | +1.2e-5 | +7e-7 to +2.3e-4 | lam^2 x the gamma row, lam22 about 8.774555 |
| max abs M(lam)x / max abs x | 1e-22 | 1e-26 to 1e-15 | 1.16e-23 at 21 nodes; this state's |F| is 20 times higher |
| lam(after) - lam(before Newton) | magnitude 5e-20, sign open | 1e-21 to 1e-17 | 2.7e-21 at 21 nodes at |F| 6e-29; linear in |F| gives 5e-20 |
| max resident set | 3.9 GB | 3.3 to 4.8 | 3.736 GB at 21 nodes |
| total wall | 20,800 s | 18,500 to 26,000 | the reference 19,688 s x 1.05; t5's forecast 19,700 s |
| exit code | 0 | P 0.9 | |
| end of the run | about 11:55 UTC | 11:15 to 14:00 | start about 06:07 |

Basis of the gamma row (untested): the Delta shift of the 22nd node is -1.2517e-6. The 21-node rows give dDelta/dD = 15.5 (D 3.01090625 to 3.0109375) and dgamma/dD = 1.97 (D 3.01090625 to 3.011), so a shift in Delta that acted as a shift in D of -8.1e-8 would move gamma by -1.6e-7. The horizon-series error need not act like a shift in D; the range allows 2 orders either way and the sign is a 0.75 call.
Calls on the stop rule: P(stored check at most 1e-14) 0.93, P(control above 1e-10) 0.97, P(plain own-plan check at most 1e-14) 0.3.
Pass (t5): the control fires, Newton |F| below 1e-26 after the steps, the iterations reach 1e-15 within the 16-step cap.

## Scored: the checks and the stop rule (06:01 UTC; the chain read them at 06:01:42; the main run started right after)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 1e-9 (1e-14 to 1e-4); P(at most 1e-14) 0.3 | 1.234e-27 | miss: the own-plan check reads the same as the stored one; I had expected rii.py's own plan to differ from the stored one because the pilot printed 1666 against 2431 steps, and it does not change |F| here. Whether rii.py's own plan has the same 2431 steps was not tested |
| `stored` check, max abs F | 1.2e-27 (3e-28 to 1e-26) | 1.234e-27 | hit (equal to F's own |F|, 1.234e-27) |
| `control` (`--mutate=chart --plan stored`), max abs F | 2.3e-4 (1e-6 to 1e-3) | 2.289e-04 | hit (2.290e-04 at 21 nodes) |
| check seconds (plain, stored, control) | 45, 30, 45 (25 to 90) | 23, 16, 20 (the script's own stamp) | miss, below the range: the job's start and end lines give the same 23, 16 and 20 s of wall; the 21-node job read 40, 22 and 40 s. The cause of the difference is not known (an earlier line here that blamed two clocks was wrong and is removed) |
| stop rule | go, P 0.93 | go (stored 1.234e-27, control 2.289e-04) | hit |

Consequence for the run: with the plain check equal to the stored one, `--plan stored` and the plan of the 21-node run (`--plan own`) give the same check. The main run keeps `--plan stored` (t5 accepted it, 06:00 UTC).

## Scored: Newton step 1 (06:35 UTC; log line stamped 2019 s after the run start, 06:35:21)

`newton 1: |F| 1.234e-27 -> 1.660e-28, dDelta +1.759e-31 (1998 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 1 | 1950 (1700 to 2500) | 1998 | hit |
| Newton max abs F after step 1 | 1e-27 (3e-28 to 1e-26) | 1.660e-28 | miss, 1.8 times below the range: the step cut |F| 7.4 times, where I had it stay at the noise; at 21 nodes step 1 raised 6.3e-29 to 1.016e-27 |
| Newton dDelta, step 1 | magnitude 1e-29 (1e-31 to 1e-27) | +1.759e-31 | in range, at the low edge, 57 times below the point |

## Scored: Newton step 2 (07:08 UTC; log line stamped 3961 s after the run start, about 07:07:45)

`newton 2: |F| 1.660e-28 -> 5.514e-28, dDelta +6.142e-32 (1942 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton seconds, step 2 | 1950 (1700 to 2500) | 1942 | hit |
| Newton max abs F after 2 steps | 5e-28 (3e-29 to 1e-26); P(below 1e-26) 0.9 | 5.514e-28 | hit, 10% from the point; below t5's bar of 1e-26 by 18 times |
| Newton dDelta, step 2 | magnitude 1e-29 (1e-31 to 1e-27) | +6.142e-32 | miss, 1.6 times below the range (both steps moved Delta by less than the 1e-29 I put on the point) |

The two Newton steps are done at 07:07; the factor step follows (forecast 15,500 s, 13,500 to 20,000), so the factor line is expected about 11:20 and the end about 11:55.

## Scored: the factor step (read 2026-12-14 11:29 UTC; log line stamped 19,646 s after the run start, about 11:29:08)

`M(sigma) at 8.773959193417163 (block): sign +0 ln|det| nan pivots 2.89e-05..1.19e+03 (15685 s)`

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 15,500 (13,500 to 20,000) | 15,685 | hit, 1.2% above the point (14,767 s at 21 nodes, so 22 nodes cost 6.2% more) |
| smallest pivot | 2.9e-5 (1e-5 to 5e-5) | 2.89e-5 | hit (2.89e-5 at 21 nodes) |
| largest pivot | 1.2e3 (7e2 to 2.5e3) | 1.19e3 | hit (1.16e3 at 21 nodes) |
| factor line time | about 11:20 | about 11:29:08 | 9 min late: 06:01:42 + 3961 s of Newton + the 15,500 s forecast is 11:26, so my 11:20 was a rounding 6 min early; the factor itself ran 185 s over the point |

Rest of the run, from the factor line (iterations start at 11:29:08): 5 iterations at 205 s (150 to 290) end about 11:46; residual check 45 s; compare step 175 s; the run ends 11:51 (11:46 to 12:10). The other rows of the table above stand.

## Scored: iterations, residual, compare step, resources (read 2026-12-14 11:50 UTC; the job ended 11:49:21, rc 0)

Result: lam 8.7745492982671458771, gamma 0.11396596748251062839, sigma 8.773959193417163, 5 iterations to correction 1.957e-20 (tol 1e-15), max|M(lam) x| / max|x| 9.134e-25, wall 20,858.88 s, peak resident set 4.002 GB.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| iterations to tol 1e-15 | 5 (4 to 7) | 5 (corrections 2.2e-4, 9.6e-10, 1.3e-13, 5.0e-17, 2.0e-20; the 4th was already below 1e-15, the run took a 5th) | hit |
| seconds per iteration | 205 (150 to 290) | 227.9, 212.8, 212.3, 171.7, 170.2 (mean 199) | hit |
| gamma22 - gamma21 | -1.6e-7 (magnitude 1e-8 to 3e-6; P(negative) 0.75) | -8.8823e-8 (relative -7.79e-7) | hit on sign and range, 1.8 times smaller than the point |
| lam22 - lam21 | +1.2e-5 (+7e-7 to +2.3e-4) | +6.8387e-6 (lam^2 times the gamma shift gives 6.83871e-6) | hit, 1.75 times below the point |
| max abs M(lam)x / max abs x | 1e-22 (1e-26 to 1e-15) | 9.134e-25 | inside, 110 times below the point (the 21-node job read 1.16e-23) |
| residual check seconds | 45 | 44 | hit |
| compare step seconds | 175 | 174.0 | hit |
| lam(after) - lam(before Newton) | magnitude 5e-20 (1e-21 to 1e-17), sign open | +2.903e-21 (gamma -3.771e-23) | inside, at the low edge, 17 times below the point |
| max resident set | 3.9 GB (3.3 to 4.8) | 4.002 GB (4,001,792,000 bytes) | hit |
| total wall | 20,800 s (18,500 to 26,000) | 20,858.88 s | hit, 0.3% |
| exit code | 0, P 0.9 | 0 | hit |
| end of the run | about 11:51 (11:46 to 12:10) | 11:49:21 | hit |

Pass (t5): the control fires (2.289e-04), Newton |F| 5.514e-28 is below 1e-26, the iterations reached 1e-15 within the 16-step cap (5). All three hold.

The 22nd node moves the growing mode at this state by gamma -8.88e-8 and lam +6.84e-6 against the 21-node job at the same sigma; the Delta shift of the same node is -1.2517e-6.
