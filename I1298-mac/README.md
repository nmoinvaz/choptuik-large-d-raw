# I1298-mac: logs and value dumps of check_numbers and three scripts on mpmath's python and gmpy2 backends

Machine: MacBook Air M5 (t5). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1298

- runs/: check_numbers.py --selftest and --order, by venv and backend (g2on, g2off, v314): stdout, stderr, exit code, time output, logged values.
- scripts/: entire_cert_omega_check.py planted and real, formula_all.py --exact, dd_fits_mp.py 10 45, on both backends.
- The table of these runs is tests/gmpy2_backend/runs.csv in main (da66db2f); compare.py diffs two value dumps.
