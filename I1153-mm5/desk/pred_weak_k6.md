# Order (k6): weak_dir on (a) resampled to M 512 (D 3.0220, `states/k5_a_D3.0220_M512.npz`). Predictions, written 07:33:02 UTC, before the run
Known before writing (stored): sigma_1..4 at M 384 8.33e-13, 8.25e-13, 5.11e-11, 5.13e-11 (median k/M 0.951); M 320 1.52e-7. The M 384 wall was 1337 s: f64 LU 999 s, the eight-vector iteration 44 s, the double-double |J x_j| 4 min. The f64 floor of |J x| is about 3e-15 (the x is an f64 vector).

1. sigma_1 (exact, double-double |J x_1|): at or below 8.3e-13, central 2e-14, range 3e-15 .. 8.3e-13, probability 75%. Back near 1e-7 (1e-8 .. 1e-6): 10%. Between 8.3e-13 and 1e-8: 15%. The low end is the floor of an f64 x, not a measured null: a value near 3e-15 .. 1e-14 says "at the floor", not a sigma.
2. sigma_2 within 10% of sigma_1 if sigma_1 is above 1e-14 (the pair). sigma_3, sigma_4 between 1e-13 and 5.1e-11, central 1e-11.
3. Control (a) (exact |J x_j| within 3 x the LU's sigma_j) passes if sigma_1 is above 1e-14 and fails at the floor: 40% that it fails for sigma_1. A control that fires stops the reading and I report it, without loosening it. Control (b) (random vector 100 x sigma_1) passes.
4. Weakest vector: centre block 0, odd field, median k/M between 0.93 and 0.98 (central 0.95); Delta amplitude below 1e-6 (central 1e-9). No direction of the 8 above 1e-3.
5. |F|_2 of the resampled state between 1e-6 and 1e-2 (central 1e-3).
6. Wall: LU 2400 s (999 s x (43009/32257)^3 = 2.37), total 48 min, range 40 .. 80; peak RSS 15 .. 32 GB (matrix 14.8 GB), below 42 GB. The 1.5 h cap (deadline 09:03:02) is not reached, 90%.
7. The plan: segment count (19 segments, lengths [5, 10, 18, 38, 92, 1992, ...]), node count 20 and the 2753 stored steps are the same at M 320, 384 and 512, because the resample keeps the plan and the stored M 320 and M 384 states carry the same one (k4). If sigma_1 comes back near 1e-7, none of them is the quantity that changes at 384; only M, with M / kmax = 4.0, 4.8 and 6.4 (kmax 80 of h and hp), changes.
Falsification: sigma_1 above 1e-8 falsifies item 1 and puts M 384 as the special size; sigma_1 below 3e-15 cannot happen with an f64 x and would mean the control or the tool is wrong.

## Scored 08:33 UTC: the run failed, nothing about sigma was measured
The f64 step at M 512 stopped after 47 min (07:33:50 .. 08:21:15) with `ValueError: singular or non-finite pivot at column 1026 (NaN)`. The residual of the resampled state is non-finite in 14336 entries (node blocks 12 (comp 2) to 19), see README. So items 1 to 5 are not scored: no sigma, vector or Delta amplitude exists at M 512.
6. Wall: the cap was not reached (47 min against 90), right. The 40..80 min range fitted the time to the failure, not a completed run. Peak RSS: 2.14 GB against my 15 .. 32 GB: wrong (the Jacobian is not held as one dense f64 matrix in the process's RSS, as I assumed from n^2 x 8 B).
7. Plan: stored plan equal at 320, 384, 512 (2753 steps, 19 segments, 20 nodes): right. The asked plan per segment differs (README), and at M 512 the stored plan is too coarse in the outer segments: the new fact.
