# I1135-mac/row8: Lean review runs for FORMAL.md row 8, Proposition 4 (the late orders of x ₂F₁)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; mpmath from venv-314.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/Proposition4.lean`, branch `wip/i1135-lean-paper` at 16b20cda (code), 28292779 (review files) and
d08f006b (FORMAL.md, lean/README.md).

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check.log`, `check.time` | `python3 check_p4.py` (mpmath: (A) H continued along the rays to τ₀, τ₋₁ with unwrapped logarithms reaches the closed form `hcl`; (B) the singularities, `K_identity` and `term_identity` at random complex s, k; (C) the ℓ = −1 weight, its values, `weight_lt_one_iff`, `term_conj`; (D) y_k to order 400 at 330 and 400 digits, a two-term fit over k = 100–400 that recovers K₀ and K₋₁, the one-term miss at μ = −1, and k\|y_k/(T₀ + T₋₁) − 1\| ≤ 30; (E) e^(√3π), x±, the equivalence on 4002 points, the nearest singular points; (F) the Gamma ratio and its rate s(1 − s)/(4k); (G) Lemma product on a planted pair, with its control) | 0 |
| `check_mut_negbranch.log` | `python3 check_p4.py --mutate=negbranch` (Log(−τ₀) = Log τ₀ − iπ in `hcl`; must fail) | 1 |
| `check_mut_Ksign.log` | `--mutate=Ksign` (K₀ with e^(+iπ(1+s)); must fail) | 1 |
| `check_mut_weight.log` | `--mutate=weight` (π + arg τ₋₁ in the weight; must fail) | 1 |
| `check_mut_Kminus.log` | `--mutate=Kminus` (K₋₁ with ℓ = 0's exponential in (D); must fail) | 1 |
| `check_mut_gamma.log` | `--mutate=gamma` (Γ(k + s) for Γ(k + s + ½) in (D) and (F); must fail) | 1 |
| `check_mut_oneterm.log` | `--mutate=oneterm` (no ℓ = −1 term in (D); must fail) | 1 |
| `check_mut_interval.log` | `--mutate=interval` (0.066 < x < 0.998 in (E); must fail) | 1 |
| `check_mut_radius.log` | `--mutate=radius` (ρ_A = ρ in (G); must fail) | 1 |
| `explore_p4.py`, `explore_mu.py`, `explore_yk.py`, `explore_rich.py`, `explore_joint.py`, `loss_yk.py` | scratch: the weights at μ = ±1, y_k against one and two terms, the Richardson and joint fits, and the digits y_k's sum loses to cancellation (up to 256 at x = 0.9, k = 400), which set `check_p4.py`'s precision and thresholds (no logs kept) | |
| `mkaxioms1135t.py` | `python3 scratch1135/r8/mkaxioms1135t.py` (writes `review/Axioms1135t.lean`) | 0 |
| `mkmustfail1135t.py` | `python3 scratch1135/r8/mkmustfail1135t.py 80` (writes `review/MustFail1135t.lean`) | 0 |
| `build.log` | `lake build DSS` at 16b20cda | 0 |
| `build2.log` | `lake build DSS` at d08f006b | 0 |
| `mf.log` | `lake env lean review/MustFail1135t.lean` (80 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r8/perbreak.py` (each of 63 breaks has an error; none only unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135t.lean` (67 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log`, `ci2.log` | `python3 review/ci_review.py` at 28292779 and d08f006b | 0 |
| `cn.log`, `cn2.log` | `python3 check_numbers.py --selftest` (repository root), twice at d08f006b | 0 |

`check_p4.py` is self-contained. It shares with the Lean proof the definitions of Φ, τ_ℓ, H, the closed form h_ℓ and
K_ℓ; it shares no proof and no arithmetic. Its check (A) continues the logarithms of H along each ray by unwrapping, so
it does not assume the principal branches that `Hg_ray` proves, and its check (D) computes y_k from the hypergeometric
series in ε, not from the Euler integral or Darboux's method.
