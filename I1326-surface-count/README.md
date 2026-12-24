# I1326-surface-count: winding counts of the selection rule at D = infinity, gap_count.py's areas 5 and 10 (#1326)

Machine: surface-laptop-4 (i7-1185G7, Windows 11), 6 processes, below-normal priority.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d, branch wip/i1326-highcount (gap_count.py, third_zero.py). Driver: run.py PHASE.

    count/gap5    area 5, radius 0.12          count/gap10     area 10, radius 0.15
    count/known   the known-answer box         count/pilot     8 pilot points started too far away, not used
    count/radius12, radius15, radius10         area 10's rows w = 1.0 and 1.1 at three radii (radius.py)
    logs/         each command, its exit code (logs/steps.log) and output
    count/gap10/zero_a, zero_a12, zero_b, zero_b12   the two located zeros and their repeats
    count/gap10/edge.jsonl   points added on cell edges (resolve10.py, edge10.py, cand10.py)
    count/gapN/noise         192-bit re-tunes (gap_count.py noise)

g_grid.jsonl names each record with a backslash before the file name: on macOS or Linux, replace \\ with / first.
