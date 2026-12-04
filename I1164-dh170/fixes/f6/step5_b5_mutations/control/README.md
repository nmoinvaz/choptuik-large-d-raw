Planted fault: in a copy of the work copy, `b5_bounds.py` line 288 `if MUT == "jac":` changed to `if False:` (the mutation does nothing).
`python3 b5_bounds.py --kappa=0.3 --Z=0.0085 --mutate=jac` then exits 3 and prints `MUTATION jac: the run must FAIL: NOT caught`
(`bounds_jac_mutation_disabled.log`), so step `b5_mut_bounds_jac` would be recorded as exit 3, expected 0. Unplanted: exit 0.
