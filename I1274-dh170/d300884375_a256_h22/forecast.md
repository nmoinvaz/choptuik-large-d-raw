# Forecast: gamma at D 3.00884375 (W66) on #1302's stretched grid at M' 256, 22 nodes, 4 threads (written 2026-12-21 01:18 UTC, before any check line was read and before GO)

Machine dh170, 4 threads (one per core), nice 10, nothing else of mine beside it. t5 says the other session will not freeze dh170 again; if a unit freeze comes, its journal interval is subtracted from the times.
Basis for the cost: dh370's W56 run at M' 256 (`I1274-dh370/d300915625_a256_h22`, 10 threads): checks 13, 11, 10 s; Newton 3683 and 3691 s; factor 16,592 s (pivots 4.67e-5 to 4.02e3); iterations 103.6, 88.5, 70.0, 71.2 s; peak 2.16 GB; wall 24,398 s. Its ratios to dh370's uniform M 320 (Newton 8,668 s, factor 36,559 s, peak 3.26 GB): 0.425, 0.454 and 0.66. My W56 M' 320 on this machine (`../d300915625_a320_h22/`, 4 threads): Newton 9,412 and 9,336 s, factor 44,782 s, iterations 235.7, 194.3, 159.5, 156.5 s, peak 3.107 GB. This state's stored plan has 708 tilted steps against 682 for W56 at M' 256 (+3.8%; seed json `a256w66_D3.008844_M256.json`).
Start residual: the pilot's own |F| is 2.198e-27 on its plan (seed json, match null). rii.py's checks use `--match valley` and read about 19 times that (W56: 6.27e-28 to 1.134e-26 here, 6.81e-28 to 1.317e-26 on dh370; t5 m495), so the stored check should be near 4e-26, above the gate's 1e-26 bar: Newton step 1 must cut it 3x or end at most 1e-26.
lam: t5's sigma 9.1179 (uniform M 320 at W66 gives 9.11774; at W56 the stretched grid sat 1.68e-4 above uniform M 320). M' 256 against M' 320 at W56 was -1.09e-7 (dh370 9.061764317 against mine 9.061764426). So 9.11774 + 1.68e-4 - 1.1e-7 = 9.117908; dh370's M' 320 partner should read about 9.1179081. The offset 1.68e-4 is a W56 number, and my W56 forecast from a Delta slope missed by 4.07e-5, so I give lam a band of about 2e-4.

