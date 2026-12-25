# I361-modesdd-surface: modes of echoing solution 3 at D = infinity in double-double; solution 4's center; solution 5's divergence

Machine surface-laptop-4 (Windows 11). https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch wip/i361-modes-dd of choptuik-large-d (`mode_second.py --prec=dd`, `mode_dd.py`, `nk_point.py --fresh --damp --tj --trace`). Start with REPORT.md.

- center/: centers of solutions 1 to 4, the starts, solution 5's conv.py states at 25 and 33 harmonics, and the unconverged state its damped run saved.
- res/sN_Jj_Mm/: `spectrum` results. Every double-double result here is on the walk with 48 pieces a side (runs from 2026-12-25 03:34 UTC).
- res/s1_mut/, res/s1_plant/, res/s1_full/, res/s3_mut/: the controls. res/s3_entries/: the entries alone rounded to float64.
- res/check_s4/: solution 4's center check. res/diag_s3_J40_M21/: a block too small to hold 0, 1, 2.
- logs/: one log a run. first/: runs superseded while the code was written.
- oldwalk/: results and logs of the walk with 4 pieces a side, which read 4 where the block of solution 4 has 16.
- scripts/: the job runner, the job files and the diagnostics of solutions 4 and 5 (paths are this machine's).
- cost.py, cost.log: the double-double solve's time and memory. forecast.md: forecasts and their scores.
- runs.tsv: name, start UTC, wall seconds, peak GB, exit code, command.
