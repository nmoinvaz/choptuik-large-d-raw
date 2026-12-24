# I364-sprite-link: logs and the zero cache of the stokes_link.py runs (#364)

Machine: Fly sprite, x86-64 Linux, 8 cores (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Branch `wip/i361-stokes-link` (script `solver/inner_conv/stokes_link.py`, note `proof/A_stokes_link.md`, table `solver/inner_conv/data/stokes_link.csv`).
Files: `sl_M1*.log`, `sl_M3*.log` (the runs of the final script, and the two mutations at M = 1 and the sign mutation at M = 3), `fit_audit_*.log`
(numpy fits of the script against double-double), `Z3.json` (the M = 3 zero at closure depths 200 and 160, 1500 bits: the cache option of the script),
`zero_M1_J150.json` (first exploratory zero, 60 digits), `forecast.md`.
