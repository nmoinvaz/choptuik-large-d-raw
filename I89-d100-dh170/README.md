# I89-d100-dh170: float64 forecast of the all-harmonics certificate at D 100 in the weighted norm H (#89)

Machine dh170-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/89. Code: branch wip/i89-d100 of choptuik-large-d (solver/inner_conv/far_weighted_whole.py).

- `centres/`: conv.py states at D 100, Delta 1.7450264844327: `c70_45`, `c70_57` (M 45, 57 at J 70), `c90_73`, `c90_85` (M 73, 85 at J 90), `m33_33_90_100` (the M 33 start). Defect in H (J0 90): M 73 2.1e-15, M 85 2.6e-15 (logs/defect2.log).
- `forecast.md`: forecasts written before each run, with their scores.
- `logs/`: run JSONs and logs (`run_M33*`, `run_M45*`), the four `check_*` mutation controls (each of drop, colnorm, noweight, noharm exits 1; check_base exits 0), `phiabs_*.csv` (D2), `defect*.log`, `control.log` and the probe scripts `t_*.py`.
