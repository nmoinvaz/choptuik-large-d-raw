# R4 forecast, 2026-12-16 16:30 UTC (written before the runs; W51/W52 still in call 3; t5's m408 forecast is in its message)

Basis: R3's two calls (1,958 and 1,952 s) with the valley 2,431 -> 3,120 and the total 5,691 -> 4,671. Fitting call time = a x outer steps + b x valley
steps to the stored plan (3,260 outer + 2,431 valley = W51/W52's call 2,207 to 2,229 s) and R3's (1,551 + 3,120 = 1,955 s) gives b/a = 1.40
(t5 reads the same ratio) and a valley step about 0.46 s. The valley at tol 1e-30: W49 2,735 and W50 2,725 steps (point check, own plan; t5's 1e-30
number), so about 2,800 at W51/W52 with the outer plan kept at 3,260.

| Row | W51r | W52r |
|---|---|---|
| "replan at the state" valley | 2,431 -> 2,800 (2,700 to 2,900) | 2,431 -> 2,810 (2,700 to 2,920) |
| total = 3,260 + valley (P 0.95 that it is exact) | 6,060 (5,960 to 6,160) | 6,070 (5,960 to 6,180) |
| replan time | 12 s (6 to 30; R3 16 s for all segments) | 12 s |
| start \|F\| (state 0) | 4e-21 (1e-22 to 3e-20); P(<= 1e-20) 0.7 | 1.4e-20 (4e-22 to 1e-19); P(<= 1e-20) 0.4 |
| Newton calls | 1 (P 0.75) | 1 |
| call 1 | 2,390 s (2,290 to 2,520), +7% against W51's 2,229 s | 2,390 s (2,290 to 2,520) |
| chords after call 1 | 0 (P 0.6), else 1 to 6 | 0 |
| final \|F\| | 2e-27 (3e-28 to 1e-26); P(<= 1e-26) 0.93 | same |
| wall | 2,470 s (2,360 to 2,620) | 2,470 s |
| \|dDelta\| vs stored | 2e-23 (3e-24 to 2e-22); P(<= 1e-20) 0.98 | 2e-23 |
| replan_check exit 0 | P 0.95 | 0.95 |
| delta check exit 0 (control fires) | P 0.95 | 0.95 |
| point check stored \|F\| = final \|F\| (ratio within 1.05) | P 0.9 | 0.9 |
| point check own \|F\| (tol 1e-32, all segments) | 1e-23 (2e-25 to 1e-22) | 1e-23 |
| own \|F\| <= 1e-20 (bar d) | P 0.93 | 0.93 |
| own = stored = final to four digits | P 0.1 | 0.1 |
| all four bars pass on both | P 0.8 | |

Reasoning for the own |F|: the stored valley is about 4e4 times looser in tol than 1e-32 (steps ~ tol^(-1/n), n about 43 from 2,800 at 1e-30 against
3,120 at 1e-32 and 2,431 stored), and the stored plan's own |F| is 5.5e-22 at W49. The 1e-30 valley is 400 times closer, so about 1e-24 at W49 and
about 1e-23 at W51/W52 with the 3.7x per point trend. That is above t5's 1e-27 to 1e-24; the outer segments carry 1.5e-27 only (t5's diagnosis), so they do
not add. Start |F|: the old state is solved on the stored valley, so on the 1e-30 valley its |F| is the difference of the two plans' errors, about the stored plan's own error (the point check's own |F| at W51/W52, forecast 4.2e-21 and 1.5e-20 in h22/forecast.md) minus 1/400 of it. First version of this row said 1e-22 and contradicted that reasoning; corrected at 16:31 before any run.

## Update 17:18 UTC, before the launch, after W51/W52 ended and their point check ran (the check's own |F| is the stored plan's error at the new state)

The point check (planchk/point_check_W51_W52.out): own |F| W51 2.285e-21, W52 4.960e-20 (the second above the 1e-20 gate; lane_stop.txt was rewritten by the check). The rows above
that used my earlier guesses for these two numbers are replaced:

| Row | W51r | W52r |
|---|---|---|
| start \|F\| (state 0), the old state on the new valley, about the check's own \|F\| | 2e-21 (3e-22 to 1e-20) | 4e-20 (5e-21 to 3e-19) |
| Newton calls | 1 (P 0.8) | 1 (P 0.6) |
| own \|F\| of the new state at tol 1e-32 (1/400 of the check's own \|F\| above) | 6e-24 (1e-25 to 1e-22) | 1.2e-22 (3e-24 to 3e-21) |
| own \|F\| <= 1e-20 (bar d) | P 0.95 | P 0.9 |
| all four bars pass on both | P 0.75 | |

Other rows unchanged. The valley forecast (2,800 and 2,810) came from t5's 1e-30 count (2,735 at W49), whose layout I have not checked against the pilot's: the pilot's 1e-32
replan gave 3,120 at W49 while the check's own plan at 1e-32 lists 2,735 for the same state, and the start |F| of the two agree to 3 digits (5.54e-22, 5.536e-22). So the
"valley at 1e-30" row has a basis I could not reconcile; its range is wide for that reason (2,700 to 2,920 may be too narrow; 2,500 to 3,100 is what I would now say).
