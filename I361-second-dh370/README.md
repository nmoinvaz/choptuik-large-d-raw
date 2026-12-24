# I361-second-dh370: the second solution's certificate at D = infinity

Machine: dh370 (dh370-fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
Code: branch wip/i361-second-solution of choptuik-large-d (nk_point.py at b39fa6a1a; the controls ran from an archive of 346e01466); notes proof/A_all_second.md section 12.

- REPORT_361s2.md: the report (verdict, enclosures, commands, exit codes, what is not done).
- s2/run36c.log: the closing run (CLOSES, exit 0, 43 min, 7.3 GB). s2/centre_36_big.json and .log: its centre (rho 1/36, box 130 x 121).
- s2/ctl_shift.log, ctl_inverse.log, ctl_exits.log, ctl.sh: the two whole-run controls (both DOES NOT CLOSE, exit 1).
- s2/run36b_90_41_141.log: the earlier run that did not close (Z 33.04, R 2.8e-12). run36_90_41_141.log, pilot*.log: earlier attempts.
- s2/tnew.log, tnew.py, tproxy.py, eq3.py, eq_*.log: probes of the rounding term. ag_probe.py, forecast_norms.py, svd_block.py, decay.py, calib.py, land_probe.py: other probes.
- s2/centre_32.json, centre_first*.json, centre_40/48*.json, centre_36.json, second61.npz and their logs: the other centres.
- s2/forecast.md: the forecasts written before each long run, with the results. bad_refactor.diff: a discarded edit.

Not included: the archives of the code (old/, old2/, arch346/), which are in git, and no matrices.
