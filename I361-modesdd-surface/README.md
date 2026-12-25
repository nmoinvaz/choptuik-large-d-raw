# I361-modesdd-surface: modes of echoing solution 3 at D = infinity in double-double; solution 4's center; solution 5's divergence

Machine surface-laptop-4 (Windows 11). https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch wip/i361-modes-dd of choptuik-large-d (`mode_second.py --prec=dd`, `mode_dd.py`, `nk_point.py --fresh --damp --tj --trace`).

- center/: solution centers (s1 to s4), the starts, and solution 5's conv.py states at 25 and 33 harmonics.
- res/sN_Jj_Mm/: `spectrum` results; res/s1_mut/, res/s1_plant/: the controls; res/check_s4/: solution 4's center check.
- logs/: one log a run. first/: superseded runs.
- scripts/: the job runner, the job files and the diagnostics of solution 5 (paths are this machine's).
- cost.py, cost.log: the double-double solve's time and memory. forecast.md: forecasts and their scores.
- runs.tsv: name, start UTC, wall seconds, peak GB, exit code, command.
