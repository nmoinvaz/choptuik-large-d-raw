# I1135-mac/route3w: route 3's B6 weight W at j₀ in Lean (row 21, hypothesis hW), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Route3W.lean` at c4657ece, `lean/review/Axioms1135zi.lean` at e122eed3,
`lean/review/MustFail1135zi.lean` at c07202a9, proof/FORMAL.md and lean/README.md at 29f42636, all of
choptuik-large-d, branch wip/i1135-lean-paper (on main 79ced89b).

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `c1.log`, `c2.log` | `lake env lean DSS/Route3W.lean`, first two compiles (7 and 3 errors, fixed in the proof with no statement changed) | 1 |
| `c3.log` | `lake env lean DSS/Route3W.lean` (20 s) | 0 |
| `build1.log` | `lake build DSS` with `Route3W.lean` | 0 |
| `check.log` | `python3 check_w.py` (from this folder): (1) ν\|ρ^{+1}_{j₀}\| for ν = 3..2000 from complex products; (2) the product form, monotonicity in X and the crude bound, sampled, and 3.6521 ≤ (ω/2)² ≤ 3.6522; (3) the rational inequalities and the three controls in exact fractions; (4) the 21 MustFail statements are false at their docstrings' points (`check.time`: 105 s) | 0 |
| `check_sq.log` | `python3 check_w.py --mutate=sq` (c = ν in place of ν² in the product form; (2) must fail) | 1 |
| `check_W.log` | `python3 check_w.py --mutate=W` (W = 4.728×10⁻⁴; (1) and W_three must fail) | 1 |
| `check_crude.log` | `python3 check_w.py --mutate=crude` (c³ in place of c² in the crude bound; (2) must fail) | 1 |
| `check_wit.log` | `python3 check_w.py --mutate=wit` (each mutated statement judged by its true statement's test; (4) must fail, all 21) | 1 |
| `axioms.log` | `lake env lean review/Axioms1135zi.lean` (24 theorems, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zi.lean` (27 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zi scratch1135/route3w/mustfail.log` (each of 21 breaks has an error; none has only name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of the break `wrong_W_three` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zi scratch1135/route3w/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 29f42636, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 29f42636 (77 review files pass, 151 controls caught; `ci.time`: 862 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass and reject a shifted value) | 0 |

`check_w.py` runs no Lean. Part 1 forms ρ^{+1}_l = ∏_{m<l} a^{+1}_m/a^ν_m with a^λ_m = (m + α)(m + β)/(m + 1),
α = (1 + iλω)/2, β = (2 + iλω)/2, as complex products in mpmath at 40 digits, and takes |·| at the end; it does not
use |a|² or the product form that `norm_rho_sq` proves. Part 2 compares |ρ^{+1}_l|² with ∏ fac at 40 random (w, ν, l)
(seed 1135) and samples `fac_anti` and `fac_le_crude` at 2000 random rational points each. Part 3 evaluates the
inequalities of `W_three`, `W_four`, `Kc_le` and the controls in Python's exact fractions, and ν²G ≤ K/ν³⁸ for
ν = 5..40. Shared with the Lean proof: the definitions of a, ρ, ω and W, and the rationals 3.6521, 3.6522 and
4.728×10⁻⁴. Not shared: the proof of the product form, the monotonicity and crude-bound proofs, and norm_num's
arithmetic. For the three tail breaks, hC at ν = 3, j = 10, p = −1 is split_check.py's part 5 (raw I1135-mac/split);
part 4 here checks that their right side is negative there.

Results (numerical evidence). Part 1: the largest ν|ρ^{+1}_{j₀}| is 4.7281686×10⁻⁴ at ν = 3, 0.999824 W, and the
values decrease in ν over 3..2000; at ν = 2 (outside the theorem) 2|ρ^{+1}_{10}| = 41.763 W. Part 2: the product form
holds to 3.94×10⁻⁴⁰ (bound 10⁻³⁰); no violation of monotonicity or the crude bound; (ω/2)² = 3.65218069733. Part 3:
ratios to W² of 0.99980006 (ν = 3), 0.0011914607 (ν = 4) and 0.0012486417 (K/5³⁸); the controls at 1.000035
(W = 4.728×10⁻⁴), 1.68009 (l = 9) and 1744.14 (ν = 2), each above 1 as required. Part 4: 21 of 21 statements false at
their points. The mutations give part 2 at 4.64 relative (`sq`), part 1 at 1.00004 W (`W`), 1828 violations
(`crude`) and part 4 at 0 of 21 (`wit`).

`pilot_w.py` and `pilot_w2.py` are the scope post's pilot numbers. `mkaxioms1135zi.py` and `mkmustfail1135zi.py`
write the two review files: `python3 scratch1135/route3w/mkmustfail1135zi.py 27` from lean/.

Failures on the way: the first two compiles of `Route3W.lean` had a rewrite that found no match, goals that
`field_simp` and a power rewrite left unsolved, a lemma name (`prod_le_prod` for `prod_le_prod₀`), tactic steps with
no goals left and an unused hypothesis; all were fixed in the proof, and no statement changed. MustFail1135zi's tail
docstrings first cited split_check's part 4 for their points; c07202a9 cites part 5, which is where split_check tests
them.
