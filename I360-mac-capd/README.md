# I360-mac-capd: the CAPD second integrator of Theorem A(7), its kit and pilots (#360)

Machine: Mac (M5), CAPD 6.1.0 at 37057e58, 128-bit MPFR. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360.

- `kit/`: the input of `solver/proof/capd_flow/pilot.sh` and `run_full.py` (branch `wip/i360-capd7`), with its own README.
- `kit/box_1e-28/`: the box path's start for X' (half-widths 1e-28 in A and omega), which the run on dh370 uses. `kit/box/` is the older, wider X', too wide for the
  Krawczyk test. X' lies inside the stored X by a factor of 1000 or more in every coordinate (checked in exact fractions).
  The centre is the same and the tilts agree to 9.6e-51 with the chart that the stored box names, `A_M2_chart_M7_r0.15_x0.15.json`; that chart also has a quadratic
  term, which X' leaves out and the check includes.
- `handoff.txt`: each stored set of the covering at M = 7 and 5, its error part against the box around it.
