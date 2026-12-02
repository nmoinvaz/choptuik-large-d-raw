# I300-dh370: the M = 5 boxes built with --mutate=w0 and --mutate=chart, for the midpoint D2 criterion of certify_M2.py d2check

Machine: dh370 (Fedora Linux, i7-8700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/300

Runner t5r, worktree choptuik-oldtasks (branch wip/old-tasks from main 8d1ab79c), python-flint 0.9.0, FLINT 3.6.0.
Boxes: `certify_M2.py box 5 --chart=data/A_M2_chart_M5.json --h=1e-10 --w=1e-18,1e-19 --mutate=w0|chart`.

Both boxes ran to the end (2118, 863, 101 steps; 5.1e3 s and 5.3e3 s at nice 10 beside other jobs, exit 0): w0 at 14:33 and
chart at 14:30 local (22:33 and 22:30 UTC), 2026-12-02. Files: `A_M2_box_M5_1e-10_mut_<m>.json` (the box), `.log` (the run's
progress lines), `.json.ckpt.done` (its last checkpoint), `stdout_<m>.txt`.

Checks (from solver/proof/ of the worktree, commands in the issue's comment; logs in solver/proof/logs/ of the repository):

| mutation | Krawczyk test | d2check containment | d2check midpoint | review_M2_d2mid.py |
|---|---|---|---|---|
| w0 | passes, margins +0.939 +0.957 +0.645 +0.645 +0.719 +0.715 | passes, 0.152 | fails, 2.38e4 (exit 1) | 2.380e4 |
| chart | passes, margins +0.874 +0.882 +0.417 +0.463 +0.535 +0.584 | passes, 0.191 | fails, 2.49e4 (exit 1) | 2.486e4 |
- graph: d2_midpoint_range.svg, drawn by solver/proof/graph_d2_range.py (choptuik-large-d f4fdec6d)
