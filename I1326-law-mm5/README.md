# I1326-law-mm5: states of the echoing solutions 1 to 17 at D = infinity by ladder_climb.py and ladder_newton.cpp

Machine: macmini-m5-pro (18 cores, 48 GB), venv-1326k (python-flint 0.9.0, numpy), solver built from `solver/inner_conv/ladder_newton.cpp`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`law_states.tar.xz` holds the run folders and logs to 22:00 UTC, 25 December 2026. Runs still going then (the jumps to 20 and up) are not in it.
A state is a text file `nN.txt` (solution N) or `nN_mM.txt` (at M harmonics): M, J, a, omega, then Y and Z by power and harmonic.

The folders are the solver's run folders: climbs, checks at larger J and M, trials with too few powers, controls. Each log
names its command. `notes/LADDER_LAW.md` in the main repository lists the tables made from these states and the commands.
