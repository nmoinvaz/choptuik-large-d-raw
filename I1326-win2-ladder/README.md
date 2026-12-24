# I1326-win2-ladder: echoing solutions near D 46, and the M 48 grid tests of the fifth, sixth and seventh (#1326)

Machine: win2

https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-ladder8 of the code repository, hp/ladder_8up_*.py. The paths of pairs_*.csv and resid.csv are
relative to this folder, so it is the STATES argument of ladder_8up_pairs.py, ladder_8up_resid.py and ladder_8up_table.py
(STATES/final).

- grid/: states on M 32, 48 and 64, and the two roots of the near double root (root_7_p, root_7_m).
- restart/, checks/, states/: states restarted after the fix of ladder_reduce.py (ef3fef6e) and their sources.
- final/: the states of hp/data/ladder_8up.csv.
- logs/, run/: each run's output and command line. forecast.md has the forecasts written before the runs, and their scores.
- *.py: one-off diagnostics of the task. They read paths under D:/choptuik-ladder8-out.
