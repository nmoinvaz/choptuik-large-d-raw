# Forecast: gamma on mm5's 22-node walk state W47 at D 3.0094375, M 320, 4 threads (written 2026-12-17 09:51 UTC (pushed 09:51:41, the first check line is 09:51:5x), before any check line was read)

Machine dh170, 4 threads (one per core), nice 10. One more job of mine runs beside it from the start: #413's step 5 (one process, nice 19, one thread), on a hyper-thread sibling of one of these cores. That is the one change from W43's conditions.
Reference: D 3.0095625 (W43), same 5691 stored-plan tilted steps, 4 threads alone: checks 47, 27, 26 s; Newton steps 10,794 and 10,911 s; factor 48,559 s; iterations 261.3, 209.8, 211.5 s; compare 206.8 s; peak 3.080 GB; wall 71,236 s.
D 3.0109375 (5556 steps): Newton 10,355 s, factor 46,288 s.
The beside-job costs the 4-thread team some time (a sibling thread of one core runs; the team waits for its slowest member). I put it at +5% to +20% and widen the time ranges upward; the Newton gate and the factor line will show it.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check max abs F | 5e-23 | 1e-24 to 1e-21 | W47's own plan gave 8.0e-23 in the walk's per-point check (W45, W46: 2.5e-24, 6.6e-24; W43: 9.4e-25 in rii) |
| `stored` check max abs F | 2e-24 | 1e-25 to 1e-22 | 1.1e-24 at W43; the stored plan is the walk's |
| `control` (`--mutate=chart --plan stored`) max abs F | 3e-4 | 1e-6 to 1e-3 | 3.120e-04 at W43, 2.832e-4 at D 3.01 |
| check seconds (plain, stored, control) | 55, 32, 32 | 25 to 250 | 47, 27, 26 s at W43, beside another job here |
| stop rule | go, P 0.95 | | |
| Newton seconds per step (first step beside 10,355 s of D 3.0109375 and 10,794 s of W43) | 11,500 | 10,000 to 14,000 | W43's 10.8 ks plus the beside-job |
| Newton max abs F after step 1 | 3e-28 | 1e-29 to 1e-26 | 4.6e-29 (W43), 4.4e-28 (D 3.01), 4.9e-28 (D 3.0109375) |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 | 2e-28 to 1e-26; P(below 1e-26 after each step) 0.85 | 1.5e-27, 1.8e-27, 6.7e-28 |
| Newton dDelta per step | magnitude 3e-29 | 3e-32 to 3e-28 | -5.4e-29 and -2.4e-31 at W43 |
| factor seconds, 4 threads | 52,000 | 45,000 to 62,000 | 48,559 s at W43, +5% to +20% for the beside-job less the part that does not contend |
| pivots smallest / largest | 2.5e-5 / 4e3 | 1e-5 to 6e-5 / 1e3 to 8e3 | 2.39e-5 / 5.79e3 (W43), 2.62e-5 / 3.40e3 (D 3.01), 2.89e-5 / 1.31e3 |
| iterations to tol 1e-15 | 3 | 3 to 4 | sigma by t5's fit, 3 at W43 (sigma 9.9e-7 below lam) |
| seconds per iteration | 280, 225, 225 | 200 to 340 | 261 210 212 s at W43 |
| lam | 9.0124 | 9.0122 to 9.0126 | the fit's sigma 9.01244; the fit was 1.1e-7 (relative) from the result at W43 |
| gamma = 1/lam | 0.110958 | 0.110955 to 0.110960 | 1/9.01244 |
| max abs M(lam)x / max abs x | 3e-28 | 1e-29 to 1e-22 | 1.7e-28 at W43 (sigma within 1e-6 of lam) |
| lam(after) - lam(before Newton) | magnitude 3e-25 | 1e-27 to 1e-20 | +1.8e-25 at W43 |
| max resident set | 3.1 GB | 3.0 to 3.8 | 3.080 GB at W43 |
| total wall | 76,000 s (21.1 h) | 68,000 to 92,000 | checks 120 + 2 Newton 23,000 + factor 52,000 + 3 iterations 730 + residual 55 + compare 220 |
| exit code | 0 | P 0.9 | |
| end of the run | about 07:00 UTC 18 Dec | 04:50 to 11:30 | starts 09:51 UTC 17 Dec |
| Newton gate (both steps below 1e-26) | at about 16:15 UTC 17 Dec | 14:45 to 17:45 | |

Pass (t5, as for W43): the control fires (above 1e-10), the stored check is at most 1e-14, each Newton step ends below 1e-26, the iterations reach 1e-15 within the 16-step cap.

## Scored: the checks (read 09:54 UTC 17 Dec; rule decided 09:53:35 UTC: go)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` max abs F | 5e-23 (1e-24 to 1e-21) | 9.227e-23 | hit |
| `stored` max abs F | 2e-24 (1e-25 to 1e-22) | 1.516e-22 | miss, 1.5 times the top of the range, 76 times the point: the stored plan here reads as high as the own plan (W43: 1.09e-24 against 9.35e-25); under the 1e-14 bar by 8 orders |
| `control` max abs F | 3e-4 (1e-6 to 1e-3) | 3.614e-04 | hit |
| check seconds (plain, stored, control) | 55, 32, 32 | 48, 28, 28 | hit |
| stop rule | go | go | hit |

