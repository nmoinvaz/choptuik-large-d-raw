# I1135-mac/row14: Lean review runs for FORMAL.md row 14, Lemmas B8.1–B8.2 of proof/C_selection.md §11

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/LemmaB8.lean`, branch `wip/i1135-lean-paper` at 7e824b82.

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check_b8.log` | `python3 check_b8.py` (mpmath, 40 digits: Re Φ along 200 random paths P_x, zeros of Re Φ on 400 circles by bisection, sign of Re Φ against Re x² − ½ and Im χ⁺ at 2000 random draws each, draws near x = 1 skipped) | 0 |
| `check_b8ray.log` | `python3 check_b8.py --mutate=ray` (ray at α = π/6; must fail) | 1 |
| `check_b8curve.log` | `python3 check_b8.py --mutate=curve` (c(r) = ½ arccos(1/r²); must fail) | 1 |
| `check_b8stokes.log` | `python3 check_b8.py --mutate=stokes` (χ = Φ + iπ/2; must fail) | 1 |
| `mkaxioms1135o.py` | `python3 scratch1135/r14/mkaxioms1135o.py` (writes `review/Axioms1135o.lean`) | 0 |
| `mkmustfail1135o.py` | `python3 scratch1135/r14/mkmustfail1135o.py 80` (writes `review/MustFail1135o.lean`) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `mf.log` | `lake env lean review/MustFail1135o.lean` (80 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r14/perbreak.py` (each of 63 breaks has an error; none unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135o.lean` (67 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log` | `python3 review/ci_review.py` | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |
