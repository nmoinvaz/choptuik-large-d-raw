# I1169-win2/side: the Windows half of PR #1174 (lu) and PR #1179 (exact resample), win2

Machine win2 (Windows 11, AVX2 hpkernel, multidouble 6.8.0 build, `venv-i1169`; a copy `venv-i1169-res` with the PR's `driver.py`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order of 4 Dec 2026).
`run_side.sh` runs the five commands at BelowNormal priority; `side_steps.log` has each START/END with its exit code; `NAME.log` and `NAME.exit` per command; `environment*.txt` the hashes (sha256sum fails in the headless launcher, so they were taken from an interactive shell).
