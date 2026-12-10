# PR 6 (weak_subspace and kin on subspace::weak_subspace): predictions, written before the run

- `subspace_check.py --threads=4` (dd: lowD_D4.0000_M48 with Solver.newton's LU; qd: T81/conv_pin7_D72.8000 at M 32
  with Solver.newton_q's LU), w 8, iters 8: exit 0. At least the weakest k (1 or 2) have bounds below 1e-6, and there
  the spans of the two engines agree to their bound (sine of the largest principal angle, expected 1e-10 or less) and
  the singular values to the same relative size.
- `--mutate=lu`: exit 1. The rust engine runs on the LU at Delta + 1e-3, whose weakest directions and singular values
  differ from the state's at about 1e-3 relative or more, far above bounds of 1e-6 and below.
- Cost: the qd case forms one quad-double Jacobian and LU at M 32 (n = 769); minutes.

## After the run (2026-12-10 18:29 UTC): subspace_check.py failed, diagnostic predictions

`subspace.log` (exit 1): dd sines 3.9e-8 (k 2) and 5.8e-8 (k 4) against bounds 1e-10 and 1.5e-8, sigma rel 1.5e-15;
qd sines 2.5e-4 (k 1), 2.0e-4 (k 5), 0.3 (k 7), the rest 1.5e-8 to 1e-7, sigma rel 1e-15 for k 1-4, 3e-12 for k 5-6,
1.6e-6 and 9.4e-6 for k 7-8. The control `--mutate=lu` fired. Hypotheses, written before `subspace_diag.py`:
- the sines near 1e-8 are the f64 floor of the check's measure sqrt(1 - c_min^2); measured as ||(I - Qa Qa^T) Qb||_2
  the dd sines fall to 1e-12 or below;
- the large qd sines sit at k where sigma_k and sigma_(k+1) nearly coincide (gap g_k near 1e-12 or below): the split
  of a near-degenerate pair is fixed only to u / g_k by f64 vectors, a rounding term the bound does not have;
- sigma 7-8 differ at 1e-6 because (sigma_8 / sigma_1)^2 is near 1e16 = 1/u: in f64 vectors and f64 Rayleigh-Ritz
  (numpy's eigh on the Python side) those directions are at the rounding level of the weakest.
