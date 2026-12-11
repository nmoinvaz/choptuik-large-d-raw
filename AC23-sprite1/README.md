# AC23-sprite1: Keller-Segel profiles at D = 3 reproduced, continued in D (pilot), and a winding counter tested on planted zeros

Machine: Fly sprite (Linux x86-64, Python 3.14, python-flint, mpmath, sympy), 2026-12-11 07:31 to 10:38 UTC (suspended for
part of it), code at main 24ef69a5. Not merged into main yet: the two new files are in `worktree_new/untracked_files.diff`.

- `repro/`: `ks_profile2.py` at 110 and 150 bits, the D = 3 crossings z = 6, 1814.357885871210126270700,
  167280.6751533805806219463, and `check_repro.py` with its mutation.
- `cont/`: the continuation pilot (`continue_pilot.py`): profile 2 to D = 9.75, profile 3 to D = 6.0, two precisions per step;
  `cont/table.md` (made by `make_table.py`).
- `explicit_profile.py`, `linearization_check.py`: the explicit profile S0 = 4/(D - 2 + x^2) and the gauge mode
  psi_g = 2 S0 + x S0' at lambda = 1, checked in sympy.
- `winding/`: `ks_winding.py --controls` on planted zeros; `nodes/`: sign changes of psi_g at D = 3.
