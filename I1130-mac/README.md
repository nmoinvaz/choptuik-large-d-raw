# I1130-mac: Lean 4 build, axioms and must-fail logs of the #1130 identities, and their sympy cross-checks

Machine: Mac (Apple M5, macOS 27.0.1). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1130

Lean v4.34.1 and Mathlib v4.34.1 (`lean/lean-toolchain`, `lean/lake-manifest.json`), Mathlib from `lake exe cache get`.
The Lean sources are in choptuik-large-d, branch `wip/i1130-lean`: `lean/DSS/MomentumConstraint.lean`,
`lean/DSS/FactoredFormS.lean`, `lean/DSS/MobiusForm.lean`, `lean/review/Axioms1130.lean`, `lean/review/MustFail1130.lean`.

| file | what | source commit | exit |
|---|---|---|---|
| `build0.log` | tail of `nice -n 10 lake build` before the #1130 files (8941 jobs) | main 689d6611 | 0 |
| `build1.log` | tail of `lake build` at the first milestone (the seven identities in jet variables) | e58247c7 | 0 |
| `build2.log` | tail of `lake build` with the derivative lemmas, field theorems and controls (8944 jobs, no warning) | 415d7c08 | 0 |
| `axioms1130.txt` | `lake env lean review/Axioms1130.lean`: 65 theorems, each `[propext, Classical.choice, Quot.sound]` | 415d7c08 | 0 |
| `mustfail1130.txt` | `lake env lean review/MustFail1130.lean`: five mutated statements under the true proofs, five errors | 415d7c08 | 1 (required) |
| `sympy/ctrl123.py`, `.out` | exact rational points for the controls of form A, form S and the slaving | | 0 |
| `sympy/jets12.py`, `.out` | the multipliers of the form A and form S identities, found by sympy | | 0 |
| `sympy/derivs.py`, `.out` | the hand derivatives against sympy's `diff` (9 checks), and 7 mutations that each make a check fail | | 0; 1 for each mutation |

Run from `lean/` of the code repository. The sympy scripts ran with sympy 1.14.0 (Python 3.14):
`python derivs.py` and `python derivs.py --mutate=NAME` for NAME in hrhsx, fluxx, resAx, B, rowG, E, jet.
