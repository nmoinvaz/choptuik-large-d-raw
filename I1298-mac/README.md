# I1298-mac: logs and value dumps of check_numbers and three scripts on mpmath's python and gmpy2 backends

Machine: MacBook Air M5 (t5). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1298

- runs/: check_numbers.py --selftest and --order, by venv and backend (g2on, g2off, v314): stdout, stderr, exit code, time output, logged values.
- scripts/: entire_cert_omega_check.py planted and real, formula_all.py --exact, dd_fits_mp.py 10 45, on both backends.
- The table of these runs is tests/gmpy2_backend/runs.csv in main (da66db2f); compare.py diffs two value dumps.
- sites/: the scripts that read mpmath's mantissas (#1298's list and those found beside them) on both backends in venv-gmpy2, by sites/scripts/pair.sh and site_run.sh (arm 0 gmpy2, arm 1 MPMATH_NOGMPY=1): stdout, stderr, exit code and time output, and in <tag>_<arm>.files every file the run wrote in the checkout. <tag>.cmp is compare_sites.py's diff of the two arms (timings masked); sites.csv is the table.
- sites/runs/: check_numbers.py --selftest on both backends (tests/gmpy2_backend/run.sh) after gmpy2 went into requirements.txt and check_numbers.py began to print mpmath's backend; compare.py leaves that one line out.