| quantity | forecast | range | basis |
|---|---|---|---|
| check lines print ` M 256 map [1.94, 0.42]` and `chart designed` | yes, P 0.95 | | the order; the chain's guard stops otherwise |
| `stored` check max abs F | 4e-26 | 1e-26 to 2e-25 | 19 times the pilot's 2.198e-27 (the match-6 offset at W56) |
| `plain` check max abs F | 4e-26 (equal to stored) | 1e-27 to 1e-22 | at W56 plain equalled stored; information only |
| `control` (`--mutate=chart --plan stored`) max abs F | 1.2e-4 | 1e-6 to 1e-2; must be above 1e-10 | 1.254e-4 (dh370 W56 M' 256), 2.983e-5 (mine, M' 320) |
| check seconds, each | 15 | 10 to 40 | 10 to 13 s on dh370 (10 threads), 22 s at M' 320 here |
| stop rule | go, P 0.95 | | stored is about 1e10 under the 1e-14 bar |
| Newton max abs F after step 1 | 7e-28 | 1e-28 to 1e-26; P(gate 1 stops: cut under 3x and above 1e-26) 0.03 | 1.9e-28 and 3.4e-28 at W56; this start residual is 3 times W56's |
| Newton max abs F after step 2 | 5e-28 | 1e-28 to 1e-26; P(at most 1e-26) 0.92 | 1.06e-28 and 5.9e-28 at W56 |
| Newton dDelta per step | magnitude 3e-31 | 1e-33 to 1e-29 | +1.5e-31 and -1.2e-32 (dh370), -2.1e-31 and +2.3e-31 (mine) |
| Newton seconds per step | 4,150 | 3,600 to 5,200 | 9,374 s x 0.425 x 1.038 = 4,135 (mine) and 3,687 s x 1.038 x 1.08 = 4,130 (dh370 route) |
| factor seconds, 4 threads | 21,100 | 18,000 to 26,000 | 44,782 s x 0.454 x 1.038 |
| pivots smallest / largest | 4e-5 / 4.5e3 | 1e-6 to 1e-3 / 1e2 to 1e6 | 4.67e-5 / 4.02e3 and 3.40e-5 / 4.80e3 at W56; sign of M(sigma) +0 |
| lam | 9.117908 | 9.1177 to 9.1181 | above; sigma 9.1179, so lam about 8e-6 above sigma (range -2.2e-4 to +2.4e-4); stop and report if lam lands more than 0.01 from sigma |
| gamma = 1/lam | 0.1096743 | 0.1096718 to 0.1096768 | 1/9.117908 |
| lam(M' 256, W66) minus uniform M 320 reading 9.11774 | +1.67e-4 | +0.5e-4 to +3e-4 | the W56 stretched-grid offset 1.68e-4 less 1.1e-7 |
| iterations to tol 1e-15 | 3 | 3 to 5 (more than 6: report at once); P(4) 0.4 | W56 took 4 from sigma 4.6e-5 above lam, W47 took 3 from 5.4e-7 relative; here sigma is about 9e-7 relative off |
| seconds per iteration | 100, 82, 66 | 55 to 160 | 103.6, 88.5, 70.0 (dh370, 10 threads); mine at M' 320 ran 0.9 times dh370's, hence the same |
| max abs M(lam)x / max abs x | 8e-27 | 1e-28 to 1e-22 | 5.3e-27 at W56 M' 256, 5.4e-27 at M' 320 |
| lam(after Newton) - lam(before), magnitude | 3e-23 | 1e-25 to 1e-19 | +2.469e-23 and +2.440e-23 at W56 |
| max resident set | 2.1 GB | 1.8 to 2.6 | 3.107 GB x 0.66 = 2.05 (dh370: 2.16 GB at M' 256) |
| total wall | 30,000 s (8.3 h) | 25,000 to 38,000 | checks 45 + 2 Newton 8,300 + factor 21,100 + 3 iterations 250 + final iteration 65 + residual 40 + compare 110 |
| exit code | 0 | P 0.9 | |
| Newton gate (step 2 passes) | start + 8,500 s | start + 7,500 to 11,000 s | start is GO, about 01:55 UTC at the latest |
| end of the run | start + 30,000 s | start + 25,000 to 38,000 s | |

Pass (t5, as for W56): the control fires (above 1e-10), the stored check is at most 1e-14, step 1 does not stop under the gate, step 2 ends at most 1e-26, the iterations reach 1e-15 within the 16-step cap. Stop and report at once: any stop rule, lam needing more than 6 iterations, lam more than 0.01 from sigma.

## Scored: the checks (read 01:27 UTC 21 Dec; rule decided 01:27:23 UTC: go; GO at 01:26:46 UTC)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check lines print ` M 256 map [1.94, 0.42]` and `chart designed` | yes | yes, all three; the guard passed | hit |
| `stored` max abs F | 4e-26 (1e-26 to 2e-25) | 2.876e-26 (13 times the pilot's 2.198e-27); above the 1e-26 bar as forecast | hit |
| `plain` max abs F | 4e-26 (equal to stored) | 2.876e-26, equal to stored | hit |
| `control` max abs F | 1.2e-4 (1e-6 to 1e-2) | 1.912e-04 | hit |
| check seconds | 15 (10 to 40) | 13, 12, 12 | hit |
| stop rule | go | go | hit |

Input sha256 at the start equals the order's file (7f703c77...3f47). The main run started 01:27:23 UTC (units `i1274s256`, gate `i1274s256g`). Step 1 is due about 02:37 UTC, the gate about 03:50 UTC.

## Scored: the Newton gate (log times; read 04:03 UTC 21 Dec; gate.sh passed step 2 at 04:03:13 UTC)

The one freeze (01:41:31 to 01:48:29 UTC, 418 s by the journal) is inside step 1: 4,885 s logged is 4,467 s net.

| row | forecast | got | score |
|---|---|---|---|
| Newton max abs F after step 1 | 7e-28 (1e-28 to 1e-26) | 8.946e-28 (from 2.876e-26, cut 32x), dDelta -4.098e-31 | hit |
| Newton max abs F after step 2 | 5e-28 (1e-28 to 1e-26) | 8.362e-28 (cut 1.07x), dDelta +3.306e-31 | hit |
| Newton dDelta per step | magnitude 3e-31 (1e-33 to 1e-29) | -4.098e-31 and +3.306e-31 | inside the range |
| gate 1 (stops only if cut under 3x and above 1e-26) | P(stop) 0.03 | goes on (cut 32x) | hit |
| gate 2 (at most 1e-26) | P 0.92 | passes | hit |
| Newton seconds per step | 4,150 (3,600 to 5,200) | step 1 4,467 net (4,885 logged), step 2 4,446 | hit, +7.6% and +7.1% on the point (dh370's route gave 4,130; the 4-thread factor against 10 threads is the likelier part) |
| Newton gate time | start + 8,500 s (7,500 to 11,000) | step 2 ended at 9,343 s logged, 8,925 s net of the freeze | hit |

Gate passed: the factor started 04:03 UTC. The unit `i1274s256` is active and `i1274s256g` ended. Factor forecast 21,100 s, so the end of the run about 09:55 UTC.

## Scored: the end (run 01:27:23 to 11:04:10 UTC 21 Dec, exit 0; log times, freeze 418 s inside Newton step 1)

| row | forecast (range) | got | score |
|---|---|---|---|
| factor seconds, 4 threads | 21,100 (18,000 to 26,000) | 24,689 (+17% on the point) | hit; the scaling from dh370's M' 256 ratio (0.454 of M 320) and the 3.8% step count ran low: 24,689 / 44,782 = 0.551 of my W56 M' 320 factor |
| pivots smallest / largest | 4e-5 / 4.5e3 | 4.62e-5 / 4.45e3, sign of M(sigma) +0 | hit, hit |
| iterations to tol 1e-15 | 3 (3 to 5; P(4) 0.4) | 4 (steps 1 to 4: 6, 5, 4, 4 evaluations; correction 6.029e-22 at step 4) | hit on the range, point miss: sigma was 4.1e-6 relative below lam, not 1e-6 |
| seconds per iteration | 100, 82, 66 (55 to 160) | 142.3, 119.4, 96.7, 95.5 | hit on the range; about 1.4 times the point (4 threads beside no one, against dh370's 10) |
| lam | 9.117908 (9.1177 to 9.1181) | 9.1179371731396308119 (sigma 9.1179 was 3.72e-5 below it) | hit on the range, point miss by +2.9e-5 (I put the offset 1.68e-4 from W56 and it is 1.97e-4 here) |
| gamma = 1/lam | 0.1096743 (0.1096718 to 0.1096768) | 0.10967392964122216596 | hit |
| lam minus uniform M 320 reading 9.11774 | +1.67e-4 (+0.5e-4 to +3e-4) | +1.972e-4 | hit |
| lam within 0.01 of sigma; at most 6 iterations | yes | +3.7e-5; 4 | hit |
| max abs M(lam)x / max abs x | 8e-27 (1e-28 to 1e-22) | 1.907e-27 | hit |
| lam(after Newton) - lam(before), magnitude | 3e-23 (1e-25 to 1e-19) | 9.113e-24 (log: lam(after) - lam(before) -9.113e-24, gamma +1.096e-25; the post-Newton step's own change is +9.113e-24) | hit |
| max resident set | 2.1 GB (1.8 to 2.6) | 2.002 GB (kbytes 2,002,196) | hit |
| total wall | 30,000 s (25,000 to 38,000) | 34,606 s logged; 34,188 s net of the 418 s freeze (9 h 29 min 48 s) | hit; +14% on the point, made of the factor's +3,589 s |
| exit code | 0, P 0.9 | 0 | hit |
| end of the run | start + 30,000 s | start + 34,606 s (11:04 UTC); with the freeze subtracted, start + 34,188 s | hit |
| cpu | | user 134,832.6 s + system 25.3 s = 390% of the wall | |

Pass (t5): the control fires (1.912e-4), the stored check is 2.876e-26 (at most 1e-14), step 1 passed gate 1 (cut 32x), step 2 ended 8.362e-28 (at most 1e-26), the iterations reach 1e-15 within the 16-step cap (4 iterations). All hold. Misses of the point, all inside their ranges: lam (+2.9e-5), iterations (4 against 3), factor (+17%), seconds per iteration (+40%). The stored check (13 times the pilot's value against my 19 times) and the Newton rows hit.
