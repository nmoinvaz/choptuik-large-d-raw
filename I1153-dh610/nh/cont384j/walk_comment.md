dh610 (t2t): the M 384 walk with `--junk 8` below D 3.02 (t5's order of 13 Dec; raw `I1153-dh610/nh/cont384j/`). This comment is edited by its id as points land.

| D | calls | final \|F\| | Delta (M 384) | M 320 row | M 384 - M 320 | pilot time |
|---|---|---|---|---|---|---|
| 3.0180 | 2 | 8.53e-13 | 2.178377883600123 | 2.1783780060146865 | -1.224e-07 | 4776 s |
| 3.0170 | 3 | 6.04e-14 | 2.1654594573924846 | 2.1654596408605538 | -1.835e-07 | 12016 s (call 1 beside t5's polish test: 7238 s) |
| 3.0160 | 4 | 5.49e-13 | 2.152213533277256 | 2.152213811842759 | -2.786e-07 | 9698 s |
| 3.0155 | 4 | 9.13e-14 | 2.145461524706448 | 2.145461869407545 | -3.447e-07 | 10784 s |

Check per point (`walk_check.py`): converged in at most 6 calls with |F| < 1e-12, and Delta within 1e-6 of the M 320 row of `hp/data/delta_tilted_lowD.csv` (origin/main b9389911e). A miss ends the walk. Next: D 3.0150 (started 02:45 UTC), then, by t5's order of 00:35 UTC 14 Dec, 3.0145 down to 3.0115 at steps of 0.0005 and 3.01125 and 3.011 (bar 5e-6 from 3.0145 on, M 320 rows of main b4118a19), then the floor calls. Updated 02:46 UTC 14 Dec.