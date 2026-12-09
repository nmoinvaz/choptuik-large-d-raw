# desk: D 3.018 at M 320, predictions written 2026-12-09 04:21 UTC before the build

Nodes Z1, Z2, Z3 = D 3.020 (mqfr, replanned), 3.022, 3.024. P3 = (3.018-3.020)(3.018-3.022)(3.018-3.024) = 4.8e-8. Bases are the five M 320 steps already run (`../march/`).

| quantity | prediction | wrong if | basis |
|---|---|---|---|
| start Delta0 (series, M 512) | 2.178457190788 (tail_est 8.05e-5) | not exactly this | `series_at.py`, controls pass (<= 5e-13) |
| converged Delta, M 320 | 2.178377 (solve minus series is -0.99 x tail_est at 3.022, 3.024, 3.020: ratios 0.9989, 0.994, 0.991, so 0.987 at 3.018: -7.95e-5) | outside 2.178375 to 2.178380 | quadratic extrapolation of the solves gives 2.178487, 1.1e-4 off: not used |
| start steps (plan of the predicted state) | 1800 | outside 1750 to 1850 | 2142, 2084, 2051, 1991, 1889 at 3.028 to 3.020 |
| start \|F\| | 0.079 (K3 1.65e6) | outside 0.05 to 0.12 | measured K3 3.7e5, 5.3e5, 6.4e5, 8.6e5, 1.23e6 (ratios 1.42, 1.21, 1.34, 1.43; geometric mean 1.34) |
| first-Jacobian smallest pivot (`piv`) | 4.0e-5 | outside 3e-5 to 5e-5 | 3.48e-5, 4.63e-5, 4.11e-5, 4.22e-5, 4.08e-5 at 3.028 to 3.020 (M 384 3.022: 3.9e-5). Stop line 1e-6 |
| margin_min, start | 5.68e-4 | outside 5.62e-4 to 5.74e-4 | 5.47, 5.36, 5.44, 5.51, 5.61 (e-4) at the starts of 3.028 to 3.020 (rising 0.7e-5 per 0.002) |
| margin_min, converged | 5.69e-4 | outside 5.60e-4 to 5.76e-4 | converged 5.48, 5.38, 5.46, 5.53, 5.61 (e-4). Stop line 2.80e-4 (half of 3.020's) |
| gap_min = min(c - x), converged | -1.68e-3 | outside -1.65e-3 to -1.71e-3 | -9.30e-4, -1.068e-3, -1.211e-3, -1.361e-3, -1.517e-3: steps -1.38e-4, -1.43e-4, -1.50e-4, -1.57e-4, next -1.64e-4 |
| \|F\| after calls 1, 2, 3, 4 | 3e-4, 1e-5, 1e-9, 1e-16 | call 3 above 1e-7 | 3.022: 2.2e-4, 5.9e-6, 5.3e-10, 2e-17. 3.024: 1.5e-4, 2.3e-6, 3.1e-12, 6e-20 |
| floor stop (as 3.020's) | probability 0.25 | | 1 of 5 D (3.020) stopped at the floor rule with margin intact; a restart converged in 5 calls |
| wall per call, 6 threads | 2500 s (1900 to 3300) | outside | 1230 to 1305 s on 10 threads when idle (x 10/6 = 2000 to 2200), 1350 to 1700 s on 10 threads in the 3.022 to 3.028 runs. The M 384 predictions missed by 2.3x because of load |
| build (B1, B2, kernel eval) | 2 min | | 41 to 57 s kernel step, 3.022 and 3.020 builds |
| total to \|F\| < 1e-12 | 4 calls, about 2.8 h | | the 3 h cap will probably fire during call 5 or the replan; the call-4 state is then checkpointed |

Controls: `--build ... --mutate sign` and `--mutate zero` must each exit 1 at B1 on this D (run before the solve).
Last-D rules of `march_rn.py` apply (tol 1e-28, floor_cut 10, one replan); `--k3 1.65e6`; `--margin_min 2.8e-4` (checked at the end of the D only; I read the margin and the pivot at each call).

## Scored, start state and call 1 (04:45 UTC)

| quantity | predicted | measured | verdict |
|---|---|---|---|
| start \|F\| | 0.079 (0.05 to 0.12) | 0.0804 (K3 1.67e6) | in range |
| start steps | 1800 (1750 to 1850) | 1824 | in range |
| start margin | 5.68e-4 (5.62 to 5.74e-4) | 5.665e-4 | in range |
| start gap_min | -1.68e-3 (-1.65 to -1.71e-3) | -1.687e-3 | in range |
| call 1 pivot | 4.0e-5 (3e-5 to 5e-5) | 4.0e-5 (to 1.2e1) | in range |
| call 1 wall | 2500 s (1900 to 3300) | 1316 s | miss, 1.9x too high: the machine was idle and 6 threads ran as fast as 10 threads at 3.020 |
| \|F\| after call 1 | 3e-4 | 2.48e-3 | miss, 8x above (cut 32; 3.022 cut 190, 3.020 cut 147) |
| margin after call 1 | 5.69e-4 (converged) | 5.710e-4 | in range |

Call 1: lam 1, |dz| 13.8, dDelta -3.89e-4 (Delta 2.178068, 3.1e-4 above the predicted solve; a first step is not the answer). The floor_cut bar is a cut of 10 per call below the accept level.

## Call 2 and the stop (05:07 UTC)

Call 2 (1322 s, not predicted): |F| 2.48e-3 -> 2.08e-3 (cut 1.19), line search lam 0.25 (calls of the earlier D all took lam 1), |dz| 12.3, dDelta +7.80e-5, Delta 2.178146, margin 5.706e-4, gap_min -1.682e-3, pivot 3.9e-5. The floor_cut rule (cut < 10 while |F| is not below accept) stopped the run: reason floor_cut, converged False, `m318_D3.0180_M320_fail.npz`. Pivot and margin stop lines not reached.
Predictions missed: the call-2 and call-3 |F| (1e-5, 1e-9), and the wall (2680 s for two calls against 5000 s). The state is 2.3e-4 in Delta below the predicted solve 2.178377. The |F| of 2.1e-3 is 180 times 3.020's floor (1.14e-5): this is not that stall.

## Diagnostic at the fail state: predictions (written 05:18 UTC; the run started 05:08 UTC and its log held only the state line, no result, when these were written)

`jac_diag.py` at `m318_D3.0180_M320_fail.npz` (A 1.45e-3, 6 threads, gmres 12), t5's question: do the f64 step and the GMRES-refined step differ by more than 10%.

| quantity | prediction | wrong if | basis |
|---|---|---|---|
| weakest singular values of J (centre series) | 1e-7 to 5e-7, smallest about 2e-7 | smallest outside 5e-8 to 1e-6 | 3.020: 2.1e-7 to 4.9e-7 (macm3, my jac_diag at 3.020 about 2.1e-7) |
| \|dz\| of the f64 step | 12 (10 to 14) | outside | call 1 and 2: 13.8, 12.3 |
| \|F + J dz\| / \|F\|, f64 step, lam 1 | above 1e-2 (the linear model fails) with probability 0.6 | at most 1e-2 | call 2 needed lam 0.25, so \|F(z + dz)\| exceeded \|F\| |
| GMRES step vs f64 step, \|difference\| / \|dz\| | 0.3 (0.01 to 1) | | at 3.020 both steps gave the same 1.203e-7 at lam 1 (no large difference); here lam 0.25 suggests the weak directions matter. P(more than 10%) = 0.6 |
| share of the difference along the weak directions | at least 0.8 | below 0.5 | the weak right singular vectors carry the step's uncertainty |
| \|F(z + x)\| for the GMRES step, lam 1 | below \|F\| = 2.08e-3 with probability 0.6 | at or above \|F\| | |

## Diagnostic scored (05:33 UTC, 1494 s, `diag/diag3018_D3.0180_M320.json`, rc see `diag/i1153diag3018.rc`)

| quantity | predicted | measured | verdict |
|---|---|---|---|
| smallest singular values of J | 2e-7 smallest (5e-8 to 1e-6) | 1.19e-8, 5.84e-8, 2.31e-7, 3.66e-7, 3.98e-7, 6.00e-7, 6.74e-7, 9.48e-7 | miss: the two weakest are below the range, 18x and 4x under 3.020's smallest (2.1e-7) |
| \|dz\| of the f64 step | 12 (10 to 14) | 9.13 | miss (the 2nd call's was 12.3 with lam 0.25) |
| \|F + J dz\|/\|F\| at lam 1 | above 1e-2, p 0.6 | 2.4e-11 | miss: the linear model of the step is exact |
| \|F(z + dz)\|, lam 0.5, 1, 1.5 | below \|F\| at lam 1, p 0.6 | 0.72, 2.39, 8.37 times \|F\| | miss: the step overshoots in the nonlinearity, as call 2's line search found |
| \|GMRES step - f64 step\| / \|dz\| | 0.3 (0.01 to 1), p(>10%) 0.6 | 1.085e-8 / 9.13 = 1.2e-9 | miss: the two steps are the same |
| share of the difference along the weak directions | at least 0.8 | not applicable (difference 1e-9 of the step) | |

The weak directions are 99.95% centre-series modes with harmonic 180 to 320 (p1 block), the weakest with a Delta component -2.1e-5. F at the state is 2.08e-3 in the centre block's a field at k = 12 (share k <= 8 0.14), so the residual is not in the weak modes; the step's size 9.1 comes from the weak ones. The f64 LU pivots (4.5e-5 to 3.9e1) hide the singular values, as at 3.020.
Verdict by t5's rule (difference below 10%): run (a) as at 3.020, floor_cut off, at most 2 calls.

## Restart (a): predictions (written 05:33 UTC before the run)

`run_m318f.sh`: `pilot.py` from the fail state, tag m318f, `--it_max 2 --floor_cut 0`, 6 threads, nice 10, no min_cut or gate rule. The f64 step is exact (diagnostic), so the cure is not in the linear algebra; the step overshoots (|F(z + dz)| 2.39 |F| at lam 1).

| quantity | prediction | wrong if | basis |
|---|---|---|---|
| call 3 line search | lam 0.25 or 0.5 | lam 1 | the linear model fails at lam 1 (2.39 |F|) and gives 0.72 |F| at lam 0.5 |
| |F| after call 3 | 1.5e-3 (1.0e-3 to 2.0e-3) | outside | measured 0.72 |F| at lam 0.5, 2.08e-3 x 0.72 = 1.5e-3, less at lam 0.25 |
| |F| after call 4 | 1.0e-3 (0.3e-3 to 1.5e-3) | below 1e-4 | two calls at lam 0.25 to 0.5 cut by 1.2 to 1.5 each |
| converges to < 1e-12 in 2 calls | probability 0.03 | | |
| wall per call | 1320 s (1250 to 1400) | outside | calls 1 and 2: 1316, 1322 s |
| pivot, margin | 3.9e-5, 5.70e-4 to 5.72e-4 | pivot below 1e-6 or margin below 2.80e-4 | calls 1 and 2 |

## Restart (a) scored (06:18 UTC; calls 3 and 4, 2656 s)

| quantity | predicted | measured | verdict |
|---|---|---|---|
| call 3 lam | 0.25 or 0.5 | 0.5 | in |
| \|F\| after call 3 | 1.5e-3 (1.0 to 2.0e-3) | 1.50e-3 | in |
| \|F\| after call 4 | 1.0e-3 (0.3 to 1.5e-3) | 1.72e-3 (call 4 lam 0.5, \|dz\| 4.99, F rose from 1.50e-3) | miss, above the range |
| converged in 2 calls | p 0.03 | no | |
| wall per call | 1320 s (1250 to 1400) | 1302, 1312 s | in |
| pivot, margin | 3.9e-5, 5.70 to 5.72e-4 | 4.5e-5, 3.7e-5; 5.700e-4, 5.699e-4 | in |

Delta moved 2.178146 -> 2.178261 -> 2.178331 (dDelta +1.15e-4, +7.0e-5) toward the predicted solve 2.178377 (4.6e-5 away); |F| did not fall. Reason it_max, converged False, `m318f_D3.0180_M320_fail.npz`.
