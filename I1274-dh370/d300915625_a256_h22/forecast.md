# Forecast: gamma at D 3.00915625, M' 256 on #1302's stretched grid, 22-node state W56 (written 2026-12-20 before any check line)

Basis: my W56 M 320 run on the uniform grid (`../d300915625_m320_h22/`, same build and recipe, 10 threads): checks 48 s (plain), 23 s, 22 s; stored 2.493e-24 (= plain), control 3.833e-4; Newton 8617 and 8718 s; |F| 1.043e-27, 8.247e-28; factor 36,559 s, pivots 2.14e-5..1.03e4; iterations 258, 254, 201 s; wall 54,882 s (15.2 h); 3.26 GB. t5's scaling for M' 256: (256/320)^3 = 0.512 on the factor and (256/320)^2 to ^3 on the Newton steps, 0.64 on memory.
This state is not a valley-layout state of the walk: it was solved by #1302's pilot on its own stored plan to |F| 6.81e-28, with the map ([1.94, 0.42]) and the designed chart, so the stored check should read near that value, not the walk's 1e-24 offsets. The plain check (own plan) may differ from the stored one.
lam: t5's registered forecast for M' 320 is 9.0618051, if lam follows Delta; the M' 256 value is lower by 4.2e-8 on that assumption (a larger gap means lam converges in M' like the fields). sigma 9.06181 then sits about 5e-6 above lam; the W56 M 320 miss was 6.2e-6.

| quantity | forecast | range | basis |
|---|---|---|---|
| check line prints | ` M 256 map [1.94, 0.42] ... chart designed` | P 0.9 | the order; map None or another chart stops the chain |
| `stored` check, max abs F | 1e-27 | 1e-28 to 1e-24 | the pilot's own 6.81e-28 on this plan; the stored check on a pilot state reproduced its |F| (t5) |
| `plain` check (own plan) | 3e-27 | 1e-28 to 1e-22 | a fresh plan differs from the stored by far more at times (6.4e-7 at D 3.011, M 320, rii.py doc) |
| `control` | 1e-4 | 1e-8 to 1e-2; must be above 1e-10 | 3.8e-4 (M 320 uniform); stretched chart has a different scale |
| check seconds, each | 25 | 12 to 70 | 22 to 48 s at M 320, x0.64 |
| stop rule | go, P 0.9 | | |
| Newton max abs F after step 1 | 7e-28 | 1e-28 to 5e-27; P(stop by the new gate: cut under 3x AND above 1e-26) 0.03 | starts at about 7e-28, so no cut is expected: 3.7e-28 and 2.1e-28 floors at M 320 |
| Newton max abs F after step 2 | 7e-28 | 1e-28 to 1e-26; P(gate 2: at most 1e-26) 0.9 | 8.2e-28 (W56 M 320), 1.5e-27 (W45) |
| Newton seconds per step | 5,000 | 4,400 to 5,600 (t5); 4,000 to 6,500 mine | 8,668 s (mean of W56 M 320) x 0.512 = 4,440 to x0.64 = 5,550; the plan's step count differs on this grid, unknown |
| factor seconds | 18,700 | 15,000 to 24,000 | 36,559 s x 0.512 |
| smallest / largest pivot | 3e-5 / 1e4 | 1e-7 to 1e-3 / 1e2 to 1e8 | 2.14e-5 / 1.03e4 at M 320 |
| sign of M(sigma) | +0 | | every M 320 run |
| lam | 9.061805 | 9.0617 to 9.0620 | t5's M' 320 forecast 9.0618051 less 4.2e-8 |
| gamma = 1/lam | 0.1103551 | 0.110353 to 0.110366 | |
| iterations to tol 1e-15 | 3 | 3 to 6 (more than 6: report at once) | 3 in every M 320 run since W32 |
| seconds per iteration | 160 | 110 to 260 | 201 to 258 s at M 320 x 0.64 |
| max abs M(lam)x / max abs x | 1e-26 | 1e-27 to 1e-15 | 5.3e-25 (W56 M 320), 5.8e-27 (W45) |
| lam(after Newton) - lam(before), magnitude | 1e-22 | 1e-24 to 1e-17 | 2.8e-22 (W56 M 320), 1.0e-23 (W45) |
| max resident set | 2.1 GB | 1.7 to 2.8 | 3.26 GB x 0.64 (t5) |
| whole run | 30,600 s (8.5 h) | 27,700 to 34,600 (7.7 to 9.6 h, t5) | 2 x 5,000 + 18,700 + 3 x 160 + final step + checks |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 06:34 UTC 12-20; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check line prints | ` M 256 map [1.94, 0.42] ... chart designed` | all three lines print it (plain, stored, control) | hit; the guard passed |
| `stored` check | 1e-27 (1e-28 to 1e-24) | 1.317e-26 | in range, 13x above the point, 19x the pilot's 6.81e-28, and above the gate's 1e-26 |
| `plain` check (own plan) | 3e-27 (1e-28 to 1e-22) | 1.317e-26 (equal to stored: the stored plan is the own plan here) | in range |
| `control` | 1e-4 (1e-8 to 1e-2) | 1.254e-4 | hit |
| check seconds | 25 (12 to 70) | 13, 11, 10 | hit (quicker than the low end for two) |
| stop rule | go | go (stored 1.317e-26, control 1.25e-4), main run started 06:34:34 UTC | hit |

