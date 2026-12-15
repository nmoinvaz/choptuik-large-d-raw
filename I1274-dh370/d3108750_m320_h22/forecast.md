# Forecast: gamma at D 3.010875, M 320, 22-node state W1 (written 2026-12-14 12:17 UTC, before any check line)

Basis. mm5's run at D 3.01090625 (`I1274-mm5/d31090625_m320_h22/`, the same recipe, Mac 10 threads): checks 23/16/20 s, stored check equal to the pilot's |F| (1.234e-27), control 2.289e-4,
Newton steps 1998 and 1942 s, |F| 1.234e-27 -> 1.660e-28 -> 5.514e-28, factor 15685 s (pivots 2.89e-5..1.19e3), 5 iterations of 170-256 s, residual 9.1e-25.
My D 3.03 M 320 run (dh370, 6 threads, main 5936ee3b): Newton step 8567 s = 1.35 s per plan step (6344), factor 39065 s = 6.16 s per step (pivots 5.8e-18..1.7e8, so the pivots did not slow it), iterations 345 s.
My D 3.024 M 320 run: factor 6.97 s per step (2553 steps), Newton 1.29 s per step.
This state: 5691 plan steps (valley 2431). Build 937cee01c (about 6% less wall time at M 320, t5), 10 threads on 6 cores (the D 3.03 run had 6 threads; the gain from 10 is unknown, taken as 0).
Per-step costs: factor 6.2 to 7.0 s, x 0.94, x 5691 = 33,000 to 37,500 s. Newton: 1.3 x 0.94 x 5691 = 7,000 s per step.
lambda: 8.77455 + 4.8e-3 = 8.77935 (t5's rate); sigma 8.7790 is 3.5e-4 below (mm5's was 5.9e-4 below, 5 iterations).

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check (own plan, information), max abs F | 7e-29 | 3e-29 to 1e-26; P(at most 1e-14) 0.9 | mm5's own-plan check equalled the stored one |
| `stored` check, max abs F | 7e-29 | 3e-29 to 1e-27 | the pilot's |F| 6.98e-29 |
| `control` (`--mutate=chart --plan stored`), max abs F | 2e-4 | 1e-6 to 1e-3 | 2.289e-4 at D 3.01090625 |
| check seconds, each | 30 | 15 to 90 | 16 to 23 s on the Mac; 40 s for rii's check at D 3.03 here |
| stop rule | go, P 0.9 | | stored at most 1e-14, control above 1e-10 |
| Newton max abs F after step 1 | 5e-28 | 1e-28 to 5e-27 | the state sits at the step's noise; at 21 nodes a step raised 6e-29 to 1.0e-27 |
| Newton max abs F after step 2 | 5e-28 | 1e-28 to 5e-27; P(each at most 1e-26) 0.9 | gate 1e-26 |
| Newton dDelta per step | magnitude 1e-30, sign open | 1e-33 to 1e-28 | 1.8e-31 and 6e-32 at D 3.01090625 |
| Newton seconds per step | 7,000 | 5,000 to 9,500 | 1.35 s per step x 5691 x 0.94 |
| factor seconds | 34,000 | 22,000 to 45,000 | 6.2 to 7.0 s per step x 5691 x 0.94; D 3.03's 39,065 s scaled by 5691/6344 x 0.94 = 32,900 |
| smallest / largest pivot of M(sigma) | 3e-5 / 1.2e3 | 1e-7 to 1e-4 / 5e2 to 1e8 | 2.9e-5 / 1.2e3 at D 3.01090625; at D 3.03 the sigma 3e-10 from lam gave 5.8e-18 / 1.7e8 |
| lam | 8.77935 | 8.7790 to 8.7797 | t5's rate |
| gamma = 1/lam | 0.113903 | 0.113899 to 0.113907 | |
| iterations to tol 1e-15 | 5 | 4 to 7 | sigma 3.5e-4 from lam, mm5's 5.9e-4 gave 5 |
| seconds per iteration | 300 | 220 to 420 | 345 s at D 3.03 (6344 steps) x 5691/6344 |
| max abs M(lam)x / max abs x | 1e-24 | 1e-26 to 1e-15 | 9.1e-25 at D 3.01090625 |
| lam(after) - lam(before Newton), magnitude | 1e-21 | 1e-23 to 1e-18 | 2.9e-21 at D 3.01090625 |
| max resident set | 2.8 GB | 2.2 to 4 GB | 2.98 GB at 6344 steps, 6 threads |
| whole run (checks + Newton x 2 + factor + iterations + compare) | 14 h = 50,000 s | 9 to 18 h | 100 + 14,000 + 34,000 + 1,500 + 400 s |
| end of the run | about 02:15 UTC 2026-12-15 | 21:00 UTC to 07:00 | start 12:17 UTC |
| exit code | 0 | P 0.9 | |

