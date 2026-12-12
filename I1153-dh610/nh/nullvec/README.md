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
