# desk/predict_kf251: one pilot call at the D 3.020 M 384 seed with kfreeze 251 (#1153, t5's go; written 2026-12-10 05:09 UTC, before the call)

State: m384b/D3.020kf251/seed384_kf251_D3.0200.npz = rn/seed384_from320_D3.0200.npz (1889 steps) with meta kfreeze 251 and the state name; z unchanged. Code hp cb6c9ab9 + jac_diag of dd683f9c. pilot.py --it_max 1 --min_cut 10 --tol 1e-20 --tag kf251 --threads 8 (no --start_max: see below).

Found before the call (residual only, jac_diag --blocks_only, 181 s, D3.020kf251/blkkf251_*): with kfreeze 251 the horizon block's p rows carry max |F| 3.76; every other block is the same as unfrozen (node 4->5 5.41e-4, valley 2.41e-4, ...). So the start |F| is 3.76, 6900x the unfrozen 5.4e-4, and all of it is the pinned rows (Pi_high p1 = p1's own harmonics above 251).
Cause: p1 of the seed has real content there. |p1 harmonic| k 201: 1.0, 251: 0.35, 281: 0.11, 301: 0.047, then 2.5e-12 at 331 and 1e-13 at 383 (roundoff floor above about k 320). The freeze drives them to zero, not to the state's values (the held offset c of near_null.py / PinnedSolver is not in pilot.py). So this call solves a different problem from the unfrozen one: p1 harmonics 253 to ~320 are deleted, not decoupled. Whether Delta moves little (model.rs: below 1e-12 per unit change) is what the call measures.
I run it as ordered and without --start_max (0.4 would end it before the call).

Predictions
1. Start |F| 3.76 (measured, above), pinned rows 100 percent.
2. Smallest pivot 1e-6 to 1e-4: 45 percent; below 1e-7 (t5's stop line): 40 percent; between: 15 percent.
3. Call cut: |F| max after the call below 0.376 (cut 10 or more): 40 percent. The pinned rows are linear, so a full step zeroes them, but the step moves p1 by up to 0.35 and the other blocks respond nonlinearly; a line search with lam < 1 leaves (1 - lam) x 3.76 in the pinned rows. Central: |F| 5e-2 after the call (range 1e-4 to 3.76).
4. Delta after the call against the M 320 parabola (dh610 quad through the M 320 3.022, 3.024, 3.026 states) and M 320's 3.020 value 2.2033045297805868: |dDelta| below 1e-6: 40 percent; Delta not trustworthy after one step (not converged): the number is reported with that label.
5. Wall about 3900 s (1889 steps, 8 threads; the 3.020 call took 3847 s).

## Stopped (2026-12-10 05:12 UTC, t5's order)
The call was stopped 2 min after it started (05:09:56 to 05:11:50 UTC); no step, no pivot, no Delta. See D3.020kf251/pilot_stopped.txt. Predictions 2 to 5 are unscored.

## Share of the weak directions' p1 weight above K = 329 (t5's rule: run kfreeze 329 only if each of the six with sigma < 1e-10 has 0.4 or more)
j (sigma): j0 (1.55e-15) 0.169, j1 (3.00e-15) 0.670, j2 (7.16e-13) 0.103, j3 (1.14e-12) 0.553, j4 (2.63e-11) 0.288, j5 (3.06e-11) 0.644; j6 (5.32e-10) 0.567, j7 (5.57e-10) 0.672; j8-11 (2.8e-9 to 2.7e-8) 0.242 0.231 0.284 0.201; j12-15 (8.7e-8 to 2.2e-7) 0.467 0.540 0.589 0.488. K = 329 pins k 331..383, 27 harmonics.
Three of the six (j0, j2, j4) are below 0.4: the rule says do not run it. Not run.
