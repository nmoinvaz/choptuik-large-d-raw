# I1326-s10-win2: solutions 10 and 11 of the center series, walk, M and J steps, nodes (#1326)

Machine: win2 (desktop-pc, Core Ultra 7 265K). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-s10 of choptuik-large-d, `solver/inner_conv/ladder_ten.py` over `ladder_newton_n.cpp`, built
in fixed point (FL 5, IL 3) at first and then as double-doubles (-DDDNUM, ae7351cab of wip/i1326-lowd-speed). Each
state's `.log` names the build that made it. Numerical evidence.

- `start/`: the D = infinity states of solutions 10 and 11 that the runs start from.
- `controls/`: the D = infinity re-solves with each word layout and compiler. `ddcheck/`, `ddcheck.py`: the
  double-double build against a stored fixed-point solve.
- `walk10/`, `walk10b/`, `walk11/`, `walk11b/`: the walks down from D = infinity (states `.txt`, solver logs,
  `walk.csv`). `walk10/jshort/` holds states whose J was too small; `*.rejected` are steps the walk refused.
  `walk11c/`: solves at M 41 where the walk of 11 at M 25 is coarse.
- `precision*/`: M and J steps (`precision.csv`, states, logs). `jtest10/`, `achain10*/`: the J and map-parameter trials.
- `nodes10/`, `nodes11/`: the node and held-out solves (states at the last M and J, all logs).
- `logs/`: the drivers' logs. `check10.log` and `check11.log` hold each table's check and its three mutations,
  `residual*.log` the residual of each final state in conv_v.py's equations.
- `forecast.md`: each long run's forecast and score. The other scripts are helpers.
