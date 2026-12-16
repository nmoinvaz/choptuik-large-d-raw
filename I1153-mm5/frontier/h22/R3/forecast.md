# R3 forecast (mm5, written 2026-12-16 12:57 UTC, before W49/W50 end and before any replan starts)

Basis: t5's m404 numbers (stored plan 5,691 steps, valley 2,431; tol 1e-32 plan 4,550, valley 3,026, W48), the walk's own-plan |F| trend
(W48 1.1e-22), pilot.py's loop (chords start only after a Newton call taken whole, and a run ends before a Newton call if |F| < tol),
and W37-W48's chord counts (11-17 chords after the third call) and call times (2,157-2,266 s).

| Row | W49r | W50r |
|---|---|---|
| "replan at the state" valley steps | 3,040 (3,000 to 3,100) | same |
| "every segment replanned" total | 4,570 (4,500 to 4,650) | same |
| replan time (the line's seconds) | 90 s (40 to 200) | same |
| start \|F\| on the new plan | equals the point check's own \|F\| of W49 to a factor 1.5 (P 0.8); about 4e-22 (4e-23 to 1e-20) | about 7e-22 (5e-23 to 3e-20) |
| Newton calls | 1 (P 0.75), 2 (0.2), 3 (0.05) | same |
| call 1 seconds | 1,950 s (1,700 to 2,300): time in proportion to steps -20%, valley at 3x a plain step +0.5%; I take -8% | same |
| chords after call 1 | 0 to 6 (0 with P 0.5) | same |
| final \|F\| | 1.5e-27 (2e-28 to 1e-26); at most 1e-26 with P 0.92 | same |
| wall | 2,200 s (1,800 to 2,700) | same |
| \|dDelta\| vs stored (Delta_str) | 1e-20 (1e-24 to 1e-17); at most 1e-20 with P 0.5 | same |
| replan_check.py exit 0 | P 0.95 | P 0.95 |
| replan_delta_check.py exit 0 | P 0.5 (follows dDelta) | P 0.5 |
| rii own = stored = final \|F\| to four digits | P 0.75 | P 0.75 |
| rii own \|F\| at most 1e-20 | P 0.97 | P 0.97 |

Where I differ from t5's forecast (|dDelta| below 1e-24): the stored valley plan is 20% short, and its discretization error is the
own |F| of 1e-22. Delta follows that through J^-1, whose gain I do not know. 1e-22 times a gain between 1 and 1e5 gives 1e-22 to 1e-17.
If |dDelta| is above 1e-20, bar c fails and the lanes stay stopped: I report, I do not loosen the bar.

## R3 scored, 15:12 UTC (forecast above written 12:57, before any replan started; the pilots ran 14:33:01 to 15:06:45 and 15:06:40)

| Row | forecast | W49r | W50r |
|---|---|---|---|
| valley steps | 3,040 (3,000 to 3,100) | 3,120 MISS (20 over) | 3,107 MISS (7 over) |
| total steps | 4,570 (4,500 to 4,650) | 4,671 MISS (21 over) | 4,633 hit |
| replan time | 90 s (40 to 200) | 16 s MISS (under) | 16 s MISS |
| start \|F\| | the point check's own \|F\| within 1.5x (P 0.8) | 5.54e-22 vs 5.536e-22 hit | 1.15e-21 vs 1.152e-21 hit |
| Newton calls | 1 (P 0.75) | 1 hit | 1 hit |
| call 1 | 1,950 s (1,700 to 2,300) | 1,958 s hit | 1,952 s hit |
| chords after call 1 | 0 to 6 (0 with P 0.5) | 0 hit | 0 hit |
| final \|F\| | 1.5e-27 (2e-28 to 1e-26), at most 1e-26 P 0.92 | 2.19e-27 hit | 2.17e-27 hit |
| wall | 2,200 s (1,800 to 2,700) | 2,024 s hit | 2,020 s hit |
| \|dDelta\| vs stored | 1e-20 (1e-24 to 1e-17), at most 1e-20 P 0.5 | 9.395e-23 inside the range, 100x under my point | 7.500e-23, same |
| replan_check.py exit 0 | P 0.95 | rc 0 hit | rc 0 hit |
| replan_delta_check.py exit 0 | P 0.5 | rc 0 hit | rc 0 hit |
| rii own = stored = final \|F\| to four digits | P 0.75 | MISS: own 1.082e-17, stored 2.187e-27 | MISS: own 6.991e-18, stored 2.166e-27 |
| rii own \|F\| at most 1e-20 | P 0.97 | MISS: 1.082e-17 | MISS: 6.991e-18 |

t5's forecast (m404): start |F| 1e-23 to 1e-21 hit (5.54e-22, 1.15e-21); one Newton call then chords: one call, no chords; calls -20% to 0% against W47/W48's 2,157 to 2,249 s: 1,958 and 1,952 s is -11% (hit); |dDelta| below 1e-24: MISS (9.4e-23, 7.5e-23, 94x and 75x above).
The replan needs 1 Newton call of 1,952 to 1,958 s and no chords: wall 2,020 to 2,024 s against 6,904 to 6,989 s of a point on the stored plan (3.4x shorter).
Bar d is a miss of a P 0.97 event, and the two misses are one event: both new states fail on the check's own plan by the same 1e4 to 1e5. My forecast had no row for that.
