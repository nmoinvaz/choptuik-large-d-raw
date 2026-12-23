# I1326-slope-dh610: the slope Delta_1 of the second echoing solution at M = 3 and 5, in multiprecision

Machine: dh610, 2026-12-22.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: `solver/inner_pert/first_order_mp.py`. Table: `solver/inner_pert/data/first_order_mp_second.csv`; note: `notes/FIRST_ORDER.md` 9.

- `runs/`: one JSON and log per zero, M, matching radius and precision. `second_M3_rho012` used the double zero (error 3e-8) and is not in the table; `second_M3r_*` used the refined one.
- `runs/ctl_*`, `ctl3_*`: the controls (each mutation exits 1; `none` exits 0).
- `zeros/`: the zeros used. `forecast.md`: forecasts before the runs. `queue*.sh`, `queue*.log`: the drivers.
