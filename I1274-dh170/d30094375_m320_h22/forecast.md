# Forecast: gamma on mm5's 22-node walk state W47 at D 3.0094375, M 320, 4 threads (written 2026-12-17 09:55 UTC, before any check line)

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
| end of the run | about 07:00 UTC 18 Dec | 04:50 to 11:30 | starts about 09:55 UTC 17 Dec |
| Newton gate (both steps below 1e-26) | at about 16:15 UTC 17 Dec | 14:45 to 17:45 | |

Pass (t5, as for W43): the control fires (above 1e-10), the stored check is at most 1e-14, each Newton step ends below 1e-26, the iterations reach 1e-15 within the 16-step cap.
