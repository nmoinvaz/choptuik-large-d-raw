# I358-mac: first premise probes for #358 (a CSS competitor above D = 14), stopped and moved to I358-macm3

Machine: the Mac (Apple Silicon, macOS, load about 15 from other work), 2 processes at nice 10. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/358. Code: `solver/matter/ell_collapse.py` of choptuik-large-d
(blob 308b7136, last changed in 84e6b2c9). Python 3.14 in `/Users/nathan/venv-i1021nb` (numpy 2.5.4, numba 0.68.1).
The probes were stopped at 2026-12-02 20:41 UTC at the coordinator's word (this Mac is for editing and reading) and
rerun on macbook-air-m3, folder `I358-macm3/`. Nothing here is a finished bisection.

| file | what it is |
|---|---|
| probes/p358_evolve.py | raw I1152-mm5's `code/s1_evolve.py` with `--r0`, a scale proxy per evolution (the largest \|dχ(0)/dt\|) and a scan that halves A when A = 0.05 already collapses |
| probes/probe.sh, probe.log, `*_run1_*` | first pass (20:37 UTC), with a scan that only doubled A: A = 0.05 collapsed at once at D 14, 20.043653 and 30.068824 (status 2 at t 1.27, 0.91, 0.64), so no bracket |
| probes/probe2.sh, probe2.log, p358_D14.* | second pass with the halving scan: D 14's bracket [0.003125, 0.00625], 48 evolutions of the bisection, stopped |
| probes/p358_D4.* | the D 4 control (first pass's script, the same scan at D 4), 44 evolutions, stopped |
