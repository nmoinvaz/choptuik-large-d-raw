# PR 6 (weak_subspace and kin on subspace::weak_subspace): predictions, written before the run

- `subspace_check.py --threads=4` (dd: lowD_D4.0000_M48 with Solver.newton's LU; qd: T81/conv_pin7_D72.8000 at M 32
  with Solver.newton_q's LU), w 8, iters 8: exit 0. At least the weakest k (1 or 2) have bounds below 1e-6, and there
  the spans of the two engines agree to their bound (sine of the largest principal angle, expected 1e-10 or less) and
  the singular values to the same relative size.
- `--mutate=lu`: exit 1. The rust engine runs on the LU at Delta + 1e-3, whose weakest directions and singular values
  differ from the state's at about 1e-3 relative or more, far above bounds of 1e-6 and below.
- Cost: the qd case forms one quad-double Jacobian and LU at M 32 (n = 769); minutes.
