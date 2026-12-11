# Order (k12) forecasts, written 2026-12-11 17:45 UTC before the J dz + F runs

Premise: both converged D 3.04315 states are stored (I1231-mm5e/inputs/pilot_D3.043150_M384.npz, out/pilot_D3.043150_M512.npz)
and weak_dir.py ran on both in order (j) (out/weak/t343_D3.04315_M{384,512}.json, stored plan, exact |J x_j|, controls pass):
sigma_1 5.108e-7 (M 384) and 1.751e-7 (M 512), ratio 2.9. The sigma forecasts asked for cannot be made honestly: the numbers exist
and were seen before this note. By the grading rule (smooth trend, under 3x, 384 to 512) that is "the state's".
What is new: J dz + F with the exact jvp for the f64 LU step of each state (the (j) logs have |F| and |dz| but not this).

Forecasts, new quantity, |J dz + F| / |F| (stored plan, f64 LU step of weak_dir.py):
1. M 384: < 1e-4, 70%. M 512: < 1e-4, 70%. Either >= 1e-2: 10%.
2. The mutated control (dz x 1.01) gives 1e-2 within a factor 2, 90%.
3. |F| from the jvp script equals weak_dir.py's logged |F| (3.067e-16, 2.331e-28) to 4 digits, 90%.
4. Wall: M 384 under 20 min, M 512 under 45 min (probes only, no LU): 70%.

## Scored 2026-12-11 17:46 UTC
1. |J dz + F| / |F|: M 384 2.18e-12, M 512 2.04e-10, both below 1e-4: right.
2. Mutated control (dz x 1.01) 1.000e-2: right.
3. |F| equals weak_dir.py's logged value: 3.0675e-16 and 2.3306e-28, right.
4. Wall: M 384 under 20 min, M 512 under 45 min: right (the M 384 probes took under 1 min, M 512 under 3 min on the stored plan; no LU).
