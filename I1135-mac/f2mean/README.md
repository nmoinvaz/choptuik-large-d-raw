# I1135-mac/f2mean: ⟨F²⟩ of a trigonometric polynomial and Proposition 3 (i)'s profile in Lean (row 7), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
numpy 2.5.4 and mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition3Mean.lean` at 7b728669, `lean/review/Axioms1135zh.lean` and
`lean/review/MustFail1135zh.lean` at c9806042, proof/FORMAL.md and lean/README.md at e85839c3, all of
choptuik-large-d, branch wip/i1135-lean-paper.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `build1.log` | `lake build DSS` with `Proposition3Mean.lean` | 0 |
| `check.log` | `python3 check_f2mean.py` (from this folder): (1) ∫₀^{2π} cos mθ and sin mθ, m = −6..6; (2) ∫ t_k and ∫ t_j t′_k for j, k = 1..6; (3) ⟨F²⟩ of 30 trigonometric polynomials against the formula; (4) the profile's ⟨F²⟩ and gravity's factor; (5) the 13 MustFail statements are false at their docstrings' points (`check.time`: 11.2 s) | 0 |
| `check_half.log` | `python3 check_f2mean.py --mutate=half` (no ½ in part 3's formula; (3) must fail) | 1 |
| `check_zero.log` | `python3 check_f2mean.py --mutate=zero` (a k = 0 term counted like k ≥ 1; (3) must fail) | 1 |
| `check_cross.log` | `python3 check_f2mean.py --mutate=cross` (cross terms of different frequencies kept; (3) must fail) | 1 |
| `check_wit.log` | `python3 check_f2mean.py --mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail, all 13) | 1 |
| `axioms.log` | `lake env lean review/Axioms1135zh.lean` (16 theorems, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zh.lean` (14 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zh scratch1135/f2mean/mustfail.log` (each of 13 breaks has an error; none has only name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error line of the break `wrong_avgF2_trig` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zh scratch1135/f2mean/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at e85839c3, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at e85839c3 (75 review files pass, 147 controls caught; `ci.time`: 395 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass and reject a shifted value) | 0 |

`check_f2mean.py` runs no Lean and uses no product-to-sum identity. Every integral is mpmath's tanh-sinh quadrature of
the integrand as written, at 40 digits, on max(8, 4m) panels of [0, 2π] for a highest frequency m. Part 3 draws 24
random F = c₀ + Σ_{k∈S} (a_k cos kθ + b_k sin kθ) with S ⊂ {0..8} (seed 1135), 8 of them with 0 ∈ S, and compares ⟨F²⟩
with (c₀ + a₀)² + ½ Σ_{k∈S, k≥1} (a_k² + b_k²), which is `avgF2_trig` when 0 ∉ S; it adds 6 random F =
a sin θ + b sin 3θ and the control premise ⟨(sin θ + sin θ)²⟩ = 2. Part 4 computes ∫₀ˣ kern dt for the profile at ω = 1,
−0.7 and 2.5 and θ₀ = 0 and 1.3 in two ways: by quadrature in t for x up to 0.99999, and in u = −ln(1 − t²) by 32-point
Gauss–Legendre on quarter-period panels up to u = 10⁴. It then compares ψ = −∫₀ˣ kern − 3.7234 ln(1 − x²) with
C = ∫₀^{2π} |F² − ⟨F²⟩| / |ω|. Shared with the Lean proof: the definitions of ⟨F²⟩ and of the kernel (from the paper)
and the profile's coefficients. Not shared: the orthogonality proof (product to sum), the bound on H(θ) = ∫₀^θ F² −
⟨F²⟩θ (`Hosc`) and the periodicity argument.

Results (numerical evidence). Part 1: the largest |quadrature − formula| is 8.27e-43 (bound 1e-30). Part 2: 2.74e-42
(bound 1e-30). Part 3: ⟨F²⟩ matches the formula to 1.65e-41 (bound 1e-30); ⟨(sin θ + sin θ)²⟩ = 2.0. Part 4: the
profile's ⟨F²⟩ = 3.7234; the t- and u-quadratures agree to 1.05e-15 (bound 1e-12); max|ψ|/C = 0.1782 with the
exponent 3.7234 (bound 1), 46.6 with 3.7 and 7389.6 without gravity; ∫₀^{2π} |F² − ⟨F²⟩| = 12.596913. Part 5: 13 of
13 statements false at their points. The mutations give part 3 at 1.0 (`half`), 1.44 (`zero`) and 1.51 (`cross`),
and part 5 at 0 of 13 (`wit`).

`mkaxioms1135zh.py` and `mkmustfail1135zh.py` write the two review files:
`python3 scratch1135/f2mean/mkmustfail1135zh.py 14` from lean/.

Failures on the way: the first compile of `Proposition3Mean.lean` used names that Mathlib v4.34.1 deprecates
(`if_neg`, `continuous_finset_sum`, `intervalIntegral.integral_finset_sum`) and a rewrite by `integral_add` that did
not match the Pi-sum form of the integrand; both were fixed in the proof, and no statement changed.
