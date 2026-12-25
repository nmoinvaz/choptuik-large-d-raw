# I1326-1326serchk: states, Newton steps and logs of the second program for the center-series solver

Machine: macbook-air-m3. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The program is `solver/inner_conv/series_state_check.py` on branch `wip/i1326-series-check`; its docstring has the
commands.

- `lad/`: states from `ladder_newton` of commit 47ee44188, files `n<solution>_M<harmonics>.txt` (`_J30`: 30 more powers).
- `nk/`: Newton steps of the second program (JSON and log), at D = ∞ and at D = 4000, 2000 and 1000.
- `logs/`: controls, table runs and driver logs. Files with `.old` or `.6to9` are superseded tables.
- `run/`: the shell drivers as run; their paths are those of the machine.
- `forecast.md`: forecasts and their scores.
