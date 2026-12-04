# fixes/f6/mutations_jump: lemmas_M_runs/mutations_jump.log regenerated at 827f12ad

Machine: dh170-fedora (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164.
`run_jump.sh` is the command (the three jump entries of `mutations_M.py`, console output redirected to the log), run from a
`git archive 827f12ad solver` copy; `run_jump.time` has its start, exit status 0 and end (08:43:40 to 08:47:46 UTC).
`mutations_jump.log`: the new log, all three verdicts as expected, `rho_6a = 8.711e-01` for the coords entry.
`mutations_jump.log.old.txt`: the stored log it replaces (2026-10-22: `rho_6a = 8.916e-01`, `jump_swap_M3` 2867.0 s).
`mutations_M.json`: rewritten by the same run; against the stored file only the three `sec` fields differ (3.9, 239.0, 3.8 s
against 3.2, 216.3, 3.2 s).
