# I89-farinv-dh370: logs, scans and states of the far-operator inverse study (#89, #361)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Outputs of `solver/inner_conv/far_inverse.py`, `far_whole.py` and `nk_forecast.py` on branch wip/i89-far-inverse.
- `k/`: dense far matrices K (npz), `rep_*` reports, `fc60_*` whole-bound logs (rho 41/1024, 48/1024, 67/1024), `q_*` State contraction scans, check.log.
- `scans/`: far defects against J, N and L (`Lscan.csv`), per-scan logs.
- `states/`: the M 21, 33 and 45 centres at D 60 (conv.py).
- `forecast.md`: forecasts and their scores.
Left out: `V_D60_M33.npz` and `V_D60_r048.npz` (578 MB each, over 90 MB); regenerate with `far_whole.py save`.
