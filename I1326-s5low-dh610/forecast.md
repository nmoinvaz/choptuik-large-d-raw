# forecast.md: 1326s5low, solution 5 from D 60 down with the center series (written 2026-12-26 01:38 UTC)

Basis: D = inf, M 17 -> 25 took 15 s and 101 s (4 threads, load 35 on 20 cores, build FL 5 IL 3); series_low.py's table of solution 3.

| item | forecast |
|---|---|
| control, D inf M 33 J 130 | Delta 1.228212336369 +- 1e-7; 4 to 8 min a solve |
| M step 41 -> 49 at D 60.7771 (J 130) | 1e-9 to 1e-10 as for solution 6 (1.4e-10); 41 is enough if 33 -> 41 is below 1e-8 |
| J step at D 60.7771, J 130 -> 170 | 1e-7 to 1e-6 (solution 6 J 130 was 7e-7 short), so J 170 |
| seconds a solve at M 41, J 170 | 10 to 20 min under this load |
| smallest choice | M 41, J 170 at D 50 and up; J grows from D 30 down |
| walk, 3 solves a point | 30 to 60 min a point at M 41 -> about 40 points to D 15, so 20 to 40 h: more than the cap; reach about D 30 to 25 in 12 h |
| stop | the nearest curve is not 5 near the 5/1 crossing D 50.60? Solution 5 is above 1 below that; expect no stop before D 30 |

## Step 2 scored and the choice (written 2026-12-26 02:36 UTC, from step2/D*/chain.jsonl)

Control: D inf M 33 J 130 Delta 1.2282123363687 (limit 1e-7 from 1.228212336369: off by 3.3e-13). Scored: forecast 4 to 8 min, took 147 s on 4 threads at load 35.

| D | M 33->41 (J 170) | M 41->49 (J 170) | J 130->170 (M 41) | J 170->210 (M 41) |
|---|---|---|---|---|
| 60.7771 | +2.9e-9 | +2.3e-13 | -1.8e-10 | not run |
| 46 | +7.8e-9 | +6.1e-12 | +9.5e-6 | -1.3e-13 |

Solves at 2 threads, load 30, M 41 J 170: 376 s (D 60.7771) and 489 s (D 46); M 49 J 170 616 s and 694 s; M 41 J 210 447 s. Memory (rss): M 33 168 MB, M 41 250 MB, M 49 347 MB at J 170, 306 MB at M 41 J 210.
Forecast scored: M step 41->49 at D 60.7771 1e-9 to 1e-10 (got 2.3e-13 at J 170, -2e-10 at J 130 — better); J step 130->170 1e-7 to 1e-6 (got 1.8e-10 at D 60.7771, 9.5e-6 at D 46 — right at D 46); seconds 10 to 20 min (got 6 to 8 min).
Choice: M 41, J 170 down to D 46 (M step 7.8e-9 at D 46, J step 1.3e-13). The point is (33, J), (41, J), (41, J + 40) as series_low.py does it. D 54.8447 stopped at M 25 and D 50 (J 130 then J 170, 210) was left to run, to free threads for the walk.

## Walk, D 46 down (written 2026-12-26 02:36 UTC, before the run)
Per point 3 solves at 2 threads, load 30: 245 + 489 + 450 s = 20 min; at 4 threads about 13 min. 18 points to D 15 = 4 to 6 h. J grows at lower D: solution 3 needed 210 at D 20, 250 at 14; expect J 170 to D 35, 210 to D 22, 250 below, which adds about 30% to the solve times.
Hours to D 15: 5 to 7 (without a failed step). A step that is not taken costs one more point.

## D 9.5 (written 2026-12-26 20:20 UTC from the clock, before the run)
J needed, the smallest tested J that passes (J step < 1e-6): D 12 1340, 11.5 1340, 11 1800, 10.5 2300 (1800 gave -1.4e-6), 10 about 2300 (M 57 J 2300: -8.6e-7). It rises about 450 per 0.5 of D, and the J step falls by e-fold per 60 to 80 of J (D 10: 8.6e-7 at J 2300, 1.5e-9 at J 2800). So D 9.5 needs about 2750; J 3100 leaves about 5 e-folds. Second J = 3100 + 470 = 3570, above 10 * floor(1.15 * 3100 / 10) = 3560.
M: the step 49 to 57 was 4.3e-7 at D 10.5 and 1.2e-6 at D 10; 57 to 65 was 1.1e-8 at D 10. Expect about 3e-8 at D 9.5 with M 65 (M 57 would fail).
Memory (rss measured at J 170, M 33, 41, 49 and at M 41 J 210, so about 8.5e-4 MB * M^2 * J, linear in J): M 65 J 3570 about 12.6 GB (M 57 J 3100 about 8.6 GB). The machine has 24 GB available now. D 10's solves were not measured; this run's peak is read from the unit's MemoryPeak.
Time per Newton step at 4 threads, load 15 to 27: 212 s (M 57 J 1300), 338 s (J 1800), 572 s (J 2300), 755 s (M 65 J 2800); about J^2. Scaled to J 3100: M 57 about 830 s, M 65 about 1000 s, M 65 J 3570 about 1330 s. Steps as at D 10: 5, 3, 2: 4200 + 3000 + 2700 = 9900 s, about 2.8 h; 2.5 to 3.5 h with load. Started at 20:25 it ends about 23:15 to 00:00. A second try after a failed J or M step would pass 01:00, so one D only.
Scored (D 9.5, started 20:18, solved 22:25 UTC by the unit's journal): M 65 J 3100 to 3570, 5/3/2 steps, 3554 + 2439 + 1603 s = 7596 s, unit wall 2 h 07 min (forecast 9900 s: 23% under; the time per step fell with a lighter load). M step 57 to 65 -3.4e-8 (forecast about 3e-8, right). J step 3100 to 3570 -3.2e-7 (forecast about 1e-9: wrong by 300; the J step falls slower than e-fold per 60 to 80 J here, so D 9.5 at J 3100 passes with a margin of 3 only, and J needed is about 3000 to 3100, not 2750). Memory: the unit's cgroup peak was 3 GB (forecast 8.6 GB for M 57, 12.6 GB for M 65 J 3570: the M^2 J model over-predicts by 4). Cap: 22:25 end, inside 01:00; no second D was started (about 2.2 h would pass it).
