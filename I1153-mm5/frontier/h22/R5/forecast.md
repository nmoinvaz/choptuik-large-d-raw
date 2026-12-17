# R5 forecast, 2026-12-17 10:24 UTC (written before any R5 run; W66 is in call 1, its own-plan |F| and plan steps are not yet known)

Basis: R4 (h22/R4/forecast.md scored): the valley replan at tol_step 1e-30 at W51/W52 gave exactly the point check's own-plan step count (2,771 and 2,839), the start |F| equal
to the check's own |F| to three digits (2.28e-21, 4.96e-20), |dDelta|/own |F| of 1.5e-3 and 1.6e-3 (3.428e-24 and 7.961e-23), 1 Newton call and no chords, own = stored = final |F|.
Call cost model of R4's forecast: call = 0.3312 s x (3,260 + 1.40 x valley); at W65's 2,771 it gives 2,364 s, and W62 to W65's calls took 2,870 s (+21%, two lanes side by side, plus the
foreign venv-weil load of about 4 processes). R5 runs one pilot at a time.

| Row | W65r (point 66) | W66r (point 67) |
|---|---|---|
| "replan at the state" valley | 2,771 -> 4,052 (P 0.8 exactly the check's own plan; range 4,000 to 4,110) | 2,839 -> 4,200 (4,100 to 4,330; set by W66's own plan, read after its point check) |
| total = 3,260 + valley (P 0.95 identity) | 7,312 | 7,460 (7,360 to 7,590) |
| replan time | 22 s (15 to 40) | 22 s |
| start \|F\| (state 0) | 8.62e-20 (P 0.8 within 5% of the check's own \|F\|; 5e-20 to 2e-19) | 5e-18 (1e-18 to 5e-17), = W66's own-plan \|F\| to 3 digits (P 0.75) |
| Newton calls | 1 (P 0.8) | 1 (P 0.7), else 2 |
| chords | 0 (P 0.65) | 0 (P 0.55) |
| call 1 | 3,250 s (2,850 to 3,800) | 3,350 s (2,900 to 3,900), with W65r's bars running beside it |
| final \|F\| | 1e-27 (1e-28 to 1e-26); P(<= 1e-26) 0.9 | same |
| wall | 3,350 s (2,950 to 3,900) | 3,450 s (3,000 to 4,000) |
| start to end | W66 end ~11:13; W65r starts ~11:16, ends 12:12 (12:00 to 12:40) | starts ~12:16, ends 13:14 (13:00 to 13:50) |
| Delta_replanned - Delta_kept | 1.4e-22 (2e-23 to 1e-21), 1.6e-3 x start \|F\|, sign not forecast | 8e-21 (1e-21 to 1e-19) |
| \|dDelta\| <= 1e-20 (bar c) | P 0.97 | P 0.55 |
| \|dDelta\| far below the walk check's 5e-11 | P 0.99 (about 5 orders) | P 0.99 (about 2 to 4 orders) |
| replan_check rc 0 (bar b) | P 0.95 | P 0.95 |
| point check stored \|F\| ratio <= 1.05 | P 0.9 | P 0.9 |
| own \|F\| after the re-solve | 1e-27 (1e-28 to 1e-26) = stored = final to 4 digits (P 0.7) | same (P 0.6) |
| own \|F\| <= 1e-20 (bar d) | P 0.93 | P 0.85 |
| walk check (bar e): yes, d6 within 1e-19 of the kept run's | P 0.95; kept d6 +1.645e-11 | P 0.95; kept d6 not yet known |
| all of a to e pass | P 0.8 | P 0.5 (bar c is borderline) |

What I expect Delta to do: the replan changes the discretization of the valley only, by far less than the M error (1e-10); the shift is the stored plan's own error times the
Newton gain seen at R4, so about 1e-22 at W65 and 1e-20 at W66, 5 to 9 orders below the walk check's bar; d6 moves by that much.

Tools (sha256 16): 39a2fedccccee5d0 pjo_d.sh, 7fd3df459ca7e9dc replan_check.py, 80a6e12685558389 replan_delta_check.py, 007d9c80f044af59 chk_rp_c.py, e8e3eb3ea501148e launch_r5.sh, d13f3561c250de9f bars_r5.sh.

## Update 10:50:19 UTC, before any R5 run (W66's call 1 ended 10:50:02; W66 is in its chords)

W66's call 1 took 1,784 s (10:20:18 to 10:50:02) with one pilot running (lane B stopped at 10:16), against W62 to W65's 2,870 s with two side by side. The call rows above used the 2,870 s
basis and are replaced; the other rows stand. The old rows (3,250 s, 3,350 s, ends 12:12 and 13:14) stay in the table and are scored as written.
Scaling W66's call by the cost model (0.3312 x (3,260 + 1.40 x valley); 7,234 at 2,839, 8,933 at 4,052, 9,140 at 4,200): W65r 2,200 s, W66r 2,250 s.

| Row | W65r | W66r |
|---|---|---|
| call 1 (update) | 2,200 s (1,950 to 2,700) | 2,250 s (2,000 to 2,800), with W65r's bars beside it |
| wall (update) | 2,300 s (2,050 to 2,800) | 2,350 s (2,100 to 2,900) |
| end (update; W66 ends ~10:56, W65r starts ~10:58) | 11:37 (11:25 to 12:05) | 12:19 (12:05 to 12:50) |

## Update 10:59:43 UTC for W66r, before its launch (W66's kept run ended 10:55:00; point check W66 ran 10:57 to 10:59 beside W65r's first minutes, 4 threads, nice 10)

Read, no longer forecast: W66's own plan has 4,236 steps (the "replan at the state" row 4,200: in its range 4,100 to 4,330), and its own-plan |F| is 2.862e-19 (point_check.sh W66; forecast 5e-18, 1e-18 to 5e-17: MISS, 17x low;
the column rose 3.3x from W65's 8.621e-20, not 20x to 80x). The kept W66's walk check: yes, d6 -2.456e-11 (bar 5e-11), wall 2,117 s (forecast 3,200 s, 3,000 to 3,700: MISS, one pilot ran), end 10:55:00 (forecast 11:13, 11:05 to 11:35: MISS).
W65r, read at 10:56 before this section: "replan at the state" 2,771 -> 4,052 (24 s), state 0 |F| 8.62e-20 (the forecast rows hit).
W66r rows replaced by the above (the earlier rows stay in the table and are scored as written):

| Row | W66r |
|---|---|
| valley (known from the point check) | 2,839 -> 4,236 (P 0.9 the pilot's replan gives 4,236, range 4,200 to 4,270) |
| total | 7,496 = 3,260 + valley |
| start \|F\| | 2.862e-19 (P 0.8 within 5%) |
| Newton calls, chords | 1 call (P 0.8), 0 chords (P 0.65) |
| Delta_replanned - Delta_kept | 4.6e-22 (8e-23 to 3e-21), 1.6e-3 x start \|F\| |
| \|dDelta\| <= 1e-20 (bar c) | P 0.97 |
| all of a to e pass | P 0.75 |

## W65r scored (11:36:29 UTC; W66r started 11:34:21, its call 1 began 11:35:41)

W65r: pilot 76721, 10:55:09 to 11:34:12, rc 0. Rows are scored against the table of 10:24 and its update of 10:50 (a row with two forecasts has two verdicts).

| Row | Forecast | Read | Verdict |
|---|---|---|---|
| valley steps | 2,771 -> 4,052 (4,000 to 4,110) | 2,771 -> 4,052, own plan 4,052 | HIT, exact |
| total steps | 7,312 | json seg_steps 7,312 (6,031 before) | HIT |
| replan time | 22 s | 24 s | HIT |
| start \|F\| | 8.62e-20 | 8.62e-20 | HIT |
| Newton calls, chords | 1, 0 | 1, 0 (steps_taken 1, chord_rows 0) | HIT |
| call 1 | 3,250 s (2,850 to 3,800), update 2,200 s (1,950 to 2,700) | 2,244 s (10:56:26 to 11:33:50), one pilot, the load of W66's point check over its first 3 min | first MISS (low), update HIT |
| wall | 3,350 s, update 2,300 s (2,050 to 2,800) | 2,343 s | first MISS, update HIT |
| end time | update 11:37 (11:25 to 12:05) | 11:34:12 | HIT (first forecast of the end at 12:12: MISS) |
| final \|F\| | 1e-27 (no range) | 1.38e-28 | within a decade; no range was given |
| Delta_r - Delta_kept | 1.4e-22 (2e-23 to 1e-21) | 6.057e-23 (7.0e-4 x start \|F\|; R4 1.5e-3) | HIT |
| bar c (<= 1e-20) | P 0.97 | pass, control (neighbour) 5.169e-4 fails as it must | HIT |
| own \|F\| after the re-solve | 1e-27 = stored = final (P 0.7) | own 3.410e-28, stored 1.380e-28, final 1.380e-28; all three equal at the level, own/stored 2.5 | HIT on the level, not equal to 3 digits as in R4 |
| gate 1e-20 | pass | 3.41e-28 | HIT |
| walk check | within the bar | d6 +1.645e-11 (as the kept run: the replan moves Delta by 6e-23) | HIT |
| all of a to e pass | P 0.8 | yes | HIT |

Disclosure: bars b, c, e (6 s) and the point check of W65r (2 min, 4 threads, nice 10) ran at 11:34:27 to 11:36:08, during W66r's replan (11:34:23 to 11:35:41) and the first 27 s of its call 1; its call seconds may carry that.
W66r rows (valley 4,236, start |F| 2.86e-19, 25 s) already match the update of 10:59.

## W66r scored (12:16:07 UTC)

W66r: pilot 77634, 11:34:21 to 12:14:04, rc 0. Rows are scored against the table of 10:24 and the updates of 10:50 and 10:59.

| Row | Forecast | Read | Verdict |
|---|---|---|---|
| valley steps | 2,839 -> 4,236 (4,200 to 4,270; 10:59) | 2,839 -> 4,236, own plan 4,236 | HIT, exact (the 10:24 row 4,200, range 4,100 to 4,330: HIT) |
| total steps | 7,496 | json seg_steps 7,496 (6,099 before) | HIT |
| replan time | 22 s | 25 s | HIT |
| start \|F\| | 2.862e-19 (within 5%) | 2.86e-19 | HIT (10:24 row 5e-18: MISS, 17x high) |
| Newton calls, chords | 1 (P 0.8), 0 (P 0.65) | 1, 0 | HIT |
| call 1 | 3,350 s (10:24), update 2,250 s (2,000 to 2,800) | 2,280 s (11:35:41 to 12:13:41) | first MISS, update HIT |
| wall | 3,450 s (10:24), update 2,350 s (2,100 to 2,900) | 2,383 s | first MISS, update HIT |
| end time | update 12:19 (12:05 to 12:50) | 12:14:04 | HIT (first forecast, 13:14: MISS) |
| final \|F\| | 1e-27 (no range) | 2.74e-28 | within a decade; no range was given |
| Delta_r - Delta_kept | 4.6e-22 (8e-23 to 3e-21) | -7.775e-22 (2.7e-3 x start \|F\|; W65r 7.0e-4, R4 1.5e-3) | HIT (the 10:24 row 8e-21, 1e-21 to 1e-19: MISS, 10x low) |
| bar c (<= 1e-20) | P 0.97 (10:59) | pass; neighbour control 5.169e-4 fails as it must | HIT |
| own \|F\| after the re-solve | 1e-27 = stored = final (P 0.6) | own 1.651e-27, stored = final 2.745e-28 (own/stored 6.0) | HIT on the level, not equal to 3 digits as in R4; W65r had 2.5 |
| gate 1e-20 | pass | 1.651e-27 | HIT |
| walk check | within the bar | d6 -2.456e-11, as the kept W66 (the replan moves Delta by 8e-22) | HIT |
| all of a to e pass | P 0.75 (10:59), P 0.5 (10:24) | yes | HIT |

Net of R5: the own-plan |F| of both points went from 8.6e-20 and 2.9e-19 (kept plan) to 3.4e-28 and 1.7e-27 (own plan), and the Delta shift is 6e-23 and 8e-22, 8 and 7 orders below the walk check's 5e-11. The walk check's d6 is the same in kept and replanned runs to 4 digits, so the growth of d6 in W59 to W66 is not the valley plan's lag.
Extrapolation, not a check: d6 grew x1.52 and x1.49 over the last two points (1.08e-11, 1.645e-11, 2.456e-11 in magnitude, alternating sign); the same ratio gives about 3.7e-11 at point 68 and 5.5e-11 at point 69, past the bar 5e-11.
Disclosure: W66r ran with W65r's bars b, c, e and point check over its first 106 s (see the W65r section); no other job of mine ran beside it. W66r's point check ran alone (12:14 to 12:15).
