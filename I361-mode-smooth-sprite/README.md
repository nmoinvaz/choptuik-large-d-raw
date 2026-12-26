# I361-mode-smooth-sprite: the states and the log behind proof/A_all_modes_smooth.md

Machine: choptuik-sprite2, 2026-12-26. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `states/`: the solution at D = infinity and at D = 200, 1000, 2002 and 10000 (17 harmonics, 46 powers) from solver/inner_conv/conv.py, with the logs.
- `all.log`: `mode_smooth_check.py all states --out=data`, exit 0; the tables are solver/inner_conv/data/mode_smooth.csv and mode_smooth_disc.csv.
- `forecast.md`: the forecasts written before the runs, and their scores.
