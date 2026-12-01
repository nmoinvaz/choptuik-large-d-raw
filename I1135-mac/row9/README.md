# I1135-mac/row9: Lean review runs for FORMAL.md row 9, the heat form of the inner problem (GAMMA.md §3)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/HeatForm.lean`, branch `wip/i1135-lean-paper` at d6ff9a66.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check_heat.log` | `python3 check_heat.py` (mpmath, 50 digits: concrete fields with random coefficients, both sides of the map differentiated numerically by `mp.diff` at 300 random (s, t, ω); the inverse map both ways at 300 points) | 0 |
| `check_heat_theta.log` | `python3 check_heat.py --mutate=theta` (θ = +ω ln(−t); must fail) | 1 |
| `check_heat_sigma.log` | `python3 check_heat.py --mutate=sigma` (S = σ/s; must fail) | 1 |
| `check_heat_cubic.log` | `python3 check_heat.py --mutate=cubic` (Y³/2 in the S row; must fail) | 1 |
| `heat_form.log` | `python3 solver/inner_pert/heat_form.py` (repository root; the sympy check of record) | 0 |
| `mkaxioms1135p.py` | `python3 scratch1135/r9/mkaxioms1135p.py` (writes `review/Axioms1135p.lean`) | 0 |
| `mkmustfail1135p.py` | `python3 scratch1135/r9/mkmustfail1135p.py 47` (writes `review/MustFail1135p.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135p.lean` (47 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r9/perbreak.py` (each of 42 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135p.lean` (47 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |
