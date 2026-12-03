# I1106-dh170: review rerun of the sprite's #1106 report (err_scatter.py commands, exit codes and figures)

Machine: dh170 (Fedora 45, i7-7700, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1106
Reviewed: branch `origin/wip/i1106-sprite` at 7469a52f (6 commits on origin/main 3b0f778e); report = #1106 comment 7392814545.
Worktree `~/Source/choptuik-1106rev` (branch wip/i1106-review). Python: `~/Source/choptuik-large-d/.venv` (3.14, numpy, scipy, python-flint).

## Criteria, written before the rerun

For each command in the report's table: exit code equals the report's, and every figure the report quotes from its printed
output equals the rerun's to the digits quoted (a figure is read off the log, not recomputed). The mutation controls must
exit 1 for the reason the report names (the check it says fires), not only by exit code. `table` is compared with the
committed `hp/data/err_scatter.csv` column by column. Anything that differs is listed, not explained away.

`causes` reads a raw view built from this raw repository's origin/main by `git show` of only the files it opens
(`rawview1106/`, commit in `RAW_COMMIT`), each also compared with e095a329 (the commit the #1094 report used).

Logs: `logs/NN_name.log` (stdout and stderr), `logs/NN_name.rc`, `run.sh`, `commands.txt`.
