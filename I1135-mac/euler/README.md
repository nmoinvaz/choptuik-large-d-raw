# I1135-mac/euler: Proposition 4's step (i), Euler's integral, in Lean (row 8), its independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: `lean/DSS/Proposition4Euler.lean`, `lean/review/Axioms1135ze.lean` and `lean/review/MustFail1135ze.lean` of
choptuik-large-d, branch wip/i1135-lean-paper, at 4ba0eed5; proof/FORMAL.md, lean/README.md and the headers of
Proposition4.lean and Proposition4Rate.lean at e4a8da29.

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `build.log` | `lake build DSS` at 4ba0eed5 | 0 |
| `build2.log` | `lake build DSS` at e4a8da29 (the two headers changed) | 0 |
| `check.log` | `python3 check_euler.py` (from this folder, 40 digits): (1) `choose_eq`, `binom_hasSum`; (2) `euler` by quadrature against mpmath's `hyp2f1`; (3) `euler_tau`; (4) `y_tau` at 36 points, `G_eq_Hg`, `tauI_kap`'s exponent, `Q_eq_P`; (5) the 20 MustFail statements are false at their docstrings' points (`check.time`: the check and its 4 mutations, 14 s) | 0 |
| `mut_sign.log` | `python3 check_euler.py --mutate=sign` ((1 − zt)^(+a) and w^(+α); (2), (3), (4) must fail) | 1 |
| `mut_two.log` | `python3 check_euler.py --mutate=two` (the τ form without the factor 2; (3) and (4) must fail) | 1 |
| `mut_P.log` | `python3 check_euler.py --mutate=P` (P = Γ(κ)/(Γ(β)Γ(κ)); (4) and (5) must fail) | 1 |
| `mut_wit.log` | `python3 check_euler.py --mutate=wit` (each mutated statement judged by its true statement's test; (5) must fail, all 20) | 1 |
| `axioms.log` | `lake env lean review/Axioms1135ze.lean` (23 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `mustfail.log` | `lake env lean review/MustFail1135ze.lean` (26 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/rj/perbreak.py ze scratch1135/euler/mustfail.log` (each of 20 breaks has an error; none has only unknown-name errors or a timeout) | 0 |
| `mustfail_drop.log` | `mustfail.log` without the error lines of the break `wrong_euler_tau` (control input) | |
| `perbreak_mut_drop.log` | `perbreak.py ze scratch1135/euler/mustfail_drop.log` (that break has no error; must fail) | 1 |
| `build_ci.log` | `lake build DSS` at e4a8da29, before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at e4a8da29 (69 review files pass, 135 controls caught; `ci.time`: 365 s, 2026-12-02 12:54 UTC) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass, and the selftest rejects every shifted value) | 0 |

`check_euler.py` runs no Lean. ₂F₁ is mpmath's `hyp2f1`, not the series integrated term by term, and every integral is
a tanh-sinh quadrature at 40 digits, with no Beta integral, no dominated convergence and no change of variables. Shared
with the Lean proof: the definitions of A, the Euler integrand, the τ integrand, P, G, H, q, w, κ(ε) and Q, and the
principal branch of every power. Not shared: ₂F₁, the integrals and Γ (mpmath's `gamma` and `rgamma`).

Results (numerical evidence), largest relative differences: `choose_eq` 5.76e-40, `binom_hasSum` 1.14e-40 (16 points,
400 terms), `euler` 4.32e-41 (4 points), `euler_tau` 4.31e-41 (5 points), `y_tau` 2.96e-32 (36 points: s = ±iω_∞, 0,
0.4 + 1.3i; x = 0.3, 0.5, 0.9; ε = 0.5, 0.1, 0.02), `G_eq_Hg` 5.56e-41, `tauI_kap` 3.47e-40, `Q_eq_P` 1.98e-41; the
threshold is 1e-20.

`mkaxioms1135ze.py` and `mkmustfail1135ze.py` write the two review files (`python3 scratch1135/euler/mkmustfail1135ze.py
26` from lean/). Failures on the way, none kept as a log: the first run of the check stalled at 4.4e-14 in parts 2 and
3 at b = c − b = 0.3, because tanh-sinh drops the nodes next to a singular endpoint where t^(−0.7) still carries mass;
the substitution t = v^m (m Re b ≥ 1) brought it to 4.3e-41 with the threshold unchanged. The `image_f` witness first
tested 1 − e^(−2τ) < 1 at τ = 10⁶, which rounds to 1 at 40 digits; it now tests e^(−2τ) > 0. The mutation `wit` first
swapped two true flags and passed; it now judges each mutated statement by its true statement's test, as in
`I1135-mac/p4rate/check_p4rate.py`.
