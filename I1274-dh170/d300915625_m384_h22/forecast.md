# Forecast: gamma on W56's M 384 state (B384 state 5) at D 3.00915625, 22 nodes, 4 threads (written 2026-12-18 06:21 UTC, before any check line was read)

Machine dh170, 4 threads (one per core), nice 10, nothing else running (W47's run had #413's step 5 beside it for its first 4 h 53 min).
Reference at M 320 on this machine (W47, D 3.0094375, 5691 stored-plan steps): checks 48, 28, 28 s; Newton steps 11,586 and 11,579 s (beside B; W43 alone 10,794 and 10,911 s); factor 48,681 s (W43 48,559 s); iterations 268.6, 209.5, 210.0 s; compare 212.6 s; peak 3.078 GB; wall 72,827 s.
M 320 reading at this D (F702): lam 9.0615961895821004221, gamma 0.1103558334622851535638584. Sigma 9.06159 is 6.8e-7 relative below it.
Scaling M 320 to M 384 (t5's): Newton x1.44 to x1.73, factor x1.73, peak 4.4 to 5.3 GB.

One point I flag before the run. The start residual is about 2.8e-17 (the Mac's stored check), 5 orders above W47's 1.5e-22. Mixed Newton (f64 Jacobian, double-double residual) contracts max abs F by about 4e-6 to 5e-5 per step down to a floor near 1e-28 (W47: 1.5e-22 to 5.8e-28; W43: 1.1e-24 to 4.6e-29). From 2.8e-17 step 1 should therefore end near 1e-22, above the watcher's 1e-26 bar, and `watch_newton.sh` stops the unit after any Newton line above the bar. I expect it to fire after step 1 (about 5 h in). The saved step-1 state would then be the input of any continuation. I run the recipe as ordered and report at once if it fires.

| quantity | forecast | range | basis |
|---|---|---|---|
| `plain` check max abs F | 3e-17 | 1e-17 to 1e-9 | own plan on a state solved on state 4's plan; information only; at W47 own and stored agreed within 1.6x, but a fresh plan can differ far more (6.4e-7 at D 3.011, M 320) |
| `stored` check max abs F | 2.8e-17 | 2.5e-17 to 1e-16 | the Mac's 2.794e-17 (md9 venv); state5.py's 2.18e-17 |
| `control` (`--mutate=chart --plan stored`) max abs F | 3e-4 | 1e-6 to 1e-3 | 3.614e-04 at W47, 3.120e-04 at W43 |
| check seconds (plain, stored, control) | 70, 40, 40 | 25 to 250 | 48, 28, 28 s at W47 times about 1.4; the Mac's stored check took 69 s |
| stop rule | go, P 0.97 | | stored 2.8e-17 is 3.6e2 under the 1e-14 bar |
| Newton seconds per step | 17,500 | 15,000 to 21,000 | W43's alone 10.8 ks times 1.44 to 1.73 (no job beside) |
| Newton max abs F after step 1 | 3e-22 | 1e-24 to 1e-20; P(below 1e-26) 0.05 | 2.8e-17 times a contraction of 4e-6 to 5e-5 |
| Newton max abs F after step 2 (bar 1e-26) | 3e-27 | 3e-28 to 1e-25; P(below 1e-26) 0.65 | 1e-5 contraction from the step 1 value; the floor is near 1e-28 to 1e-27 |
| Newton dDelta per step | step 1 magnitude 5e-20; step 2 magnitude 3e-25 | 1e-21 to 1e-18; 1e-27 to 1e-22 | W47: +2.6e-25 at start 1.5e-22 (gain 1.7e-3), +3.4e-31 at 5.8e-28 |
| watcher fires after step 1 | P 0.9 | | see the note above |
| factor seconds, 4 threads | 84,000 | 65,000 to 105,000 | 48,559 s at W43 times 1.73; no job beside |
| pivots smallest / largest | 2e-5 / 1e4 | 5e-6 to 8e-5 / 2e3 to 5e4 | 2.32e-5 / 7.67e3 (W47), 2.39e-5 / 5.79e3 (W43) |
| iterations to tol 1e-15 | 4 | 3 to 6 | sigma 6.8e-7 relative below the M 320 lam; the M 384 lam is off from that by the M error; W47 (5.4e-7 off) took 3 |
| seconds per iteration | 340, 270, 270 | 230 to 450 | 268.6, 209.5, 210.0 at W47 times about 1.3 |
| lam | 9.0615962 | 9.0615960 to 9.0615964 | the M 320 reading plus the M error, which I put near 3e-9 in magnitude |
| gamma = 1/lam | 0.11035583 | 0.11035581 to 0.11035585 | 1/lam |
| gamma(M 384) - gamma(M 320) magnitude | 3e-10 | 1e-14 to 3e-7 | no M 384 reading near the wall exists; at D 3.15 the M 96 to M 128 steps were 5e-10 to 5e-9, and the error falls with M |
| max abs M(lam)x / max abs x | 1e-24 | 1e-27 to 1e-21 | 5.6e-26 at W47 (state F 5.8e-28 to 6.5e-29); here the state's F is 1e-22 to 1e-27 |
| lam(after) - lam(before Newton) | magnitude 1e-17 | 1e-19 to 1e-15 | W47: 1.0e-22 at start 1.5e-22 (0.7 times it); W43: 1.8e-25 at 1.1e-24 (0.17 times it); start here 2.8e-17 |
| max resident set | 4.6 GB | 4.2 to 5.5 | 3.078 GB at W47 times 1.44 to 1.73 gives 4.4 to 5.3 |
| total wall (if the watcher stays quiet) | 120,000 s (33 h) | 100,000 to 145,000 | checks 150 + 2 Newton 35,000 + factor 84,000 + 4 iterations 1,150 + residual 80 + compare 300 |
| exit code of the main run | 0 | P 0.1 (the watcher most likely stops it) | |
| end of the run | about 15:30 UTC 19 Dec | 11:00 UTC 19 Dec to 22:30 UTC 19 Dec | if not stopped; starts about 06:25 UTC 18 Dec |
| Newton gate (both steps below 1e-26) | about 17:00 UTC 18 Dec | 12:30 to 20:30 | step 1 ends about 11:30 UTC |

Pass (t5, as for W47): the control fires (above 1e-10), the stored check is at most 1e-14, each Newton step ends below 1e-26, the iterations reach 1e-15 within the 16-step cap. I expect the Newton criterion to fail at step 1 (P 0.9).

## Rule change (t5 m489, 06:22 UTC 18 Dec; see README)

After my flag t5 replaced the 1e-26 watcher by dh370's gate rule (`gate.sh`, unit `i1274w56g`): step 1 stops the unit only if it cuts max abs F by less than 3x; step 2 passes at max abs F of at most 1e-26 (the factor goes on); above 1e-26 after step 2 the unit stops before the factor and t5 decides. My rows "watcher fires after step 1 (P 0.9)" and "exit code 0 (P 0.1)" were for the old watcher. Under the new rule I put P(step 1 cuts at least 3x) 0.98, P(step 2 ends at most 1e-26) 0.65, P(exit 0 of the main run) 0.6.

## Scored: the checks (read 06:24 UTC 18 Dec; rule decided 06:24:32 UTC: go)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| `plain` max abs F | 3e-17 (1e-17 to 1e-9) | 2.794e-17 (equal to stored: the own plan is the stored plan here) | hit |
| `stored` max abs F | 2.8e-17 (2.5e-17 to 1e-16) | 2.794e-17 (the Mac's value, 4 digits) | hit |
| `control` max abs F | 3e-4 (1e-6 to 1e-3) | 1.553e-04 | hit |
| check seconds (plain, stored, control) | 70, 40, 40 | 84, 45, 43 | hit (range 25 to 250) |
| stop rule | go | go | hit |

The main run started 06:24:32 UTC (units `i1274w56`, gate `i1274w56g`). Step 1 is forecast to end about 11:15 UTC, step 2 about 16:10 UTC.

## Scored: Newton step 1 (log time 19,205 s, 11:44 UTC 18 Dec)

| row | forecast | got | score |
|---|---|---|---|
| Newton seconds, step 1 | 17,500 (15,000 to 21,000) | 19,160 (+77% on W43's 10,794 s alone, +65% on W47's 11,586 s; 1.77x W43) | hit, at the upper end of t5's 1.44 to 1.73 scaling |
| Newton max abs F after step 1 | 3e-22 (1e-24 to 1e-20; P below 1e-26 0.05) | 4.162e-26 | miss, 4 orders under the point and 2.4e2 under the range; the contraction was 1.5e-9, not 4e-6 to 5e-5 (W47: 3.8e-6, W43: 4.2e-5), so the step is not floor-limited at 1e-5 here |
| Newton dDelta, step 1 | magnitude 5e-20 (1e-21 to 1e-18) | +5.323e-19 | hit (gain 1.9e-2 of the start F, against 1.7e-3 at W47) |
| gate 1 (cut at least 3x) | P 0.98 | passes, cut 6.7e8x | hit |

Gate 1 passed at 11:44:41 UTC (`gate.out`); the unit and the gate are active. Step 2 is forecast to end about 17:05 UTC; the forecast rows for step 2, lam(after) - lam(before) (start F 2.8e-17, so the gain-times-F estimate stands) and the end stay as written.

## Scored: the Newton gate (log times; read 17:07 UTC 18 Dec)

| row | forecast | got | score |
|---|---|---|---|
| Newton seconds, step 2 | 17,500 (15,000 to 21,000) | 19,346 (step 1: 19,160) | hit |
| Newton max abs F after step 2 (bar 1e-26) | 3e-27 (3e-28 to 1e-25; P below 1e-26 0.65) | 1.387e-27 (cut 30x from step 1's 4.162e-26) | hit |
| Newton dDelta, step 2 | magnitude 3e-25 (1e-27 to 1e-22) | -2.475e-31 | miss, 4 orders under the low end: step 1 left F 6 orders lower than I forecast, so step 2 moved Delta that much less |
| gate 2 (at most 1e-26) | P 0.65 | passes at 1.387e-27, the factor goes on | hit |
| Newton gate time | about 17:00 UTC (12:30 to 20:30) | step 2 ended 38,552 s, 17:07:15 UTC | hit |

Both gates passed (`gate.out`). Peak so far 3.63 GB (cgroup MemoryPeak of `i1274w56`), under my 4.6 GB point (range 4.2 to 5.5); the factor will show whether it rises. The factor is forecast at 84,000 s, so the end is about 16:40 UTC 19 Dec.

## Scored: the end (run 06:24:32 UTC 18 Dec to 20:21:46 UTC 19 Dec, exit 0; log times)

| row | forecast (range) | got | score |
|---|---|---|---|
| factor seconds, 4 threads | 84,000 (65,000 to 105,000) | 95,718 (1.97 times W43's 48,559, against the 1.73 of the cube of M) | hit, in the upper third |
| pivots smallest / largest | 2e-5 / 1e4 (5e-6 to 8e-5 / 2e3 to 5e4) | 2.46e-5 / 9.01e3 | hit, hit |
| iterations to tol 1e-15 | 4 (3 to 6) | 4 (step 1 took 6 evaluations, 2 took 5, 3 and 4 took 4) | hit |
| seconds per iteration | 340, 270, 270 (230 to 450) | 776.1, 444.2, 347.5, 355.3 | step 1 miss (1.7 times the top of the range; 6 evaluations at M 384 and a large first move), the rest hit |
| lam | 9.0615962 (9.0615960 to 9.0615964) | 9.0617763362642870333 | miss, 1.8e-4 above the top of the range |
| gamma = 1/lam | 0.11035583 (0.11035581 to 0.11035585) | 0.11035363960574748884 | miss, 2.2e-6 below the bottom of the range |
| gamma(M 384) - gamma(M 320) magnitude | 3e-10 (1e-14 to 3e-7) | 2.194e-6 (sign negative; 1.988e-5 relative) | miss, 7,300 times the point and 7 times the top of the range: I assumed the M error falls as fast as it did at D 3.15 (5e-10 to 5e-9 between M 96 and M 128); near the wall it does not |
| max abs M(lam)x / max abs x | 1e-24 (1e-27 to 1e-21) | 6.580e-24 | hit |
| lam(after) - lam(before Newton) | magnitude 1e-17 (1e-19 to 1e-15) | -2.241e-18 (gamma +2.729e-20) | hit |
| max resident set | 4.6 GB (4.2 to 5.5) | 4.438 GB (kbytes 4,438,200; 1.44 times W47's 3.078, the M-squared scaling) | hit |
| total wall | 120,000 s (33 h) (100,000 to 145,000) | 136,634 s (37 h 57 min 14 s) | hit, +13.9% on the point |
| exit code of the main run | 0 (P 0.6 under the gate rule) | 0 | hit |
| end of the run | about 15:30 UTC 19 Dec (11:00 to 22:30) | 20:21 UTC 19 Dec | hit |
| cpu | | user 536,574.5 s + system 27.5 s = 392% of the wall | |

Pass (t5, as for W47): the control fires (1.553e-4, above 1e-10), the stored check is 2.794e-17 (at most 1e-14), step 1 cut max abs F by 6.7e8 (gate 1: at least 3x) and step 2 ended at 1.387e-27 (gate 2: at most 1e-26), the iterations reach 1e-15 within the 16-step cap (4 iterations, correction 3.722e-19). All hold.
Misses in the whole forecast: step 1's |F| (4.162e-26 against 3e-22), step 2's dDelta (-2.475e-31 against 3e-25), the first iteration's time, and lam, gamma and the M difference. The last three are one miss: the M error of the M 320 reading is 7,300 times what I put.
Not explained: why the M error is 2.0e-5 relative here. The M 384 state's own checks are clean (stored 2.794e-17 equal to the Mac's; Newton to 1.387e-27; M(lam)x 6.58e-24), so the M 384 reading is a converged solve of its own equations; the difference to M 320 is a property of the two discretizations (and of two different states, each solved on its own plan), not of this run. I did not test it further.
