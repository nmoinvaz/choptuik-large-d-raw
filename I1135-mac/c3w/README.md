# I1135-mac/c3w: C₃ at 0.99, 1 and 1.01 ω∞ in Lean (row 16 part B), its exact and mpmath check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; mpmath, sympy and python-flint from
venv-314.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/DarbouxSigmaBw.lean`, `lean/review/Axioms1135x.lean` and `lean/review/MustFail1135x.lean` of
choptuik-large-d, branch wip/i1135-lean-paper: the Lean file at 9d598bf3, the review files at 08116bd8.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_c3w.py` (from `lean/scratch1135/c3w/`): (1) Ω ≥ c ω∞ and R_m² ≥ r_m²(Ω) exactly, R_m ≥ r_m(c ω∞); (2) B's upper end ≤ C₃ exactly and C₃ ≤ `remainder_sup` in arb, five rows; (3) j³ \|r_j/T_{j+1}\| ≤ C₃ term by term at four j per row, at most 5.79 | 0 |
| `mut_c3.log` | `python3 check_c3w.py --mutate=c3` (every C₃ 0.1% lower; (2) must fail 4 times) | 1 |
| `mut_sup.log` | `python3 check_c3w.py --mutate=sup` (every C₃ 0.1% higher; (2) must fail against `remainder_sup`, 4 times) | 1 |
| `mut_omega.log` | `python3 check_c3w.py --mutate=omega` (ω∞'s R_m used at 1.01 ω∞; (1) must fail, 6 times) | 1 |
| `mut_j4.log` | `python3 check_c3w.py --mutate=j4` (j⁴ in place of j³; (3) must fail, 16 times) | 1 |
| `witnesses.log` | `python3 witnesses_c3w.py` (from `lean/scratch1135/c3w/`): the points at which the 17 MustFail statements are false | 0 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135x.lean` (23 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135x.lean` (17 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py x scratch1135/c3w/mustfail.log` (each of 17 breaks has an error; none unknown-name or timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without its first error line (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py x scratch1135/c3w/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `ci.log` | `python3 review/ci_review.py` (all review files and their controls; `ci.time`) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root) | 0 |

`check_c3w.py` imports `solver/proof/exact_sigma.py` (for `remainder_sup`) and `consts.py`, so it runs from
`lean/scratch1135/c3w/` of a checkout, or with that path adjusted. `consts.py` transcribes by hand B's upper end
(`DarbouxSigmaB.BHi`, `IX`, `loX`, `gam`) and the closed form of r_m² (`Route3Tail.r_sq_le`); it runs no Lean. The
R_m and C₃ are read from `DSS/DarbouxSigmaBw.lean`. Shared with the Lean proof: the transcribed B and the closed form of
r_m². `remainder_sup` shares B's formula, not its evaluation (one arb ball over [0, 1/J] against Lean's factor-wise
rational upper end). Part (3) shares nothing with the Lean file but the definition of the rest; its `rest_seq` is
`check_row16b.py`'s (raw `I1135-mac/row16b/`).

§6.5's row (1.00, 1600) uses `remainder_sup` = 109.828, below the earlier Lean C₃ = 110.3 (valid for j ≥ 800). The new
C₃ = 109.80 at j ≥ 1600 covers it, so every row of §6.5 now has its C₃ in Lean. The J = 200 row still has no C₂ in Lean.

`mkaxioms1135x.py` and `mkmustfail1135x.py` write the two review files (`python3 scratch1135/c3w/mkmustfail1135x.py N`
from lean/, N the error count of its header).
