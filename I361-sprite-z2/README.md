# I361-sprite-z2: raw output of the certificate tried at the second echoing solution, D = infinity

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB), session of 2026-12-24 for t5, branch `wip/i361-second-certificate`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

`nk_point.py` as at 072dea2d. It closes at the first solution and does not close at the second.

- `logs/`: the five runs of `solver/inner_conv/data/nk_certificates.csv`, each with its command and exit code. Rebuild the table with
  `python nk_certificates.py write <this folder>/logs`.
- `logs_controls/`: `--mutate=inverse` and `--mutate=shift` at the first solution (both exit 1, as they must).
- `logs_not_rows/`: runs stopped by the 6.5 GB memory cap, and the forecast with exact rounding (`nk_forecast.py`).
- `c/`: the centers (`cen_31b.json`: second solution at rho 31/1024, 125 powers, 119 harmonics; `first_cen*.json`: the first).
- `s_21_70.npz`, `s_37_100.npz`, `f_21_46.npz`: conv.py's truncated solves they start from. The other files are pilots and their scripts.
