# I361-modes345-surface: modes of echoing solutions 1 to 3 at D = infinity; no centers for solutions 4 and 5

Machine surface-laptop-4 (Windows 11). https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: branch wip/i361-modes-s345 of choptuik-large-d. Start with REPORT.md.

- center/sN.json: the center of solution N that `mode_second.py` reads.
- res/sN_Jj_Mm/: `spectrum` results; res/s3_mut/, res/s3_plant/: the controls. `modes_all_csv.py` takes this folder.
- states/: conv_v.py states (.npz), the walks' and ladders' tables, and the center rows from the D 250 full states.
- logs/: one log a run, the failed center runs of solutions 4 and 5 among them.
- pilot/: runs with FFT products, and the plant that moved an eigenvalue from left of the line.
- scripts/: the job runner, the job files and scratch diagnostics (paths are this machine's).
- runs.tsv: name, start UTC, wall seconds, peak GB, exit code, command.
