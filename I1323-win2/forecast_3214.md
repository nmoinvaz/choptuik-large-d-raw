# Two reruns at D 3214 (#1323), forecast written 2026-12-22 07:28 UTC, before either ran

The readings at D 3214, 4628 and 10000 miss the polynomial through the 15 other-day readings by 1.0e-24, 5.6e-24 and 1.6e-22, against about 1e-27 among those 15,
and their zero_off (det M's zero at the exact rate 0) is 6e-17, 5e-17 and 2.5e-14 against 1e-20 or less. The states are not worse converged (|F| 1e-30 at D 3214).
The polynomial (limit 2) gives lam(3214) = 2.000940784207298368242986356479. The reading was 2.00094078420729836824298533196.

| run | one change | if this is the cause | if not |
|---|---|---|---|
| R1 | --kfreeze=19 in place of 23 | rounding along near-null directions of the high harmonics: zero_off falls by 1000 or more, lam moves by about +1.0e-24 | both stay |
| R2 | --dkt=8 (Taylor order 44 in place of 36) | truncation of the segments' series: the same two signs | both stay |

My bet: R1, 70%. A shift of lam below 2e-25 with zero_off above 1e-17 in both runs refutes both readings.
