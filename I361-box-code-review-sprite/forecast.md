# Forecast, scored

Written 2026-12-26 16:19 UTC before the final `box_code_review.py selftest` (the only run over 10 minutes).
Forecast: 15 to 17 minutes on one core, 31 checks plus 5 extras, every exit code as wanted, final line PASS.

Score of the first selftest (started 16:18, ended 16:34, 16 minutes): inside the forecast (15 to 17 minutes). One exit code was not as wanted:
`C.9 xsym on a symmetric X.npy` exited 1, since the fixture of the second xsym job (a changed entry) was written into the same folder before the
first job ran. Fixed (a second folder); the run was repeated from 16:36 (forecast the same: 16 minutes, every exit as wanted, PASS).

Score of the repeated selftest (16:34 to about 16:50, 16 minutes, 37 checks): every exit as wanted, final line PASS. As forecast.
