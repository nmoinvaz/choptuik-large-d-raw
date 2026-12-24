# #89 forecast, written 2026-12-24 22:11 before any run

My program at one e (width 0, no disc, one node), rho 41/1024 (the first program's), J 72, M 51, Jw 160,
L 151, ratio 11/10, centre JC 80, MC 61.

| D | Z | r_min | r_max | Delta radius | stored Delta |
|---|---|---|---|---|---|
| 100000 | 0.60-0.68 | 1e-14 to 3e-13 | 3e-11 to 3e-10 | 5e-15 to 1e-13 | inside |
| 10000 | 0.60-0.68 | 1e-14 to 3e-13 | 3e-11 to 3e-10 | 5e-15 to 1e-13 | inside |
| 1000 | 0.62-0.70 | 1e-14 to 3e-13 | 2e-11 to 2e-10 | 5e-15 to 1e-13 | inside |
| 300 | 0.70-0.80 | 2e-14 to 1e-12 | 5e-12 to 5e-11 | 1e-14 to 5e-13 | inside |

All four close. Times on this machine: a centre 2-4 min, an interval 3-6 min, a run of nk_point.py
12-40 min each (two at a time).

Join: my solution inside the first program's ball at all four D. The other direction (theirs inside my
r_max) may fail at D = 10000, where their radius 1.6e-10 can exceed my r_max; one direction is enough to
show the two are one solution.
Controls: stored Delta + 10 radii outside; a centre at e(1+1e-6) fails both directions at all four D.

## Score

Sources: logs/box_D.log, centre_D.log, nkp_D.log, point_*.log.

| claim | result | verdict |
|---|---|---|
| Z 0.60-0.68 at 100000 and 10000 | 0.507, 0.515 | wrong, lower |
| Z 0.62-0.70 at 1000 | 0.591 | wrong, lower |
| Z 0.70-0.80 at 300 | 0.814 | wrong, just above |
| r_min | 8.7e-14 to 4.1e-13 | right |
| r_max at 100000 and 10000, at most 3e-10 | 3.8e-10, 3.5e-10 | wrong, higher |
| r_max at 1000, 300 | 1.5e-10, 1.5e-11 | right |
| Delta radius | 3.7e-14 to 1.8e-13 | right |
| stored Delta inside, all four close | yes | right |
| centre 2-4 min | 121 to 232 s | right |
| interval 3-6 min | 409 to 504 s (nk_point.py ran at the same time for part) | wrong, longer |
| nk_point.py 12-40 min | 294 to 1372 s | wrong for three, shorter |
| mine inside theirs at all four | yes | right |
| theirs inside mine may fail at 10000 | holds at 10000; fails at 300 | wrong dimension |
| both controls fail | yes, at all four D | right |
