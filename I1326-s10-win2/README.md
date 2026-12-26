# I1326-s10-win2: solutions 10 and 11 of the center series, walk, M and J steps, nodes (#1326)

Machine: win2 (desktop-pc, Core Ultra 7 265K). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-s10 of choptuik-large-d, `solver/inner_conv/ladder_ten.py` over `ladder_newton_n.cpp`.

- `start/`: the D = infinity states of solutions 10 and 11 that the runs start from.
- `controls/`: the D = infinity re-solves with each word layout and compiler, and their logs.
- `walk10/`, `walk11/`: the walks down from D = infinity (states `.txt`, solver logs, `walk.csv`).
- `precision10/`, `precision11/`: the M and J steps (`precision.csv`, logs).
- `nodes10/`, `nodes11/`: the node and held-out solves (states of the last M and J, all logs).
