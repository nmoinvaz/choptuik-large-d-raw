# I1326-sprite: growth-rate count (argument principle) at the second D = infinity inner zero, M = 3 and 5

Machine: Fly sprite, x86-64 Linux, 8 cores (shared; at most 4 processes under `nice -n 10`), t5's task for #1326.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: choptuik-large-d branch `wip/i1326-modes` (main 978b84b3 plus these notes), `solver/inner_pert/growth_count.py`,
`first_order_hier.py --zero-only`, `solver/inner_stokes/hier.py --fixA`. Python 3.x, python-flint 0.9.0, mpmath 1.3.0.

- known/: the known zero's M = 3 odd count at the stored box (control; 3 zeros, 78 points, as the stored table).
- res/: `hier.py --fixA` residuals at the M = 3 second zero (A, A -+ 0.002) and at the M = 5 zero.
- z2/: the second zero. `zero_M3_xi0.2.*`, `zero_M5_xi0.2.*`: first_order_hier.py --zero-only polish; `x5_*.txt` the
  M = 5 inputs; `c3_*`, `r3_*`, `pl3_*`, `check3*`: counts, roots, planted pair and checks; `check5_*`: the M = 5
  checks that fail; `unpolished/`: the first runs, at a 9-digit x from hier.py's log (count 7, exact rates not zeros).
- scratch/: the two scan scripts used to place the roots' starting points (not part of the repository).
