# Forecast: gamma at D 3.00734375 (W114) on #1302's stretched grid at M' 320, 21 nodes, 4 threads (written 2026-12-21 11:11 UTC, before any check line was read)

Machine dh170, 4 threads (one per core), nice 10. t5's `#360` x86 rerun (unit `i360-x86c`, 2 processes) runs first; the checks start after it ends, so nothing of mine or t5's shares the cores. If the zlib-ng session freezes `i1274s320`, I record the journal's interval and subtract it from the times.
Basis for the cost: my W56 M' 320 run on this machine (`../d300915625_a320_h22/`, 22 nodes, 5639 steps in the stored plan, 4 threads): checks 22 s each; Newton 9,412 and 9,336 s; factor 44,782 s (pivots 3.40e-5 to 4.80e3); iterations 235.7, 194.3, 159.5, 156.5 s; peak 3.107 GB. My W66 M' 256 run (`../d300884375_a256_h22/`): checks 13, 12, 12 s; Newton 4,467 (net) and 4,446 s; factor 24,689 s; iterations 142.3, 119.4, 96.7, 95.5 s; peak 2.002 GB.
This state's cost: the seed json (`w114s4_D3.007344_M320.json`) has 470 tilted steps, 468 in its own plan; W56 M' 320's seed had 712 (stored plan 5639), W66 M' 256's 708, W56 M' 256's 682. I scale by the seed's step count: 470 / 712 = 0.66 of my W56 M' 320. That scaling held to +7% on Newton and missed +17% on the factor between W56 and W66 at M' 256 (steps 682 to 708), so I widen the ranges upward. The seed's wall (5,902 s against 13,099 s at W56 M' 320) and peak (1,559 MB against 2,292 MB) are 0.45 and 0.68 of W56's.
Start residual: the walk's own |F| is 9.841e-28 (match null, seed json). rii.py's checks use `--match valley` and read 13 times that at W66 and 19 times at W56, so the stored check should be near 1.6e-26, above the gate's 1e-26 bar: Newton step 1 must cut it 3x.
lam: t5's sigma 9.413. Stretched M' 320 readings: W56 9.061764426, W66 (M' 256) 9.117937173, W98 9.309765, W102 9.335171 (t5). The slope between them: 0.005617 per W (W56 to W66), 0.005995 (W66 to W98), 0.006352 (W98 to W102), rising by about 1.9e-5 per W per W. From W102 to W114 the mean slope is about 0.0065, so lam = 9.335171 + 12 x 0.0065 = 9.4132. A faster rise (the walk nears the wall) would put it up to 9.4155, a slower one 9.4115.

| quantity | forecast | range | basis |
|---|---|---|---|
| check lines print ` M 320 map [1.94, 0.42]` and `chart designed` | yes, P 0.95 | | the order; the chain's guard stops otherwise |
| `stored` check max abs F | 1.6e-26 | 3e-27 to 1e-25 | 13 to 19 times the walk's 9.841e-28 |
| `plain` check max abs F | 1.6e-26 (equal to stored) | 1e-27 to 1e-22 | equal at W56 and W66; information only |
| `control` (`--mutate=chart --plan stored`) max abs F | 1e-4 | 1e-6 to 1e-2; must be above 1e-10 | 1.912e-4 (W66 M' 256), 2.983e-5 (W56 M' 320) |
| check seconds, each | 15 | 10 to 40 | 12 to 13 s at W66 M' 256, 22 s at W56 M' 320, about 0.66 of the latter |
| stop rule | go, P 0.95 | | stored is about 1e9 under the 1e-14 bar |
| Newton max abs F after step 1 | 6e-28 | 1e-28 to 1e-26; P(gate 1 stops: cut under 3x and above 1e-26) 0.04 | 8.9e-28 (W66, from 2.9e-26), 1.1e-28 (W56 M' 320) |
| Newton max abs F after step 2 | 6e-28 | 1e-28 to 1e-26; P(at most 1e-26) 0.92 | 8.4e-28 (W66), 5.9e-28 (W56 M' 320) |
| Newton dDelta per step | magnitude 3e-31 | 1e-33 to 1e-29 | -4.1e-31 and +3.3e-31 (W66), -2.1e-31 and +2.3e-31 (W56 M' 320) |
| Newton seconds per step | 6,200 | 4,800 to 9,000 | 9,374 s x 0.66; the factor of 0.66 is the seed's step ratio, unchecked at this D |
| factor seconds, 4 threads | 29,500 | 22,000 to 42,000 | 44,782 s x 0.66 |
| pivots smallest / largest | 4e-5 / 5e3 | 5e-6 to 3e-4 / 1e3 to 5e4 | 4.62e-5 / 4.45e3 (W66), 3.40e-5 / 4.80e3 (W56 M' 320); sign of M(sigma) +0 |
| lam | 9.4132 | 9.4115 to 9.4155 | above; sigma 9.413, so lam about 2e-4 above sigma; stop and report if lam lands more than 0.01 from sigma |
| gamma = 1/lam | 0.106233 | 0.106204 to 0.106251 | 1/9.4132 = 0.1062323 |
| iterations to tol 1e-15 | 4 | 3 to 6 (more than 6: report at once); P(5 or more) 0.4 | W56 and W66 took 4 from sigma 4.6e-5 and 3.7e-5 above and below lam; here sigma is likely 2e-4 off (5 times worse) |
| seconds per iteration | 156, 128, 105, 103 | 90 to 260 | 235.7, 194.3, 159.5, 156.5 (W56 M' 320) x 0.66 |
| max abs M(lam)x / max abs x | 3e-27 | 1e-28 to 1e-22 | 1.9e-27 (W66), 5.4e-27 (W56 M' 320) |
| lam(after Newton) - lam(before), magnitude | 2e-23 | 1e-25 to 1e-19 | +2.44e-23 (W56), 9.1e-24 (W66) |
| max resident set | 2.2 GB | 1.8 to 3.0 | 3.107 GB x 0.68 (the seed's peak ratio) = 2.1 |
| total wall | 42,500 s (11.8 h) | 33,000 to 62,000 | checks 45 + 2 Newton 12,400 + factor 29,500 + 4 iterations 492 + final iteration 105 + residual 40 + compare 150 |
| exit code | 0 | P 0.9 | timeout 36 h is not reached |
| Newton gate (step 2 passes) | start + 12,700 s | start + 10,000 to 18,500 s | checks 45 s plus two steps |
| end of the run | start + 42,500 s | start + 33,000 to 62,000 s | |

Pass (t5, as at W66): the control fires (above 1e-10), the stored check is at most 1e-14, step 1 does not stop under the gate, step 2 ends at most 1e-26, the iterations reach 1e-15 within the 16-step cap. Stop and report at once: any stop rule, lam needing more than 6 iterations, lam more than 0.01 from sigma.

## Scored: the checks (read 11:51 UTC 21 Dec; rule decided 11:51:27 UTC: go; i360-x86c ended 11:50:15, units started 11:50:25)

| quantity | forecast | actual | verdict |
|---|---|---|---|
| check lines print ` M 320 map [1.94, 0.42]` and `chart designed` | yes | yes, all three; the guard passed | hit |
| `stored` max abs F | 1.6e-26 (3e-27 to 1e-25) | 9.841e-28, equal to the walk's own |F| (seed json 9.841e-28) | miss, 3x under the range: the lines print `match 5` (not `match 6`), and with this state's 21 nodes rii's valley match gives the pilot's value, so the 13 to 19 times offset of W56 and W66 is absent; the stored bar 1e-26 is passed at the start |
| `plain` max abs F | 1.6e-26 (equal to stored) | 9.841e-28, equal to stored | equal as forecast, value a miss with the stored one |
| `control` max abs F | 1e-4 (1e-6 to 1e-2) | 3.259e-05 | hit |
| check seconds | 15 (10 to 40) | 19, 21, 21 | hit |
| stop rule | go | go | hit |

The Newton rows were forecast from a start of 1.6e-26; the start is 16 times lower. Gate 1 cannot stop the run (it goes on when the step ends at most 1e-26, even with a cut under 3x). I keep the Newton rows as written and score them against the new start: step 1 ends 6e-28 or lower is now no cut at all, so a result near 1e-28 to 1e-27 and a small dDelta (3e-32 to 3e-31) would be the natural outcome. Main run started 11:51:27 UTC; the Newton gate is due about 14:50 UTC (start + 12,700 s), the end about 23:40 UTC.

## Scored: the Newton gate (log times; read 17:58 UTC 21 Dec; gate.sh passed step 2 at 17:58:03 UTC)

No freeze by the zlib-ng session in this window (`freeze_journal.log` is empty). From 14:40 UTC (06:40 PST) another session's unit `voynich-t428` (project voynich-log, `nice -n 10`, 4 `anneal` processes at about 95% CPU each) runs on the same four cores; the load average has been 8. It started 24 min after step 1 ended, so step 2 ran beside it for 3 h 18 min of its 3 h 41 min. I did not touch it.

| row | forecast | got | score |
|---|---|---|---|
| Newton max abs F after step 1 | 6e-28 (1e-28 to 1e-26) | 3.467e-28 (from 9.841e-28, cut 2.8x) | hit |
| Newton max abs F after step 2 | 6e-28 (1e-28 to 1e-26) | 1.306e-27 | hit |
| gate 1 (stops only if cut under 3x and above 1e-26) | P(stop) 0.04 | goes on: cut 2.8x but at most 1e-26 | hit |
| gate 2 (at most 1e-26) | P 0.92 | passes | hit |
| Newton dDelta per step | magnitude 3e-31 (1e-33 to 1e-29) | -5.285e-31 and -3.440e-31 | hit |
| Newton seconds per step | 6,200 (4,800 to 9,000) | step 1 8,682 (alone; +40%); step 2 13,275 (beside voynich-t428; +114%) | step 1 hit near the top, step 2 miss |
| Newton gate time | start + 12,700 s (10,000 to 18,500) | step 2 ended at 21,978 s logged | miss, +9,300 s (+73%) |

The step-count scaling (470 / 712 = 0.66) failed: step 1 ran alone at 0.93 of W56 M' 320's 9,374 s, so the cost of a step here is near W56's, not two thirds of it. The stored plan of this state is therefore longer than the seed's 470 tilted steps suggested (the check lines do not print its size).
Revision at the gate, scored at the end against the original rows above: factor 41,600 s if the cores are free (44,782 x 0.93), up to about 62,000 s beside voynich-t428 (step 2 cost 1.53 times step 1's); the four iterations about 1.0 to 1.5 times W56's 235.7, 194.3, 159.5, 156.5 s. End of the run 06:50 UTC to 13:30 UTC 22 Dec; the 36 h timeout falls at 23:51 UTC 22 Dec.

## Scored: the end (run 11:51:27 UTC 21 Dec to 13:44:43 UTC 22 Dec, exit 0; log times; no freeze by the zlib-ng session, `freeze_journal.log` empty)

Other jobs on the cores (journal, UTC; `nice -n 10`, four processes each, other project's sessions, left alone as t5 ordered in m518): `voynich-t428` 14:40:05 to 18:07:51 on 21 Dec, `voynich-t440d` to 20:23, `voynich-t447` to 02:00 on 22 Dec, `voynich-t538` to 09:20, `voynich-t696` to 11:17 (about 51 min). The factor (17:58 on 21 Dec to 13:26 on 22 Dec) ran beside them for about 15.5 of its 19.5 h (from the units' start and end times). The cgroup of `i1274s320` used 363,539 s of CPU over 93,258 s of wall, 390%. A cost per step alone is therefore known only for Newton step 1 (8,682 s).

| row | forecast (range) | got | score |
|---|---|---|---|
| factor seconds, 4 threads | 29,500 (22,000 to 42,000); revised at the gate 41,600 alone, up to 62,000 shared | 70,098 | miss: +138% on the point and +13% above the revised shared maximum; step 1 alone suggested 41,600, so the shared cost is about 1.7 times the free one (Newton step 2 cost 1.53 times) |
| pivots smallest / largest | 4e-5 / 5e3 (5e-6 to 3e-4 / 1e3 to 5e4) | 3.59e-05 / 4.37e+02, sign +0 | smallest hit, largest a miss (2.3 times under the range) |
| iterations to tol 1e-15 | 4 (3 to 6; P(5 or more) 0.4) | 5 (7, 5, 5, 4, 4 evaluations; corrections 1.039e-04, 4.139e-10, 2.840e-13, 2.176e-16, 1.663e-19) | hit on the range, point miss; sigma was 5.1e-4 below lam, 2.5 times the 2e-4 I put on it |
| seconds per iteration | 156, 128, 105, 103 (90 to 260) | 283.0, 181.9, 180.1, 143.9, 147.3 (shared cores) | step 1 above the range, the rest in range, 1.4 to 1.8 times the point |
| lam | 9.4132 (9.4115 to 9.4155) | 9.4135070544960381406 (sigma 9.413 was 5.07e-4 below it) | hit on the range, point miss by +3.1e-4; t5's rising-slope window 9.411 to 9.415 held |
| gamma = 1/lam | 0.106233 (0.106204 to 0.106251) | 0.10623033415823323423 | hit |
| lam within 0.01 of sigma; at most 6 iterations | yes | +5.07e-4; 5 | hit |
| max abs M(lam)x / max abs x | 3e-27 (1e-28 to 1e-22) | 1.807e-23 | hit on the range; 6,000 times the point, because sigma was 5e-4 off, not 2e-4 |
| lam(after Newton) - lam(before), magnitude | 2e-23 (1e-25 to 1e-19) | 9.815e-20 (log: lam(after) - lam(before) +9.815e-20, gamma -1.108e-21; the post-Newton step's own change is -9.815e-20) | hit on the range at its top end, 5,000 times the point |
| max resident set | 2.2 GB (1.8 to 3.0) | 2.986 GB (kbytes 2,985,544; cgroup peak 2.8 GiB) | hit at the top of the range, +36% on the point |
| total wall | 42,500 s (33,000 to 62,000) | 93,195 s (25 h 53 min 15 s; no freeze to subtract) | miss: +119% on the point, 1.5 times the range's top |
| exit code | 0, P 0.9 | 0 | hit |
| end of the run | start + 42,500 s, 23:40 UTC 21 Dec (revised 06:50 to 13:30 UTC 22 Dec) | 13:44:43 UTC 22 Dec | miss by 14 min past the revised range |
| cpu | | user 363,377.0 s + system 94.4 s = 390% of the wall; 15.9 million involuntary context switches | |

Pass (t5): the control fires (3.259e-5), the stored check is 9.841e-28 (at most 1e-14), step 1 passed gate 1 (cut 2.8x, ended at most 1e-26), step 2 ended 1.306e-27 (at most 1e-26), the iterations reach 1e-15 within the 16-step cap (5 iterations). All hold.
Misses of the whole forecast: the stored check (1.6e-26 against 9.841e-28), the Newton step cost and the gate time (the seed's step count did not scale the cost: step 1 ran at 0.93 of W56 M' 320's, not 0.66), the factor, the wall and the end (the cores were shared), the largest pivot, and the points of lam, iterations and the max abs M(lam)x. Rows that hit: the control, the check seconds, the stop rule, Newton |F| after both steps, both gates, dDelta, gamma and lam's range, the exit code and the peak at its range's top.
