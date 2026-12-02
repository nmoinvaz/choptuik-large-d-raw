# I1135-mac/b2real: Lemma B2(M) for the real system, the counts and min c ≤ γᵢ ≤ max c in Lean (row 11), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
numpy 2.5.4, scipy 1.18.1 and mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/FastEigenvaluesMReal.lean` at f4074e31 (parts (a) and (b)) and 4fee6c65 (part (c)),
`lean/review/Axioms1135zg.lean` and `lean/review/MustFail1135zg.lean` at ff420a01, proof/FORMAL.md and lean/README.md
at 12d1cd54, all of choptuik-large-d, branch wip/i1135-lean-paper.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `build1.log` | `lake build DSS` at f4074e31 (the counts and the bounds) | 0 |
| `build_mod.log` | `lake build DSS.FastEigenvaluesMReal` with part (c) | 0 |
| `build.log` | `lake build DSS` at 4fee6c65 | 0 |
| `check.log` | `python3 check_b2real.py` (from this folder): (1) the counts at M = 0..11; (2) the eigenvalues of the real Jacobian against λ_u(γᵢ), −1/x and 0 with their counts; (3) min c ≤ γᵢ ≤ max c; (4) the right side and 𝓕₁ keep real fields real, in complex coefficients; (5) the 33 MustFail statements are false at their docstrings' points (`check.time`: 0.60 s) | 0 |
| `check_first.log` | the first run, with part 4's third criterion absolute (see below) | 1 |
| `check_trunc.log` | `python3 check_b2real.py --mutate=trunc` (even harmonics \|μ\| ≤ M − 1; (1) and (2) must fail) | 1 |
| `check_noi.log` | `python3 check_b2real.py --mutate=noi` (∂_θ as μ, without its i; (4) must fail) | 1 |
| `check_sign.log` | `python3 check_b2real.py --mutate=sign` (λ_u with the wrong sign; (2) must fail) | 1 |
| `check_wit.log` | `python3 check_b2real.py --mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail, all 33) | 1 |
| `diag_part4.log` | `python3 diag_part4.py` (from this folder): part 4's third criterion per case, with max\|𝓕₁\|, max\|rhs\| and the condition numbers of A and B | 0 |
| `axioms.log` | `lake env lean review/Axioms1135zg.lean` (68 theorems, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zg.lean` (44 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zg scratch1135/b2real/mustfail.log` (each of 33 breaks has an error; none has only name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of the break `wrong_eig_bounds` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zg scratch1135/b2real/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 12d1cd54, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 12d1cd54 (73 review files pass, 143 controls caught; `ci.time`: 369 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, and the selftest rejects each value shifted by one unit) | 0 |

`check_b2real.py` runs no Lean. It writes def:Mmodel in real unknowns, 1, cos kθ and sin kθ for k > 0, on a grid of
16(M + 2) angles. Products are taken pointwise and projected onto their harmonics by discrete orthogonality, the
inverses of A = x² − x[c ·] and B = x² + x[c ·] are LAPACK solves, and the Jacobian is a complex step (h = 10⁻³⁰).
The γᵢ are LAPACK's eigenvalues of the Hermitian matrix (c_{μ−ν}) with c_k from the samples of c, and min c and max c
come from 40001 points refined by a bounded scalar minimization. Part 4 works in complex coefficients with products by
the same projections and ∂_θ as multiplication by iμ. Part 5 evaluates each mutated statement at its point:
conjugation as the coefficients of the conjugate field, products by projection, ∂_θ by central differences of the
field, integrals by mpmath's tanh-sinh quadrature. Shared with the Lean proof: def:Mmodel's equations (from the
paper), the harmonic sets |μ| ≤ M odd and |μ| ≤ M + 1 even, and λ_u(γ) = γ²/(x(x² − γ²)). Not shared: the
convolution sums `prodL`, `cj`, the eigenvector basis, the characteristic polynomial and real-form argument.

Results (numerical evidence). Part 1: for M = 0..11 the real basis and the complex sets give M + 1 and M + 2 for odd M,
M and M + 1 for even M, and 8N + 2 real unknowns for odd M = 2N − 1. Part 2: 16 cases (M = 1, 3, 5, 7; x = 0.4,
2.5, −1.9 and 3.0, the last with a large-amplitude c, seed 1135), sizes 10, 18, 26 and 34; the eigenvalues match
2N values λ_u(γᵢ), 2N + 1 values −1/x and 4N + 1 zeros to a relative 1.81e-15 (bound 1e-9, after the counts match).
Part 3: 80 random real c at M = 1, 3, 5, 7; the smallest margin min(γ_min − min c, max c − γ_max) is 0.0867 (bound
−1e-12); 12 constant c give γᵢ = c; `control_sampled`'s c = 2 cos 2θ at M = 1 has γ = ±1, outside
[c(0), c(π)] = [2, 2]. Part 4: 12 random real Y; the right side and 𝓕₁ are real to 3.31e-13 (|a₋ₖ − āₖ|),
rhs = n𝓕₁ + rhs(n = 0) to 1.71e-13, and the complex 𝓕₁ equals the real one to 2.57e-13 relative to max(1, max|𝓕₁|)
(bound 1e-11 each). Part 5: 33 of 33 statements false at their points.

`mkaxioms1135zg.py` and `mkmustfail1135zg.py` write the two review files (`python3 scratch1135/b2real/mkmustfail1135zg.py
44` from lean/).

Failures on the way: the first run (`check_first.log`) compared the complex and the real 𝓕₁ with an absolute bound of
1e-11 and failed at 1.53e-11, at M = 1, x = 2.2, where max|𝓕₁| = 59.6 and cond A = 74.8 (`diag_part4.log`). Relative to
max|𝓕₁| that difference is 2.57e-13; the eleven other cases are 4.0e-16 to 1.8e-14 relative. The criterion is now
relative to max(1, max|𝓕₁|), with the same bound 1e-11. The other criteria and bounds were not changed.
