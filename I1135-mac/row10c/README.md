# I1135-mac/row10c: Lean review runs for FORMAL.md row 10 (c), the λ = 2 mode (Proposition 5 (i)–(ii))

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; sympy and mpmath from venv-314.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/Lambda2Linear.lean`, branch `wip/i1135-lean-paper` at a5cf0e4e (code and review files) and 373b2f0f
(FORMAL.md, lean/README.md).

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_mode2.py` (sympy and mpmath: (A) LinE_k(Φ) at λ = 2 reduces to 0 modulo the inner system for generic y, σ, c, P; (B) the family's ε-derivative times t² equals Φ at six random points, 50 digits, tolerance 10⁻⁴⁰; (C) LinE_k is the ε-derivative of E_k; (D) y = √2, σ = 0, c = ξ solves the inner system and its P = 0 mode has LinE1 = (2 − λ)√2/ξ) | 0 |
| `check_mut_etaprime.log` | `python3 check_mode2.py --mutate=etaprime` (P − ωP′ in Φ_c; must fail) | 1 |
| `check_mut_sigw.log` | `--mutate=sigw` (ξσ_ξ − σ in Φ_σ; must fail) | 1 |
| `check_mut_lam.log` | `--mutate=lam` (λ = 1 in (A); must fail) | 1 |
| `check_mut_minus.log` | `--mutate=minus` (T = t − εη in (B); must fail) | 1 |
| `check_mut_cubic.log` | `--mutate=cubic` (y²/2 − 1 for 3y²/2 − 1 in LinE2; must fail) | 1 |
| `check_mut_lterm.log` | `--mutate=lterm` (no λξu in LinE1; must fail) | 1 |
| `combo.py` | scratch: the sympy search that found the coefficients of `lin1_eq`–`lin3_eq` by division on pivots (no log kept) | |
| `mkaxioms1135r.py` | `python3 scratch1135/r10c/mkaxioms1135r.py` (writes `review/Axioms1135r.lean`) | 0 |
| `mkmustfail1135r.py` | `python3 scratch1135/r10c/mkmustfail1135r.py 51` (writes `review/MustFail1135r.lean`) | 0 |
| `build.log` | `lake build DSS` at a5cf0e4e | 0 |
| `build2.log` | `lake build DSS` at 373b2f0f | 0 |
| `mf.log` | `lake env lean review/MustFail1135r.lean` (51 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r10c/perbreak.py` (each of 49 breaks has an error; none only unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135r.lean` (54 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log`, `ci2.log` | `python3 review/ci_review.py` at a5cf0e4e and 373b2f0f | 0 |
| `cn.log`, `cn2.log` | `python3 check_numbers.py --selftest` (repository root) at a5cf0e4e and 373b2f0f | 0 |

`check_mode2.py` is self-contained. It shares with the Lean proof the definitions of E_k, LinE_k, Φ and the map
s = (ξe^(−θ/ω))²/2, t = −e^(−θ/ω); it shares no proof and no arithmetic. Its check (A) uses no combination
coefficients: it solves the inner system for y_θ, σ_θ, c_ξ and substitutes.
