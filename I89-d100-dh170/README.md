# I89-d100-dh170: float64 forecast of the all-harmonics certificate at D 100 in the weighted norm H (#89)

Machine dh170-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/89. Code: branch wip/i89-d100 of choptuik-large-d (solver/inner_conv/far_weighted_whole.py, note proof/A_far_d100.md).

- `centres/`: conv.py states at D 100, Delta 1.7450264844327: `c70_45`, `c70_57` (M 45, 57 at J 70), `c90_73`, `c90_85` (M 73, 85 at J 90), `m33_33_90_100` (the M 33 start). Defect in H (J0 90): M 73 2.1e-15, M 85 2.6e-15.
- `forecast.md`: forecasts written before each run (F1 to F9), with their scores.
- `logs/`: run JSONs and logs. `run_M33_M2_109b.json` and `run_M33_M2_127.json` are the whole-bound runs (M 33 block, J0 90 and 45, centre c90_73); `run_M33_s0` and `l1_scan.log` the weight-1 block and the sum-norm forecast; `run_rho_*`, `hi_rho_*`, `rho_scan.log`, `centre_r.log` the rho sweep; `control_M13.*` the M 13 control; `phiabs_*.csv` D2; `final_check_*.log` and `final_checks.exit` the check and its four mutations (base 0; drop, colnorm, noweight, noharm 1), `final_check_base_f62.log` the base check on the branch tip f62cdfca8; the older `check_*.log`, `run_M33*`, `run_M45*`, `defect*.log` and `control.log` are earlier states of the code.
- `scan/`: the three CSVs of the branch (`far_weighted_whole.csv`, `_scan.csv`, `_lowd.csv`).
- `scratch_scripts/`: the probe scripts (`t_*.py`) and the run wrappers (`run_*.sh`) of this task.
