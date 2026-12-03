# I421-mm5: #421's change rerun at K 33, J 1000 against the stored I263-win2 result, bit for bit

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores), Python 3.14 (`~/venv-314`), python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/421

Code: choptuik-large-d main 5cc1586f with #421's change applied (`amp_flint_par.py` sha256 fcdb528c9d984483…, the code
its first agent tested on a Fly sprite, plus `plateau_checks.py`). Command, from `solver/inner_amp/`, 2026-12-03
06:54–08:00 UTC, 3 processes at nice 10:
`amp_flint_par.py 1.10 33 1000 960 --procs 3 --fit phys --mf 6:12 --allow_unraw --out sigF_w1.10_K33_J1000_i421.json`
(exit 0, 4014 s). Then `compare_k33.py NEW I263-win2/sigF_w1.10_K33_J1000_main_procs3.json`: PASS, 204 entries of sigma,
sigma_str, sigma_rad, sigma_err and f equal bit for bit (exit 0); its control `--mutate` (one digit of sigma_err[3]
changed) exits 1. Log: `k33.log`.
