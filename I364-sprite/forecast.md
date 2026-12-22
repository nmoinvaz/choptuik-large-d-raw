## 10. The fixed-sector form of B5(1) at M = 3 (#364)

Everything here is *numerical evidence* in double precision, or *conjecture*. Nothing is a bound. The lever is the one of
notes/P7_scope.md §4.2 and §4.4.4(a): B5(1) on a fixed sector |z| ≤ Z_b with the exact inner variational flow, the jump
at u* = Z_b, so κ₁ drops out. ln n₀ is then the competition of §4 with u* = Z_b, each term recomputed from the inner
solution along the lateral path (`n0_inner.py`, `n0_levers.py levers`).

### 10.1 The forecast, written before any M = 3 inner run (2026-12-22 03:10 UTC)

For each term of P7_scope.md §4.4.4(a): what it becomes at M = 3, and how it is obtained. Forecast ranges are my guess
from the M = 1 values of §4.4.3 and the coefficient ratios of §4 (Perron root 4.3, largest entry 5.8, |3 + 2s_μ| 3.5).

| term | at M = 1, Z_b = 0.0081 / 0.02 / 0.04 | at M = 3 | forecast at M = 3, Z_b = 0.0081 / 0.02 / 0.04 (range) |
|---|---|---|---|
| 1/(2u*) | 61.73 / 25.00 / 12.50 | computed (exact) | 61.73 / 25.00 / 12.50 |
| (1 − μ₊) ln u* | 3.52 / 2.86 / 2.35 (μ₊ = 1.7313) | computed, μ₊ of the 4 × 4 𝒢 at p̂ (2.23701 at t = 0, §4) | 5.96 / 4.84 / 3.98 |
| ln ‖V⁻¹‖ | 0.393 (1.481) | computed: eigenvectors of 𝒢 at z = 0, unit columns | 0.9 (0.4 to 1.8) |
| ln (x_Φ sum) | 5.11 / 5.22 / 5.18 (165.8 / 184.7 / 178.0 over 2 harmonics) | computed: Σ over the 4 harmonics of \|Z¹_Φ\|/u* | 6.0 / 6.1 / 6.2 (5.3 to 8.0): sum of ≈ 400 to 500, range 200 to 3000 |
| label distortion r(u*) | 0.054 / 0.116 / 0.190 | computed: 4 fast-type solutions along the Stokes line | 0.19 / 0.35 / 0.6 (0.10 to 0.35; 0.2 to 0.8; 0.3 to 1.5) |
| B7's margin | 12.69 at ‖R‖ = 0.649; with r(u*) in place of ‖R‖ the (a) column of §4.4.4 | held at M = 1: ‖ℓ̃‖, min\|J_D\|, J(X), h. ‖V‖ and ‖V⁻¹‖ of M = 3 and r(u*) enter | 12.4 / 12.8 / 13.3 (12 to 15) |
| B5(1)'s own condition, B8, lemma 6b₁'s discs | 4.3 to 6.3 (never binds); arc mode ≥ 14; discs to 0.04 | not available (held as at M = 1) | stated as a condition on Z_b only |
| f₁, certified x_Φ over the actual size | 487 (ln 6.19) at 0.0081 | held at M = 1 (no certified x_Φ at M = 3); its growth with M is a guess | column f = f₁ adds 6.19 |

**Forecast of ln n₀(3), lever (a), f = 1 and (f = f₁):**

| Z_b | forecast | range | M = 1 (§4.4.4) |
|---|---|---|---|
| 0.0081 | 86 (92) | 83 to 95 | 82.45 (88.64) |
| 0.02 | 50 (56) | 46 to 60 | 45.24 (51.43) |
| 0.04 | 37 (43) | 33 to 55 | 32.28 (38.47) |

**Forecast of the verdict.** The growth stays in the terms that scale with M, which are logarithms (μ₊, ‖V⁻¹‖, x_Φ, r)
and r(u*) through B7's 1/(1 − r). The term that gave M² in B(1)'s architecture, 1/(2u*), is now the free choice Z_b. So at
Z_b = 0.04 I expect ln n₀(3)/ln n₀(1) near 1.15 (1.05 to 1.6) against 2.68: the growth **shrinks**, and it does not
disappear. The risk is r(u*) near 1 at Z_b = 0.04, which would make the degree test fail and cap Z_b below it.

**The inner solution's reach at M = 3.** At M = 1 the branch point z* = 0.1034 e^{2.120i} sets the limit (x_Φ triples at
u* = 0.09, 0.027 from z*). Forecast: z*(3) at \|z*\| ≈ 0.10 (0.07 to 0.13); the path to u* = 0.04 is clear.

**What is held at M = 1 and how much it could move the answer.**
- ‖ℓ̃‖, min\|J_D\| on ∂X, J(X) and the box h: B7's margin. They are those of Theorem A(1), whose M = 3 versions need Lemma
  P(3). Each factor 10 in the margin moves ln n₀ by 2.3.
- f₁ = 487: the certified overestimate of x_Φ. At M = 3 the loops through the fast row are stronger, so f₁ is likely
  larger. The f = f₁ column moves by ln(f₁(3)/487).
- B5(1)'s own condition, B8 in arc mode (n₀ ≥ e^{14}, and e^{45} for (H8)(ii) in the light-cone gauge) and lemma 6b₁'s
  discs: stated as conditions, not added.

(M = 5 forecast: written in proof/B3_scope.md 10.2 at 03:36 UTC, before any M = 5 run.)
