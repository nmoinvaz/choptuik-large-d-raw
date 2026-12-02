# I1135-mac/b2m: Lemma B2(M) for the M-harmonic block in Lean (row 11), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0 and sympy 1.14.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/FastEigenvaluesM.lean`, `lean/review/Axioms1135za.lean` and `lean/review/MustFail1135za.lean` of
choptuik-large-d, branch wip/i1135-lean-paper: the Lean file at 67bdb03b, the review files at 9aabe4c8,
proof/FORMAL.md and lean/README.md at b8257b6a and 435330ef (rebased on main 785a06e0; before the rebase 1c158497,
b44ba793 and d74d091a, with the same lean/ tree), and a comment fix in the Lean file's header at cc13e977.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check_run1.log` | `python3 check_b2m.py` (from this folder), first run, with c₆ = 0.07 − 0.02i: two FAILs at M = 5, from the guard \|γᵢ\| ≥ 0.01 (γ = −0.0099); every eigenvalue, rank and vector check passed | 1 |
| `check.log` | `python3 check_b2m.py` with c₆ = 0.1 − 0.02i (γ = −0.0376 at M = 5): (1) M = 1, 3, 5, real c depending on θ, real and complex x; (2) real fields on 32 angles, M = 3; (3) non-real c and constant c; (4) the 38 MustFail statements are false at their docstrings' points | 0 |
| `mut_diag.log` | `python3 check_b2m.py --mutate=diag` (λ_u(c₀) on every odd harmonic, the per-harmonic reading; (1), (2) must fail) | 1 |
| `mut_sign.log` | `python3 check_b2m.py --mutate=sign` (γ²/(x(x² + γ²)); (1)–(3) must fail) | 1 |
| `mut_b.log` | `python3 check_b2m.py --mutate=b` (λ_b = +1/x; (1)–(3) must fail) | 1 |
| `mut_half.log` | `python3 check_b2m.py --mutate=half` (the model without its (n/2)[c(p + m)] terms; (1)–(3) must fail) | 1 |
| `mut_wit.log` | `python3 check_b2m.py --mutate=wit` (the true statements in place of the mutated ones; (4) must fail) | 1 |
| `build_mod0.log`, `build_mod.log` | `lake build DSS.FastEigenvaluesM` (before and after the controls' last edit) | 0 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135za.lean` (41 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135za.lean` (46 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py za scratch1135/b2m/mustfail.log` (each of 38 breaks has an error; none unknown-name or timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of its first break (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py za scratch1135/b2m/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 435330ef, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 435330ef (61 review files pass, 120 controls caught; `ci.time`: 502 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, 2262 reject a shifted value) | 0 |
| `build_comment.log` | `lake build DSS` at cc13e977 (the header comment fix) | 0 |

`check_b2m.py` runs no Lean. It builds def:Mmodel from its four equations, takes 𝓕₁ = rhs(n = 1) − rhs(n = 0) and its
Jacobian 𝒥 at (p, −p, 1, c) as a central difference quotient (60 digits, step 1e-22), and compares mp.eig's eigenvalues
of 𝒥 with λ_u(γᵢ) = γᵢ²/(x(x² − γᵢ²)) at mp.eighe's eigenvalues γᵢ of (c_{μ−ν}), −1/x #even times and 0 #odd + #even
times (multisets, to 1e-28). Shared with the Lean proof: def:Mmodel's equations as transcribed, 𝓕₁ as the coefficient
of n, the complex coefficients of parts 1 and 3, and the form of the claimed eigenvalues. Not shared: `jac` and its
derivation, the block structure and the eigenbasis argument. Part 2 (`grid_b2m.py`) takes products pointwise on 32
angles and projects them by a DFT, with real coefficients of cos and sin as unknowns: numerical evidence for the step
the Lean file leaves unstated (the real system's Jacobian is the real form of the complex one). Part 4
(`witnesses_b2m.py`) evaluates each mutated statement exactly in sympy (scalar model, with Lean's 𝓕₁ checked
symbolically against rhs(1) − rhs(0)) or to 1e-28 (harmonic model), and passes when its hypotheses hold and its
conclusion fails.

The first run's failure was the test data, not the claim: c₆ = 0.07 − 0.02i put a γ of M = 5 at −0.0099, inside the
0.01 margin that the kernel and rank checks need (the lemma's kernel statement assumes no γᵢ is 0). The margin was kept
and c₆ changed to 0.1 − 0.02i, which moves that γ to −0.0376; c₆ enters only at M ≥ 5.

`mkaxioms1135za.py` and `mkmustfail1135za.py` write the two review files (`python3 scratch1135/b2m/mkmustfail1135za.py N`
from lean/, N the error count of its header).
