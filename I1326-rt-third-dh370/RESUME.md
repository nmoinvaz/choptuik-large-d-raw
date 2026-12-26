# RESUME (dh370, 2026-12-26 06:11 UTC)
Task: solution 3 down to D 3 with rtshoot (#1326, #1328). Cap 13:54 UTC 2026-12-26.
Worktree /home/nathan/Source/choptuik-1326rt3, branch wip/i1326-rt-third (tip: git log -1), pushed with -f to origin wip/i1326-rt-third.
Python /home/nathan/Source/venv-1326k/bin/python; rtshoot ~/Source/out-1326rt3/rtshoot-default (sizes 32-96), ~/Source/out-1326rt3/target-large/release/rtshoot (128-256).
Start states: t5 solves D 10 (r32_10.rts), 12.5263, 12, 11.4, 10.7, 9.4 on mm5 from ~/Source/out-rt3start/p32_D.rts; walk runs on mm5 (75 s a step there, 1051 s on dh370).
The recipe: newton START OUT --kc=400 --ks=1100 --iter=5 --cut=1e-6,1e-8,1e-10,1e-12,1e-15 (no --weak; walk: --weak=120 --cut=1e-10,1e-12,1e-15 --order=6).
My conversions (M 128 series_to_grid -> A128_D.npz -> q96_D.rts, q32_D.rts; p96_D.rts with --cut=13) are in out-1326rt3/low; |F| after map 2.5e-9 (12.5263) to 8.5e-7 (9.4).
My part now: follow the walk's points (walk.csv from mm5), run rt_walk_compare.py on it, write points_rt_third.csv with its maker script and --mutate, notes/THIRD_SOLUTION_RT.md, raw folder I1326-rt-third-dh370, REPORT.md (draft in out-1326rt3/REPORT.md), REPORT_1326rt3.md last.
No solve of mine is running. No other process of mine runs.

## Closed 2026-12-26 (t5 took over the walk compare)
Branch tip: git -C /home/nathan/Source/choptuik-1326rt3 log -1 (wip/i1326-rt-third). No solved state of mine exists: the first solves were made on mm5 by t5.
Raw folder I1326-rt-third-dh370 holds this directory's logs, scripts, maps (low/), early starts (s3st/, work2/) and failed controls (ctl/).
