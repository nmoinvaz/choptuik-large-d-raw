# I1135-mac/row15: Lean review runs for FORMAL.md row 15, the bounds of Lemma B6′ (C_selection §12)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; sympy, mpmath, numpy and scipy
from venv-314.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/LemmaB6P.lean`, branch `wip/i1135-lean-paper` at 21cc3ed9 (code), 9c5a94d5 (review files) and
04818dde (FORMAL.md, lean/README.md).

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `check.log` | `python3 check_b6p.py` ((A) the phase identities in sympy and e^(nψ) at 50 digits; (B) the Laplace bound by quadrature on 162 points of n, k, t, and its sharpness at t = 10⁻⁴; (C) the transport's cancellation with a random 3 × 3 𝓣 at 40 digits; (D) the scalar instance u′ = −(nℓ/t)u + QRw, w′ = u from r(0) = 0 within `remainder_bound` and `lemmaB6P_remainder` on 48 cases; (E1) from r(t₀) = 0 the bound fails at QR = −20, n = 1, and W(t₀) = 0 at n = 1, QR ≈ −19.39; (E1b) 10⁻⁷ above that QR, sup \|r\| = 3.0 × 10⁸; (E2) `sup_bound_end` on the 15 cases with Kt₀ < 1; (E3) `control_backward`'s r = 7 − 28t²) | 0 |
| `check_mut_phase.log` | `python3 check_b6p.py --mutate=phase` (ψ with +ln(1 − t); must fail) | 1 |
| `check_mut_rate.log` | `--mutate=rate` (n for n/2 in the Laplace denominator; must fail) | 1 |
| `check_mut_transport.log` | `--mutate=transport` (E′ = nℓE for (nℓ/t)E; must fail) | 1 |
| `check_mut_backpin.log` | `--mutate=backpin` (r(t₀) = 0 in (D); must fail) | 1 |
| `check_mut_pin.log` | `--mutate=pin` (w(0) = 1.1 in (D); must fail) | 1 |
| `check_mut_nores.log` | `--mutate=nores` (QR = −2 in (E1), no root; must fail) | 1 |
| `explore.log` | `python3 explore_b6p.py` (scratch: the scalar instance from both pins, which found the gap; its one BAD line is the r(t₀) = 0 case QR = −20, n = 1) | 0 |
| `mkaxioms1135s.py` | `python3 scratch1135/r15/mkaxioms1135s.py` (writes `review/Axioms1135s.lean`) | 0 |
| `mkmustfail1135s.py` | `python3 scratch1135/r15/mkmustfail1135s.py 41` (writes `review/MustFail1135s.lean`) | 0 |
| `build.log` | `lake build DSS` at 21cc3ed9 | 0 |
| `build2.log` | `lake build DSS` at 04818dde | 0 |
| `mf.log` | `lake env lean review/MustFail1135s.lean` (41 errors, as required) | 1 |
| `perbreak.log` | `python3 scratch1135/r15/perbreak.py` (each of 31 breaks has an error; none only unknown-name or timeout) | 0 |
| `ax.log` | `lake env lean review/Axioms1135s.lean` (35 declarations, propext, Classical.choice, Quot.sound) | 0 |
| `ci.log`, `ci2.log` | `python3 review/ci_review.py` at 9c5a94d5 and 04818dde | 0 |
| `cn.log`, `cn2.log` | `python3 check_numbers.py --selftest` (repository root) at 9c5a94d5 and 04818dde | 0 |

`check_b6p.py` is self-contained. It shares with the Lean proof the lemma's equations (ℓ, ψ, the ansatz, the bound on r′
and both pins); it shares no proof and no arithmetic. Its sharpness check (B′) was first written at t = 0.01, where it
failed (ratio 0.70 at n = 100, k = −50, since nt = 1 is not small); it was moved to t = 10⁻⁴, where every ratio is above
0.996. That was an error in the check's expectation, not in the bound, which (B) checks on every point.
