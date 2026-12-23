# I1128-proj-mm5: the two-series join with every product projected, M = 3 and 5 harmonics

macmini-m5-pro, https://github.com/nmoinvaz/choptuik-large-d/issues/1128

Made by `solver/factored_s/join2_proj.py` (`solve` and `ladder`), one json, log and stdout per point.

- `m3_D*r`, `m5_D*r`: the converged points, solved on the weak directions first. `m3g_D*`: the grid's harmonics with
  exact products (`--set=grid`).
- `m3_D120`, `m3_D30`, `m3_D50`: plain Newton from the grid join's point, which stalls. `m3_D120w`: the residual walk
  from the stalled D 120 point, stopped at mu = 0.24.
- `m3l_*`, `m5r*_*`, `m5p_*`, `m5n_*`, `m3gl_*`: started from a predictor, a polynomial in 1/(D-2) through two to five
  converged points here (`ladder`). `m5n_*` and `m3gl_*` skip the perturbed check (`--perturb=0`).
- `m5o_M5_D700`: the same predictor with plain Newton only (`--plain=1`), converged.
- `m5t_M5_D1000`: D 1000 at M = 5, plain Newton from the five-point predictor, converged.
- `m5q_D63`, `m5q_D120`, `m5q_D250`: converged M = 5 points solved again with a 1e-10 perturbation
  (`--perturb=1e-10`).
- Start files of `m3_D*r` up to D 300: the grid join's points of `I1128-band-sprite`. `m5_D*r` start from the M = 3
  points here.
- `drifted/m3_from_grid`: D 500, 700 and 1000 at M = 3 from the grid join's points, which went to Delta near 1.46 or
  did not move. `drifted/m5_from_grid`: M = 5 from the grid join's M = 5 points, which went to other values or
  stalled. `drifted/summary.txt` (from `drifted.py`) gives each one's start and end.
- `stopped/`: two `--set=grid` runs stopped early to free cores, run again later, and `m5_D200r`, `m5_D320r` from the
  M = 3 points, which crept and were restarted from a predictor (`m5r_*`). `m5l_*` there: plain Newton from the
  predictor, which stalls at M = 5. Also there: `m5r_D200` to `m5r500_D500`, restarted from the five-point predictor
  (`m5p_*`); `m5p_D320` to `m5p_D500`, stopped in the perturbed check or before it and run again (`m5n_*`); `m5q_*`
  stopped in the reduced steps of an already converged start.
- `stopped/`, large D at M = 5: `m5n_D700`, stopped in the damped steps of the reduced solve, and `m5n_D1000_from250`,
  `m5o_D1000_reduced`, which found no step lowering max |F| (5e19 to 8e19) at the reduced route's 220 bits.
- `stopped/m5s_*_at_cap`: D 1000 at M = 5 by plain Newton, stopped at the time limit at max |F| 5.2e-69, before it
  wrote its point.