The stored check starts above 1e-26, so Newton step 1 must cut it by 3x or end at or below 1e-26 to pass the new gate. Step 1 is due about 08:00 UTC.

## Scored: the `--match out` check (t5 m496; 06:41 UTC)

`chk_out.log`: `match None`, stored plan, 2 threads, |F| 6.811e-28 (the state's 6.81e-28): the 1.317e-26 of the other checks is the valley-match offset, not the state. Not forecast before; the forecast's stored row (1e-27) was for the pilot's arrangement, so it missed by the arrangement.

## Scored: Newton steps 1 and 2 (read 08:38 UTC; run.log, gate.out; both gates pass, factor starts 08:37)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 7e-28 (1e-28 to 5e-27) | 1.923e-28 (from 1.317e-26, a 68x cut), dDelta +1.515e-31 | in range, 3.6x below the point |
| Newton step 2: max abs F after | 7e-28 (1e-28 to 1e-26) | 1.063e-28 (cut 1.8x), dDelta -1.212e-32 | in range, at the low edge |
| gate 1 (stop only if cut under 3x AND above 1e-26) | P(stop) 0.03 | passes (cut 68x) | hit |
| gate 2 (at most 1e-26) | P 0.9 | passes, no stop | hit |
| Newton seconds per step | 5,000 (t5: 4,400 to 5,600; mine 4,000 to 6,500) | 3683 and 3691 | MISS, 26% below the point and below both ranges (0.425 of the M 320 mean, against the (256/320)^3 = 0.512 I scaled by: the stored plan has fewer steps on this grid than M 320's) |

The factor started 08:37 UTC. The Newton time is 0.425 of M 320's; if the factor follows 0.425 to 0.512 of 36,559 s, it takes 15,500 to 18,700 s and ends 12:55 to 13:50 UTC, the run about 13:10 to 14:10.

## Scored: factor, iterations and end (read 13:21 UTC 12-20; run.log, exit 0)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 18,700 (15,000 to 24,000) | 16,592 (0.454 of M 320's 36,559) | hit, 11% below the point |
| smallest / largest pivot | 3e-5 / 1e4 | 4.67e-5 / 4.02e3 | hit |
| sign of M(sigma) | +0 | +0 | hit |
| lam | 9.061805 (9.0617 to 9.0620) | 9.061764317004312492 | in range, 4.1e-5 below the point; sigma 9.06181 was 4.6e-5 above lam (the forecast assumed 5e-6 above) |
| gamma = 1/lam | 0.1103551 (0.110353 to 0.110366) | 0.11035378597559746049 | in range, 1.3e-7 below the point |
| iterations to tol 1e-15 | 3 (3 to 6) | 4 (last change -8.3e-19, correction 1.3e-21) | hit; sigma's 4.6e-5 miss added one |
| seconds per iteration | 160 (110 to 260) | 103.6, 88.5, 70.0, 71.2 | MISS, below the range (0.35 to 0.4 of M 320's) |
| max abs M(lam)x / max abs x | 1e-26 (1e-27 to 1e-15) | 5.335e-27 | hit |
| lam(after Newton) - lam(before), magnitude | 1e-22 (1e-24 to 1e-17) | +2.469e-23 (gamma -3.007e-25) | hit |
| max resident set | 2.1 GB (1.7 to 2.8) | 2.16 GB | hit |
| whole run | 30,600 s (27,700 to 34,600) | 24,398 s (6:46:38 wall, 973% CPU) | MISS, 20% below the point and below the range: Newton (3,690 s) and the iterations were faster than the cubic scaling |
| exit code | 0 | 0 | hit |

Net: three misses, all on time and all fast (Newton seconds, seconds per iteration, whole run). lam is in the forecast range but 4.1e-5 below t5's point 9.0618051 (which assumes lam follows Delta); the M' 320 reading on the same grid (dh170) gives the gap.
