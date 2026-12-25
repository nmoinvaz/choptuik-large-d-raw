# I89-low-dh370: float64 symbol, column and whole-bound runs for the all-harmonics certificate below D 200 (#89, #361)

Machine: dh370-fedora (Linux x86-64, numpy in venv-1326m, one thread each, nice 19).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Code: branch `wip/i89-low-d` of choptuik-large-d, code tip 43aa8d99f, in `solver/inner_conv` (`low_symbol.py`,
`low_symbol_plot.py`, `nk_forecast.py`, `conv.py`, `conv_v.py`). Note: notes/A_FINITE_D_LOW.md.

- `states/`: converged centre states (`u_13_90_<D>.npz` in u at D inf, 1000 ... 40; `v*_13_90_60.npz` in v; `m33_*_90_100.npz`).
- `low_symbol_a.csv`, `low_symbol_b.csv`: runs of `low_symbol.py table`; `low_columns.csv`: `low_symbol.py columns`.
- `fc100.log`, `fc100.err`: `nk_forecast.py` at D 100 (J 84, M 33), 27.0 min, peak 1.27 GB. `fc200_a.log`: D 200, M 13.
- `chain_*.log`, `table*.log`, `cols.log`: state chains and runs. `forecast.md`: forecasts and scores. `REPORT.md`.
- `t1.py` to `t11.py`: scratch probes, not tracked in the code repository; the quoted numbers come from `low_symbol.py`.
