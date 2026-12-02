# I1135-mac/p4rate: the rates of Proposition 4's steps (vi) and (iv) in Lean (row 8), their independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition4Rate.lean` of choptuik-large-d, branch wip/i1135-lean-paper, at 30343056;
`lean/review/Axioms1135zd.lean` and `lean/review/MustFail1135zd.lean` at 522e8358; proof/FORMAL.md and lean/README.md
at b9bc0c0f.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_p4rate.py` (from lean/ of the worktree, 40 digits): (1) `Fr_bound`, `Fr_bound2`, `ratio_bound`, `ratio_second` on grids, k(ratio − 1) → s(1 − s)/4 and the k² remainder bounded; (2) `g_bound` and κ(g − 1) → −β(β + 1)/2; (3) `Q_eq`, `Q_bound`, `Q_isBigO`'s constant, Q0 → 2^(−β); (4) the paper's 3.65 + 0.96i at μ = 1; (5) the 44 MustFail statements are false at their docstrings' points | 0 |
| `mut_coef.log` | `python3 check_p4rate.py --mutate=coef` (s(1 + s)/4 in place of s(1 − s)/4; (1) and (4) must fail) | 1 |
| `mut_const.log` | `python3 check_p4rate.py --mutate=const` (‖q‖/(4k) in place of 8‖q‖/k in `Fr_bound`; (1) must fail) | 1 |
| `mut_two.log` | `python3 check_p4rate.py --mutate=two` (ε^β in place of (2ε)^β; (3) and (5) must fail) | 1 |
| `mut_wit.log` | `python3 check_p4rate.py --mutate=wit` (the true statements in place of the mutated ones; (5) must fail) | 1 |
| `axioms.log` | `lake env lean review/Axioms1135zd.lean` (47 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135zd.lean` (50 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py zd scratch1135/p4rate/mustfail.log` (each of 44 breaks has an error; none has only unknown-name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of the break `wrong_sum_telescope` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py zd scratch1135/p4rate/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at b9bc0c0f, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at b9bc0c0f (67 review files pass, 132 controls caught; `ci.time`: 323 s, 2026-12-02 12:27 UTC) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, and the selftest rejects every shifted value) | 0 |

`check_p4rate.py` runs no Lean. It evaluates the Gamma functions with mpmath's `gamma` at 40 digits, so it does not use
the telescoping product that the Lean proof rests on. Part 1 tests `Fr_bound` and `Fr_bound2` for random a, b, c, d
with a + b = c + d, and `ratio_bound`, `ratio_second` for s on a grid with Im s ≠ 0, at every k ≥ k₀(s) of a grid up to
10⁶. Part 2 tests `g_bound` for β with Im β ≠ 0 and real κ ≥ 2, 2‖β‖. Part 3 computes the prefactor
P(κ)(2ε)^β(1 + ε)^(−β)Γ(β) from its definition, compares it with g(κ) (`Q_eq`), and tests `Q_bound` and the constant
of `Q_isBigO`. Part 4 evaluates s(1 − s)/4 at s = iω_∞ (ω_∞ = 3.82213590, README.md) and k(ratio − 1) at k = 10⁶.
Part 5 evaluates each mutated statement at its witness point. Shared with the Lean proof: the definitions of F, the
ratio, k₀, g, κ(ε), the prefactor Q and Q0, and the right sides of the bounds. Not shared: Γ itself (mpmath's, not
Mathlib's) and the telescoping.

Results (numerical evidence): the largest ratio of a left side to its bound is 0.125 for `Fr_bound` (2050 points) and
`ratio_bound` (1435), 0.01667 for `Fr_bound2` (1744), 0.01501 for `ratio_second`, 0.07742 for `g_bound` (8050) and
`Q_bound`; `Q_eq` holds to 1.78e-31 (1610 points). At s = iω_∞, s(1 − s)/4 = 3.6521807 + 0.95553397i and
k(ratio − 1) = 3.6521878 + 0.95553025i at k = 10⁶, the paper's 3.65 + 0.96i.

`mkaxioms1135zd.py` and `mkmustfail1135zd.py` write the two review files (`python3 scratch1135/p4rate/mkmustfail1135zd.py
N` from lean/, N the error count of its header). The first MustFail run had two breaks perbreak rejected: weakening
`ofReal_cpow_ne_zero`'s 0 < x to 0 ≤ x failed only on the missing field `ne'`, and Q0 in place of Q in
`prefactor_isBigO` timed out in `whnf`. They were replaced by x − 1 in place of x (false at x = 1, β = 1) and
Re s ≠ 0 in place of Im s ≠ 0 (false at s = −2, where Γ(0) = 0 in Mathlib); the first run's log was not kept.
