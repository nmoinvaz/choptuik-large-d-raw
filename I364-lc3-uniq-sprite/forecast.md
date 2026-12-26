# forecast (written 2026-12-26 16:21)
- lip 15 (closure + 40x40 secants): 10-15 min on one core; theta 0.670 (Perron 0.637).
- lip 20: 10 min; theta 0.1945.
- Result of the work: the code's n_0 evaluation is already n-uniform except for scalars from kernel_lc/GeoLC; those fall (or rise) in the right direction, so M_n <= M_15 entrywise with c = 0 and no failure in [e^100, inf).
- 16:34: intervals run in 3 processes (groups 1,2,3,8 / 4,5 / 6,7), forecast 15-20 min, every group theta < 1 with theta falling from 0.68 at 15 (group 0 gave 0.6762, closure 0.9934).
