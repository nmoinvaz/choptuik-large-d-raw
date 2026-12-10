# I1239-mac/dfix: predictions, written before the runs (2026-12-10 22:30 UTC)

The fix (wip/i1239-deflated-fix, eaf5345ea, on main 1c83d81e6): deflated_newton gives every phase a basis,
an (L, 0) array in 'full', and _loop_g checks the observer's tuple length in one place.

## Part 1, on the installed kernel (release build of b82486b8b; its newton_loop, DeflSrc, rnorm_dd and every file of
hp/src but python.rs are main's, byte for byte), each from dfix's hp/ with dfix's driver.py
- deflated_check.py --threads=4: the 3 cases (all, junk, far) as in rerun/pr5 (646821af0): both engines converge, the
  same phases (all > full, all > sel, all > full), 5/5/6 steps, dDelta 0. PASS. (rulings/pr5's ValueError gone.)
- deflated_check.py --threads=4 --cases=junk --mutate=delta: fires as in rulings/pr5 (rust sel not accepted, Delta
  1e-6 off), exit 1.
- deflated_basis_check.py --plain --out=plain_new.json, then --compare=plain_new.json (an (L, 0) basis on the same
  kernel): the same steps and end, bit for bit, PASS. --compare=plain_new.json --mutate=basis: fires, exit 1 (Delta
  never moves, so step 0's Delta and every later value differ).
- deflated_basis_check.py --out=empty_new.json (the (L, 0) basis) and --out=mut_new.json --mutate=basis, for part 2.

## Part 2, on a release build of 4c9b283c4 (main before 3537f5b4e; newton_loop has no basis argument)
- deflated_basis_check.py --compare=empty_new.json (no basis on this kernel): the same steps and end, bit for bit,
  PASS. The two kernels' residual, Jacobian and LU code is the same file for file, apart from python.rs.
- deflated_basis_check.py --compare=mut_new.json: fires, exit 1.