## Scored: the checks and the stop rule (read 12:19 UTC; checks.log, probe_stop.txt)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` check (own plan), max abs F | 7e-29 | 6.981e-29 | hit |
| `stored` check | 7e-29 | 6.981e-29 | hit (equal to the pilot's 6.98e-29) |
| `control` | 2e-4 | 2.327e-04 | hit, fires |
| check seconds | 30 each | 35, 27, 27 | in range |
| stop rule | go | go (12:18:55) | hit; the main run started 12:18:55 |

## Scored: the Newton steps (read 16:42 UTC; run.log, gate.out; both gates pass)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| Newton step 1: max abs F after | 5e-28 (1e-28 to 5e-27) | 1.633e-27 (from 6.981e-29), dDelta -4.743e-32 | in range |
| Newton step 2: max abs F after | 5e-28 (1e-28 to 5e-27) | 6.654e-29 (from 1.633e-27), dDelta +4.609e-31 | miss, 1.5x below the range (the step cut |F| 24x) |
| dDelta per step | 1e-30 (1e-33 to 1e-28) | 4.7e-32, 4.6e-31 | in range |
| Newton seconds per step | 7,000 (5,000 to 9,500) | 7869, 7863 (1.383 s per plan step) | in range, 12% above the point |

Seconds per plan step: 1.383 here (937cee01c, 10 threads on 6 cores, 5691 steps) against 1.351 at D 3.03 (5936ee3b, 6 threads, 6344 steps) and 1.292 at D 3.024 (8259d1c4, 6 threads, 2553 steps): no 6% gain from the new build or the extra threads on this machine.
Revised forecast of the factor: 6.16 x 1.02 x 5691 = 35,800 s (from 16:41:44, so it ends about 02:40 UTC 2026-12-15); the whole run about 04:10 UTC (the first forecast, 02:15, assumed the 6% gain).

## Scored: the factor and the iterations (run ended 2026-12-15 02:26:54 UTC, exit 0; run.log)

Result: lam 8.7793134215501820085, gamma 0.11390412347568608356, max abs M(lam)x / max abs x 1.009e-22. Convergence bars: last |dlam| 1.591e-15 (1.8e-16 of lam, bar 1e-15 of lam), residual 1.0e-22 (bar 1e-15), lam 3.1e-4 from sigma. All pass.

| quantity | forecast | actual | verdict |
|---|---|---|---|
| factor seconds | 34,000 (22,000 to 45,000); revised 35,800 | 34,041 (5.98 s per plan step) | hit; the 6% gain of 937cee01c is not visible in the Newton (1.383 s/step) but the factor is 3% under D 3.03's 6.16 |
| smallest / largest pivot | 3e-5 / 1.2e3 | 2.89e-5 / 1.18e3 | hit (the same as mm5's at 3.01090625) |
| lam | 8.77935 (8.7790 to 8.7797) | 8.7793134215501820085 | in range, 3.7e-5 below the point |
| gamma | 0.113903 (0.113899 to 0.113907) | 0.11390412347568608356 | in range |
| iterations to tol | 5 (4 to 7) | 4 (changes +3.1e-4, -1.8e-7, +9.4e-12, -1.6e-15) | in range |
| seconds per iteration | 300 (220 to 420) | 268, 220, 176, 182 | in range at the low end |
| max abs M(lam)x / max abs x | 1e-24 (1e-26 to 1e-15) | 1.009e-22 | in range |
| lam(after Newton) - lam(before) | magnitude 1e-21 (1e-23 to 1e-18) | -3.176e-19 (gamma +4.121e-21) | in range, 300x above the point |
| max resident set | 2.8 GB (2.2 to 4) | 3.36 GB | in range |
| whole run | 50,000 s (9 to 18 h) | 50,863 s (14:07:43) | hit |
| end of run | about 02:15 UTC (21:00 to 07:00) | 02:26:54 UTC | in range |
| exit code | 0 | 0 | hit |

Misses: Newton step 2 |F| (1.5x below its range); the Newton speed gain of the new build (none seen).
