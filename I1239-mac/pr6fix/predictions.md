# I1239-mac/pr6fix: predictions, written before the runs (2026-12-10 22:37 UTC)

#1255's review fixes (wip/i1239-subspace 96c8c5e0f): seeds the binding cannot take go to the Python iteration in the
auto engine (engine rust refuses them), and subspace_check.py refuses nonpositive rust singular values, measures them
relative to |sigma|, tests seed None and a Generator, and gains the controls sign and seed. On the installed kernel
(release build of b82486b8b, which holds this branch's Solver.weak_subspace binding unchanged since 9f6bfccb0), from
this branch's hp/ with its driver.py.
- subspace_check.py --threads=4: the same numbers as rulings/pr6 (dd sines 6.7e-16..1.1e-10, qd 3.0e-15 at k 2, 4,
  6, 8), and the seed tests pass in both cases: PASS, exit 0.
- --mutate=sign: "rust singular values not all positive" in both cases, and rel about 2 at every checked k: exit 1.
- --mutate=seed: "seed None, engine auto: TypeError" in both cases: exit 1.
- --mutate=lu: fires as in rulings/pr6 (sines 2.5e-2..9.6e-1): exit 1.
