# Forecast: gamma on W56's stretched-grid state at M' 320 (#1302 A320), D 3.00915625, 22 nodes, 4 threads (written 2026-12-20 06:35 UTC, before any check line was read)

Machine dh170, 4 threads (one per core), nice 10. Another session of t5's may run short benchmarks (user units such as cbw-kaby.service) and freeze my unit for a few minutes; I widen the time ranges upward for that.
Reference at M 320 on this machine (W47, D 3.0094375, 5712 uniform-grid steps, B's x86 run beside it for the first 4 h 53 min): checks 48, 28, 28 s; Newton 11,586 and 11,579 s (W43 alone 10,794 and 10,911 s); factor 48,681 s; iterations 268.6, 209.5, 210.0 s; compare 212.6 s; peak 3.078 GB; wall 72,827 s. The M 384 run here (6120 steps): Newton 19,160 and 19,346 s, factor 95,718 s.
This state: 5639 steps in its stored plan (W47: 5712), so the same cost per step as W47 less 1.3%, plus whatever the mapped solver adds (the map applies a g' factor per point; I put it at 0 to +15%).
Start residual: 6.27e-28 (t5), already under the 1e-26 bar and near the Newton floor (W47 ended step 2 at 6.5e-29, W43 at 1.5e-27, the M 384 run at 1.4e-27). So Newton moves F little and Delta by about 1e-31.
Registered (comment 7881942508): lam 9.0618051 if it follows Delta (within 2.9e-5 counts as following); lam(a320) - lam(a256) 4.2e-8 if it follows Delta.

| quantity | forecast | range | basis |
|---|---|---|---|
| check lines print `map [1.94, 0.42]` and `chart designed` | yes, P 0.95 | | the order; a stop if not |
| `plain` check max abs F | 1e-27 | 1e-28 to 1e-12 | the state's own plan is the designed plan (`map_planned`); at M 384 plain equalled stored; information only |
| `stored` check max abs F | 7e-28 | 3e-28 to 3e-27 | t5's 6.27e-28 on that plan, here in rii.py's own setup of the map and chart |
| `control` (`--mutate=chart --plan stored`) max abs F | 3e-4 | 1e-6 to 1e-2 | 3.6e-4 at W47, 1.553e-4 at M 384; h and h' times 1.01 on the stretched chart |
| check seconds (plain, stored, control) | 60, 35, 35 | 25 to 250 | 48, 28, 28 s at W47, plus the map |
| stop rule | go, P 0.95 | | stored 6e-28 is 1e13 under the 1e-14 bar |
| Newton seconds per step | 11,600 | 9,500 to 15,000 | W47's 11,586 s (beside B), 5639 against 5712 steps, plus the map and any benchmark |
| Newton max abs F after step 1 | 4e-28 | 1e-29 to 1e-26; P(at most 1e-26) 0.92 | start 6.27e-28 at the floor |
| Newton max abs F after step 2 (bar 1e-26) | 3e-28 | 1e-29 to 1e-26; P(at most 1e-26) 0.92 | the floor; 6.5e-29 to 1.5e-27 at the other points |
| Newton dDelta per step | magnitude 1e-31 | 1e-34 to 1e-28 | 3.4e-31 and -2.5e-31 at the second steps of W47 and the M 384 run |
| gate 1 (stops only if cut < 3x and above 1e-26) | goes on, P 0.92 | | |
| factor seconds, 4 threads | 48,700 | 42,000 to 62,000 | 48,681 s at W47, 48,559 s at W43 (alone); the map changes the pivots, not the size |
| pivots smallest / largest | 2e-5 / 8e3 | 1e-6 to 1e-4 / 1e3 to 1e5 | 2.32e-5 / 7.67e3 (W47); the stretched grid shifts the scale of the rows |
| iterations to tol 1e-15 | 3 | 3 to 6 | sigma 9.06181 is 5.4e-7 relative above the registered lam 9.0618051; W47 (5.4e-7 off) took 3 |
| seconds per iteration | 270, 215, 215 | 190 to 400 | 268.6, 209.5, 210.0 at W47 |
| lam | 9.0618051 | 9.06177 to 9.06184 (registered: within 2.9e-5 of 9.0618051 follows Delta) | Delta of this state is 2.0509519259, the M 384 state's 2.0509531383, the M 320 uniform state's about 2.05095...; lam follows Delta with slope -23.69 per unit Delta |
| gamma = 1/lam | 0.11035322 | 0.11035288 to 0.11035358 | 1/9.0618051 |
| lam(a320) - lam(M 384, 9.0617763363) | +2.88e-5 | +0 to +6e-5 | registered; the M 384 state's Delta is 1.2e-6 above this one's |
| max abs M(lam)x / max abs x | 1e-25 | 1e-28 to 1e-23 | 5.6e-26 at W47, 6.6e-24 at M 384 |
| lam(after) - lam(before Newton) | magnitude 3e-28 | 1e-31 to 1e-24 | W47: 0.7 times the start F |
| max resident set | 3.1 GB | 3.0 to 3.8 | 3.078 GB at W47 |
| total wall | 73,500 s (20.4 h) | 60,000 to 95,000 | checks 130 + 2 Newton 23,200 + factor 48,700 + 3 iterations 700 + residual 60 + compare 215 |
| exit code | 0 | P 0.85 | |
| end of the run | about 03:10 UTC 21 Dec | 22:30 UTC 20 Dec to 09:00 UTC 21 Dec | starts about 06:50 UTC 20 Dec |
| Newton gate (step 2 passes) | about 14:00 UTC 20 Dec | 11:30 to 18:00 | |

Pass (t5): the control fires (above 1e-10), the stored check is at most 1e-14, step 1 does not stop under the new gate, step 2 ends at most 1e-26, the iterations reach 1e-15 within the 16-step cap.

## Scored: the checks (read 06:37 UTC 20 Dec; rule decided 06:37:17 UTC: go)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check lines print `map [1.94, 0.42]` and `chart designed` | yes | yes, all three | hit |
| `plain` max abs F | 1e-27 (1e-28 to 1e-12) | 1.134e-26 (equal to stored: the own plan is the stored plan) | hit, 11 times the point |
| `stored` max abs F | 7e-28 (3e-28 to 3e-27) | 1.134e-26 | miss, 3.8 times the top of the range, 18 times t5's 6.27e-28 |
| `control` max abs F | 3e-4 (1e-6 to 1e-2) | 2.983e-05 | hit |
| check seconds (plain, stored, control) | 60, 35, 35 (25 to 250) | 23, 22, 22 | miss, just under the range: the map costs nothing here and the machine had nothing beside the job |
| stop rule | go | go | hit |

Discrepancy to report: t5 gave |F| 6.27e-28 for this state on its plan (dh610, pilot.py); rii.py's check on dh170 reads 1.134e-26 on the stored plan, 18 times higher and just above the gate's 1e-26 bar. I did not test why (a different residual evaluation in rii's setup of the map and chart, or the machine, are the candidates). It means Newton step 1 starts above the bar, not below it. The gate stops step 1 only if it cuts less than 3x and ends above 1e-26.
The main run started 06:37:17 UTC (units `i1274s320`, gate `i1274s320g`). Step 1 is forecast to end about 09:50 UTC, step 2 about 13:05 UTC.

## Scored: the Newton gate (log times; read 12:27 UTC 20 Dec; gate.sh passed step 2 at 12:26:24 UTC)

Two freezes by the other session are inside step 1: 1215 s (07:40:18 to 08:00:33) and 955 s (08:08:14 to 08:24:09), 2170 s in all (journal). Step 1's log time 11,582 s minus 2170 s is 9,412 s net.

| row | forecast | got | score |
|---|---|---|---|
| Newton seconds per step | 11,600 (9,500 to 15,000) | step 1: 11,582 logged, 9,412 net of the freezes; step 2: 9,336 (no freeze) | miss, just under the range at 9,412 and 9,336 (-19% against the point): the forecast scaled W56 M 320 on the 22-node state at 11.6 ks (+7% beside-job cost) and the run had nothing beside it |
| Newton max abs F after step 1 | 4e-28 | 3.416e-28 (from 1.134e-26, cut 33x) | hit |
| Newton max abs F after step 2 | 3e-28 | 5.901e-28 (up from 3.416e-28, 1.7x) | hit within a factor 2; the step does not cut, so |F| sits at its floor here, in rii's arrangement (match 6) |
| Newton dDelta per step | not forecast as a number | -2.117e-31 and +2.318e-31 | |
| Newton gate (step 2 at or below 1e-26) | about 14:00 UTC | 12:26:24 UTC (about 13:41 with the freezes, as revised) | miss, 75 min early after the revision: both steps ran 19% under the forecast |

Gate passed: gate 1 (cut at least 3x) went on, gate 2 (5.901e-28 at most 1e-26) goes on to the factor; `i1274s320g` ended, `i1274s320` active. The AGENTS.md floor rule: step 2's cut is under 10x (it rose) and its max|dz| is not read here, so I read it at the end; t5's bar of 1e-26 decides, as ordered. The factor is forecast at 48,700 s from about 12:26 UTC, so the end of the run about 02:20 UTC 21 Dec (the freezes are behind it).

## Scored: the end (run 06:37:17 UTC 20 Dec to 01:08:23 UTC 21 Dec, exit 0; log times; 2170 s frozen by the other session inside step 1, subtracted from wall figures)

| row | forecast (range) | got | score |
|---|---|---|---|
| factor seconds, 4 threads | 48,700 (42,000 to 62,000) | 44,782 (-8.0%); alone, nothing beside it | hit |
| pivots smallest / largest | 2e-5 / 8e3 (1e-6 to 1e-4 / 1e3 to 1e5) | 3.40e-5 / 4.80e3 | hit, hit |
| iterations to tol 1e-15 | 3 (3 to 6) | 4 (6, 5, 4, 4 evaluations; corrections 1.263e-5, 3.646e-12, 4.918e-17, 1.352e-21) | hit |
| seconds per iteration | 270, 215, 215 (190 to 400) | 235.7, 194.3, 159.5, 156.5 | first two hit, third and fourth miss low (159.5 and 156.5 under 190): the iterations ran faster than W47's 209 s |
| lam | 9.0618051 (9.06177 to 9.06184; registered: within 2.9e-5 of 9.0618051 follows Delta) | 9.0617644258760983132 (sigma 9.06181 was 4.56e-5 above it) | miss: 4.07e-5 below the registered value, outside the 2.9e-5 band, and 6e-6 below the range; the registered "follows Delta" condition is not met |
| gamma = 1/lam | 0.11035322 (0.11035288 to 0.11035358) | 0.11035378464976143268 | miss, 2.0e-7 above the range |
| lam(a320) - lam(M 384, 9.0617763363) | +2.88e-5 (+0 to +6e-5) | -1.191e-5 (gamma +1.450e-7) | miss, wrong sign: the stretched M' 320 reading is below the M 384 one; against M 320 on the uniform grid (gamma 0.1103558336 = M 384 + 2.194e-6) it is -2.049e-6 |
| max abs M(lam)x / max abs x | 1e-25 (1e-28 to 1e-23) | 5.427e-27 | hit (18 times under the point) |
| lam(after) - lam(before Newton) | magnitude 3e-28 (1e-31 to 1e-24) | +2.440e-23 (gamma -2.972e-25), one more iteration of 4 evaluations, correction 4.355e-26 | miss, 24 times above the top of the range: |F| at the floor moved lam far more than 0.7 times the start F as at W47 |
| max resident set | 3.1 GB (3.0 to 3.8) | 3.107 GB (kbytes 3,107,308) | hit |
| total wall | 73,500 s (60,000 to 95,000) | 66,666 s logged and by the clock (18 h 31 min 06 s); 64,496 s (17 h 54 min 56 s) net of the 2170 s frozen | hit |
| exit code | 0, P 0.85 | 0 | hit |
| end of the run | about 03:10 UTC 21 Dec (22:30 UTC 20 Dec to 09:00 UTC 21 Dec) | 01:08 UTC | hit; 2 h 02 min early (2 h 38 min against the revised 03:46) |
| cpu | | user 255,202.4 s + system 23.1 s = 382% of the wall | |

Pass (t5): the control fires (2.983e-5, above 1e-10), the stored check is 1.134e-26 (at most 1e-14; --match out reads 6.270e-28), step 1 did not stop under the new gate (cut 33x), step 2 ended at 5.901e-28 (at most 1e-26), the iterations reach 1e-15 within the 16-step cap (correction 1.352e-21 at step 4). All hold.
Misses in the whole forecast: the stored check (3.8 times the range top; cause found, match node 6 against the solver's null), the Newton seconds (just under the range), lam, gamma, the difference to the M 384 reading, the Newton seconds, iterations 3 and 4 (seconds), and lam(after) - lam(before). Lam, gamma and the difference are the physics misses: I took the registered value from Delta's slope and it did not hold at the stretched grid by 4.07e-5.