The main run started 09:53:35 UTC (units `i1274w47`, watcher `i1274w47w`). The gate forecast is about 16:15 UTC.

## Scored: the Newton gate (log times; read 16:20 UTC 17 Dec)

| row | forecast | got | score |
|---|---|---|---|
| Newton seconds per step | 11,500 (10,000 to 14,000) | 11,586 and 11,579 (+7.3% and +7.3% on W43's 10,794; +11.9% on D 3.0109375's 10,355) | hit |
| Newton max abs F after step 1 | 3e-28 (1e-29 to 1e-26) | 5.767e-28 | hit |
| Newton max abs F after step 2 (bar 1e-26) | 1e-27 (2e-28 to 1e-26) | 6.456e-29 | miss, 3x under the range; bar passed by 155x |
| Newton dDelta per step | magnitude 3e-29 (3e-32 to 3e-28) | +2.606e-25 and +3.410e-31 | step 1 miss, 1e3 above the range (the stored check started at 1.5e-22, 150 times W43's 1e-24, so step 1 moves Delta that much); step 2 hit |
| Newton gate (both steps below 1e-26) | about 16:15 UTC (14:45 to 17:45) | step 2 ended at 23,193 s, about 16:20 UTC | hit |

Gate passed: both Newton steps end below 1e-26 (watcher quiet, units active). Peak so far 2.27 GB (cgroup MemoryPeak, VmHWM 2.25 GB), 90,610 CPU-s, 4 threads, nice 10, B's job ran beside for 4 h 53 min of the first two steps.
Pause (t5 m469, SIGSTOP of pid 3200191 about 16:05 UTC for about 6 min, to time a benchmark): step 2's 11,579 s equals step 1's 11,586 s, and the pid was in state S (not T) at 16:05:45 and 16:20:35, so no stop of 6 min fell inside Newton step 2. Whether a stop came after step 2 or not at all is not visible in the log; the factor's wall will be read with that in mind.

## Scored: the end (run 09:53:35 to 06:07:22 UTC, exit 0; log times)

| row | forecast (range) | got | score |
|---|---|---|---|
| factor seconds, 4 threads | 52,000 (45,000 to 62,000) | 48,681 (W43: 48,559, +0.25%) | hit; the factor ran alone (B ended 14:49 UTC, before it began), so it cost what W43's did |
| pivots smallest / largest | 2.5e-5 / 4e3 (1e-5 to 6e-5 / 1e3 to 8e3) | 2.32e-5 / 7.67e3 | hit, hit |
| iterations to tol 1e-15 | 3 (3 to 4) | 3 (step 1 took 5 evaluations, 2 and 3 took 4) | hit |
| seconds per iteration | 280, 225, 225 (200 to 340) | 268.6, 209.5, 210.0 | hit |
| lam | 9.0124 (9.0122 to 9.0126) | 9.0124448306177456637 (sigma 9.01244 was 5.36e-7 relative below it; at W43 the fit was 1.1e-7 off, so this fit is 4.9 times worse) | hit |
| gamma = 1/lam | 0.110958 (0.110955 to 0.110960) | 0.11095768338051023301 | hit |
| max abs M(lam)x / max abs x | 3e-28 (1e-29 to 1e-22) | 5.627e-26 (190 times the point: sigma was 4.8e-6 from lam, not within 1e-6) | hit |
| lam(after) - lam(before Newton) | magnitude 3e-25 (1e-27 to 1e-20) | +1.006e-22 (gamma -1.238e-24) | hit |
| max resident set | 3.1 GB (3.0 to 3.8) | 3.078 GB (kbytes 3,077,892; W43 3.080) | hit |
| total wall | 76,000 s (68,000 to 92,000) | 72,827 s (20 h 13 min 47 s; W43 71,236) | hit |
| exit code | 0, P 0.9 | 0 | hit |
| end of the run | about 07:00 UTC 18 Dec (04:50 to 11:30) | 06:07 UTC | hit |
| cpu | | user 284,232.5 s + system 24.6 s = 390% of the wall | |

Pass (t5): the control fires (3.614e-4, above 1e-10), the stored check is 1.516e-22 (at most 1e-14), both Newton steps end below 1e-26 (5.767e-28 and 6.456e-29), the iterations reach 1e-15 within the 16-step cap (3 iterations, correction 8.337e-20 at step 3). All four hold.
Pause (t5 m469 and a second one, m472): the pid was in state S at every look (16:05:45, 16:20:35, 16:21, 16:39 UTC); the factor's 48,681 s is 122 s over W43's, and a 6 min stop would be 360 s, so no stop is visible in the times. Misses in the whole forecast: the stored check, step 1's dDelta and step 2's |F| (scored above); everything in this table is in range.
