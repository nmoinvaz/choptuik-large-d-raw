# REPORT: independent review of the shift by two and of the tensor rule at D = infinity (#1330, P13)

Written 2026-12-26 on the sprite, branch `wip/i1330-shift-review` (from e677f89bc). Start 09:19 UTC (`start.txt`).

## Verdict

| claim | stands? |
|---|---|
| 1. proposition | **Yes**: the identity holds by a second route (series in t and s, exact modulo 2^61 - 1, no jets). The rate statement needs test rate not congruent to -1 (mod i omega): there the gauge integral has a pole (F5) |
| 2. converse | **Formal series: yes. Convergent series (modes): not proved.** "Proved" overreaches. Every lambda has a formal solution, so convergence decides the spectrum (F1). A compact-perturbation (analytic Fredholm) sketch closes Re lambda > 0; the forward direction is not closed (F2) |
| 3. tensor rule | **Yes at D = infinity, fixed l, tensor-type.** Not for l of order D (the limit operator changes), not "every gravitational wave" (vector and scalar types are not treated) |

Ranked findings (W wrong statement, G gap in the argument, T wording). Details in `proof/A_all_modes_shift_review.md`.

| # | rank | finding |
|---|---|---|
| F6 | W | "The two coordinates of the curve give the shift of t": they map to zero up to the shift; the shift comes from the free constant of a. Image of the test eigenvector at -1 is proportional to kappa to 9e-7 |
| F1 | G | converse has no spectral content for formal series; convergence in \|u\| < rho is the content and is "not examined" |
| F2 | G | converse closes for Re lambda > 0 by analytic Fredholm (sketch); forward direction loses a derivative |
| F3 | G | the tensor note's "each lambda_t is a spherical rate minus 2" uses the forward direction and ignores multiplicity |
| F4 | G | the map has a kernel (constant, two translations), so multiplicities agree only off rates 1, 2; test spectrum has 0 and -1 twice mod i omega |
| F5 | G | gauge integral a0 = -sigma int kappa f dt resonates at test rate -1 (pole in the self-similar model; the zero harmonic of kappa f is 2e-6 against 4.3 on solution 2) |
| F7 | T | "This is proved below" |
| F8 | T | "every gravitational wave decays" covers tensor-type waves only |
| F9 | T | footnote [^KI] of the tensor note: Eq. (5.3) of hep-th/0305147 is stated in vacuum |

Also, from step 2: with R_mn = k0 d_m phi d_n phi and phi = nu P the limit is c_s = sigma kappa^2 c, sigma = k0 nu^2, and P_s = D^2 P, no rescaling of phi
with n. The dropped 1/n terms are listed in the note, section 1; they contain 2 s P_ss/n, so the limit is a singular perturbation at the light cone and is not
uniform in the power j. A rate of order 1 does not change that. Linearize-first and limit-first give the same formal linear equations.

## Proposed diffs for the author's files (not applied)

```diff
--- proof/A_all_modes_shift.md
-two units up (#361, #1330)
+two units up, for formal series (#361, #1330)
-Let φ be an echoing solution ... and every spherical mode arises this way, apart from the rates 1 and 2 (mod iω). This is *proved* below.
+... every spherical mode that is a formal power series in s arises this way, apart from the rates 1 and 2 (mod iω). This is *proved* below
+for formal series; for convergent series (the modes) it is a sketch for Re λ > 0 ([A_all_modes_shift_review.md](A_all_modes_shift_review.md)).
-The two coordinates of the curve in its plane are test fields of rate −1 and give the shift of t, λ = 1.
+The two coordinates of the curve in its plane are test fields of rate −1 and map to zero up to the shift of t, which comes from the free constant of a.
-## 3. Gravitational waves on the higher solutions
+## 3. Tensor-type gravitational waves on the higher solutions
-- **Solutions 1 to 5** (*numerical evidence*): every gravitational wave decays at D = ∞.
+- **Solutions 1 to 5** (*numerical evidence*): every tensor-type wave (l ≥ 2) decays at D = ∞. Vector and scalar types are not treated.
--- proof/A_all_modes_tensor.md
-Their tensor equation is for a vacuum or matter background with no tensor source; this note re-derives the form it needs.
+Their Eq. (5.3) is stated in vacuum; for a scalar-field background the equation is the brute-force check of section 1 (also
+`mode_shift_review.py tensor`, tori n = 3, 4, 5 and S³).
```
