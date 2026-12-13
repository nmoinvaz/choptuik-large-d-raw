# I1153-dh610/nh/nullvec: the near-null directions of the M 384 half-node Jacobian below D 3.02

Machine: dh610 (Fedora, i7-12700, 10 threads, 62 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-12 21:39 UTC. Cause of the order: the smallest LU pivots of the M 384 Newton calls fall from 2.0e-5 (D 3.0202) to 3.2e-7 (3.0193, converged) and 2.8e-9 (3.018
lift, call 1), while M 320 stays at 2.0e-5..3.1e-5 from D 3.020 to 3.011; the lift at 3.018 and the walk step at 3.0184 both put O(1) into k/M above 0.8.
Code: hp/i1153/nullvec.py of main cfc23965 (worktree ~/Source/choptuik-nullvec, detached), venv ~/Source/venv-1153 (hpkernel built from ~/Source/choptuik-1153 4692a7b8, the walk's).
`run_nullvec.sh` runs the steps in order, one at a time, `OPENBLAS_NUM_THREADS=10 --threads 10`, stdout to `<name>.out`, json `<name>.json`; it stops at the first nonzero exit (the control must print "found").
Forecasts before any run, scored after: `desk_nullvec.md`.

| step | name | state | note |
|---|---|---|---|
| 1 | plant_D3.0180_M320 | I1153-macm3/nh/nh_D3.0180_M320.npz (sha256 5899706c...), `--mutate=plant --its 3` | control: must print found, exit 0 |
| 2 | nv_D3.0180_M320 | the same, `--its 6` | |
| 3 | nv_D3.0193_M384 | I1153-dh610/nh/cont384/states/nh_D3.0193_M384.npz | the walk's converged state |
| 4 | nv_D3.0202_M384 | I1153-dh610/nh/cont384/states/nh_D3.0202_M384.npz | the walk's converged state |
| 5 | not run | the lift's call-1 iterate (|F| 1.98e-5 is above the script's 1e-6 guard) | only if step 3 shows nothing (t5) |

## Results of steps 1-4 (23:50 UTC; the step-split runs 6-8 of t5's second order are in `run_nullvec2.sh`, `run2.out`)
The f64 Jacobian J at the walk's converged M 384 states has two near-null pairs. Each M 320 and M 384 run lists its four smallest singular values of J (inverse iteration on one dense LU).
The control's floor is sigma_1 7.2e-16 (the planted vector, exactly cancelled).

| state | M | \|F\| | min LU pivot | sigma_1 | sigma_2 | sigma_3 | sigma_4 | J s | LU s |
|---|---|---|---|---|---|---|---|---|---|
| D 3.0180 (macm3) | 320 | 1.0e-28 | 2.87e-5 | 2.973e-7 | 2.978e-7 | 4.173e-7 | 4.223e-7 | 1179 | 93 |
| D 3.0202 (walk) | 384 | 3.3e-16 | 2.41e-5 | 5.430e-15 | 5.460e-15 | 1.634e-12 | 1.639e-12 | 2443 | 161 |
| D 3.0193 (walk) | 384 | 1.3e-14 | 4.32e-7 | 2.107e-16 | 2.190e-16 | 1.596e-13 | 1.597e-13 | 2415 | 164 |

Every right vector sits wholly in the centre f0 block (share 1.000), at k/M above 0.8 (0.99-1.0 of it), mostly above 0.9. Every M 384 left vector sits on the f2 equations of nodes 19 and 20
(0.47-0.50 each), 0.97-1.00 of it at k/M above 0.95. The M 320 left vectors sit on the f2 equations of nodes 8-11 (0.11-0.13 each), 0.82-0.92 above 0.95.
Scoring of the forecasts: `desk_nullvec.md`. Step 5 (the lift's call-1 iterate) was not run: its |F| 1.98e-5 is above the script's 1e-6 guard, and step 3 showed the pair.
The smallest LU pivot is not a measure of sigma: 2.4e-5 at D 3.0202 beside sigma_1 5.4e-15.

## Step 9 (t5 hc 23:52 UTC): mm5's state not buildable; option B ran instead (see below)
State: I1274-mm5 at 8ea66c8d8, `D3.026_M384/rn384_D3.0260_M384_newton.npz` (sha256 0c03cf5e...). `fcheck.py` (a copy of nullvec's load, `start_state` and `Chart` calls, no Jacobian) fails before any |F|:
- venv-1153 (the walk's hpkernel): `ValueError: set_tilt: segment 6 runs inward; the tilt is outward only`.
- venv-1274 (the tilt-inward build): `ValueError: segment 6 must run from node 0.02 to node 0.005` in `Chart.__init__`'s `set_segs`.
The state's chart is `match 5` (segments from node 5 run inward, stored steps reversed) with a designed h, h' (rii.py lines 200-262); `pilot.Chart` has neither. Reported to t5 at 23:53 UTC (the hc text says 23:55; the clock read 23:53:36); waiting for the answer.

## Results of steps 6-8 (the step split, main 5053faa48; 01:33 UTC)
`nullvec.py` prints the Newton step dz = -J^-1 F by the same LU, its max, its norm, the share of |dz|^2 in the span of the 4 right vectors, and x_i . dz.

| step | state | M | \|F\| | max\|dz\| here | max\|dz\| logged | share | max\|rest\| | x_1 . dz | x_2 . dz | x_3 . dz | x_4 . dz | sigma_1..4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | macm3 D 3.018 plant | 320 | 1.0e-28 | 0 | | 1.000000 | 0 | | | | | 7.2e-16, 3.0e-7, 3.2e-7, 4.7e-7 |
| 7 | lift seed D 3.018 | 384 | 8.60e-4 | 14.93 | 14.84 (call 1, lam 1) | 0.9038 | 3.70 | +22.45 | -39.18 | +3.2e-4 | -0.0557 | 1.6e-18, 7.1e-17, 2.59e-15, 2.60e-15 |
| 8 | walk start D 3.0184 | 384 | 4.68e-3 | 829.89 | 829.92 (call 1, undamped; applied at lam 1/64) | 1.000000 | 0.088 | +991.5 | +3396.4 | +1.91 | -1.09 | 7.7e-18, 9.5e-17, 1.145e-14, 1.151e-14 |

The walk's first step at D 3.0184 and the lift's first step at D 3.018 are the LU's step along the pair, to 0.6% and 0.003% in max|dz|. The part outside the 4 vectors is a smooth centre f0 correction (step 7: 0.88 under k/M 0.8).
Scored forecasts: `desk_nullvec.md`.

Step 9, option B (t5's hc of 23:53 UTC): `I1153-dh610/rn384/rn384_D3.0260_M384.npz` (the walk's re-noded D 3.026 M 384 state, K 20, n 32257, sha256 13cd6dc7...), |F| 4.729e-15 on nullvec's chart by `fcheck.py`. `run_nullvec3.sh` waited for unit `i1153nv2`, then ran `nv_D3.0260_M384` (01:33:26 to 02:15:39 UTC, 42.2 min; log `run3.out`).

| state | D | K | sigma_1 | sigma_2 | sigma_3 | sigma_4 |
|---|---|---|---|---|---|---|
| walk start | 3.0184 | 21 | 7.7e-18 | 9.5e-17 | 1.145e-14 | 1.151e-14 |
| walk | 3.0193 | 21 | 2.11e-16 | 2.19e-16 | 1.596e-13 | 1.597e-13 |
| walk | 3.0202 | 21 | 5.43e-15 | 5.46e-15 | 1.634e-12 | 1.639e-12 |
| cont384 | 3.022 | 21 | 7.711e-13 | 7.780e-13 | 5.105e-11 | 5.133e-11 |
| rn384 | 3.026 | 20 | 4.093e-10 | 4.104e-10 | 3.617e-9 | 3.652e-9 |

The pair is the same at D 3.026: right vectors in centre f0 above k/M 0.8 (share 1.000), left vectors on the f2 equations of the last two nodes (18 and 19, 0.464 each). sigma_1 is neither at the floor (1e-12 or below) nor at 1e-8 or above: it falls 4.9 decades from D 3.026 to 3.0202. The two sigmas of a pair agree to 0.3% here. D and K are not separated (3.026 is a K 20 chart).
Step split there: max|dz| 1.53e-9, share 0.803, x_i . dz = -(u_i . F)/sigma_i to 5 digits. Scored forecasts: `desk_nullvec.md`.

Step 10 (t5's hc of 02:17 UTC 13 Dec): `cont384/states/nh_D3.0220_M384.npz` (K 21, |F| 1.776e-13), `nv_D3.0220_M384.json`, started 02:19:14, ended 04:41:39 UTC, peak RSS 17.94 GB. The pair is the same (right vectors in centre f0, left vectors on the f2 of nodes 19 and 20); sigma_1 7.711e-13, sigma_2 7.780e-13, sigma_3 5.105e-11, sigma_4 5.133e-11. The step: max|dz| 5.396e-8, 0.964 of |dz|^2 along the 4 vectors, so the part along the pair is at most 2.5e-7: verdict OK (rule: below 1e-6). F is nearly orthogonal to the left vector (|u_1 . F| 6.4e-20 of |F| 1.78e-13), which is why the step is small; at step 9 it was aligned. x_i . dz equals -(u_i . F)/sigma_i for sigma_3 and sigma_4 to 1%, but not for the pair (62% and 33% off, the sum 2% off). Scored forecasts: `desk_nullvec.md`.
