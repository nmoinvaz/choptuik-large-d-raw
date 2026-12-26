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
