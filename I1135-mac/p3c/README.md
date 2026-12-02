# I1135-mac/p3c: Proposition 3's consequences (i) and (iii) in Lean (row 7), their independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1 and sympy 1.14.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition3Cons.lean` of choptuik-large-d, branch wip/i1135-lean-paper, at 33b2636d (rebased on main
5dc3de54; before the rebase 048677e9, with the same lean/ tree); `lean/review/Axioms1135zb.lean` and
`lean/review/MustFail1135zb.lean` at 577fba6c; proof/FORMAL.md and lean/README.md at 284466f7.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check_run1.log` | `python3 check_p3c.py` (from lean/scratch1135/p3c of the worktree), first run, all parts at 30 digits: 4 FAILs in part 2 at 1 − x = 1e-12, where the gap R − (H(θ₀) − H(θ(x)))/ω passed 1e-20 (3.8e-20 and 2.1e-20 at θ₀ = 0 and 2.9); every other check passed | 1 |
| `check.log` | `python3 check_p3c.py` with part 2 at 40 digits: (1) the substitution, 15 cases; (2) ⟨F²⟩, H and the light-cone remainder, 23 cases; (3) eq:transport, the centre limit and consequence (i), 61 cases; (4) the paper's "about 40"; (5) the 30 MustFail statements are false at their docstrings' points | 0 |
| `mut_jac.log` | `python3 check_p3c.py --mutate=jac` (× ω in place of / ω in the substitution; (1) must fail) | 1 |
| `mut_sign.log` | `python3 check_p3c.py --mutate=sign` (−⟨F²⟩ ln(1 − x²) in R; (2) must fail) | 1 |
| `mut_ode.log` | `python3 check_p3c.py --mutate=ode` (the amplitude without gravity's factor; eq:transport in (3) must fail) | 1 |
| `mut_centre.log` | `python3 check_p3c.py --mutate=centre` (x^(n−1) in place of x^(n−2) in the centre limit; (3) must fail) | 1 |
| `mut_wit.log` | `python3 check_p3c.py --mutate=wit` (the true statements in place of the mutated ones; (5) must fail) | 1 |
| `build_mod0.log` | `lake build DSS.Proposition3Cons` | 0 |
| `build.log` | `lake build DSS` | 0 |
| `axioms.log` | `lake env lean review/Axioms1135zb.lean` (34 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zb.lean` (36 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zb scratch1135/p3c/mustfail.log` (each of 30 breaks has an error; none has only unknown-name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error line of its first break (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zb scratch1135/p3c/mustfail_drop.log` (the first break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at 284466f7, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 284466f7 (63 review files pass, 124 controls caught; `ci.time`: 414 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262) | 0 |

`check_p3c.py` runs no Lean. It uses the paper's profile F = 2.72 sin θ + 0.22 sin 3θ, ω = 2π/1.64389375. Part 1
integrates the kernel 2tF(θ(t))²/(1 − t²) in t and compares it with (1/ω) times the integral of F² in θ. Part 2 compares
R = ∫₀ˣ kernel + ⟨F²⟩ ln(1 − x²) with (H(θ₀) − H(θ(x)))/ω, H in closed form, and checks |R| ≤ 2 max|H|/|ω| up to
1 − x = 1e-12. Part 3 checks that A₀(θ₀)·g solves eq:transport (numerical derivatives at 40 digits), that
x^(n−2)(δp − δm) → 2A₀(θ₀) for n = 3, 7.5, 20, and that δp − δm = 2A₀x^(2−n)(1 − x²)^(n/2 − 1 + ⟨F²⟩)e^ψ with ψ = −R.
Part 4 recomputes the ratio of max|A(0.72, ·)| with and without gravity for data A₀ = e^(iθ) + 0.3e^(−3iθ) at x = 0.9,
against `solver/largeD_fast_transport.py`'s `transported` (imported from the worktree, so the script runs from
lean/scratch1135/p3c), and the range over 64 values of θ₀ of exp(∫ from 0.72 to 0.9 of the kernel). Part 5 evaluates
each mutated statement at its witness point (to 1e-20, or exactly in sympy). Shared with the Lean proof: the
characteristic, the kernel, g, Φ, the second amplitude A(1 − x)/(1 + x) and the fast mode as transcribed from
`DSS/Proposition3.lean`, and the form of the claims. Not shared: the substitution (part 1 integrates in t and θ
separately), the periodic bound (part 2 uses H in closed form), and the transport equation (part 3 checks it by
numerical derivatives, not through `transport_iff_formula`).

The first run's failure was the working precision, not the claim. At x = 1 − 1e-12, 1 − x² keeps only dps − 12 digits,
and the gap scales as eps/(1 − x): 3.8e-20 at 30 digits, 7.8e-30 at 40 and 9.0e-40 at 50 (θ₀ = 0). The 1e-20 tolerance
was kept, and part 2 now runs at 40 digits.

Results of part 4 (numerical evidence): ⟨F²⟩ = 3.7234; max|A(0.72)| is 15.39693576 with gravity and 0.3712039672
without, a ratio of 41.4783707, the same as `largeD_fast_transport.py` to 1e-8; along single characteristics the factor
exp(∫ from 0.72 to 0.9 of the kernel) lies between 21.755829 and 41.801072, so gravity raises the amplitude inward and
lowers it outward.

`mkaxioms1135zb.py` and `mkmustfail1135zb.py` write the two review files (`python3 scratch1135/p3c/mkmustfail1135zb.py
N` from lean/, N the error count of its header).
