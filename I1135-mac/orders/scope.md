**Item 12 scope: Proposition 3 (iii), the WKB orders past the first.** Size: medium, about 8 h, so per t5's rule I post this and go on without waiting. It shortens Appendix A's Proposition 3 row (FORMAL.md row 7): "the orders past the first" and "the size of δb and δc" leave its given column. Uniformity in n, the step from a regular solution to bounded terms of the expansion, and the factor of about 40 in (i) stay.

**Setting.** h = n^(−1/2). At each point (x, θ) the background is a formal series in h: p and m with no h⁰ term, b = 1 + O(h³), c = 1 − h²F(θ)²(1 − x²) + O(h³). Proposition 1's background (p = ε^(1/2)P, b = 1 + O(ε²), c = 1 − εG₁ + O(ε²)) has this form. The perturbation is δp = e^(−nΦ) Σ_j h^j U_j(x, θ), and δm, δb, δc the same with V_j, B_j, C_j: every order of h, not only the even ones. "Solves the linearized equations at every order" means that h²e^(nΦ)δE_i, a series in h, is zero at every point of 0 < x < 1, for eq:E12 (two equations), eq:E3 and eq:E4.

**Targets** (`DSS/Proposition3Orders.lean`).
1. `lowest`: let j₀ be the lowest order with (U_j, V_j) ≠ 0 somewhere. Then V_{j₀} = A(1 − x)/(1 + x) with A = U_{j₀}, A solves eq:transport, and B_j = C_j = 0 for j ≤ j₀ + 2. At j₀ = 0 this is Proposition 3's "only if" with every order of the series kept, and it gives δb and δc of size h³e^(−nΦ) = ε^(3/2)e^(−nΦ), the size the paper states and row 7 takes as given.
2. `no_fast_mode`: let F be continuous and n > 2. If at every order j the term e^(−nΦ)(U_j − V_j) of δp − δm is bounded near x = 0 on every characteristic, then U_j = V_j = B_j = C_j = 0 on 0 < x < 1 for every j. Proof: at the lowest order, target 1 and `consequence_iii` give A = 0, against the choice of j₀.

**Plan.**
- eq:E12 written like eq:E3 and eq:E4 (every term on the left), their linearizations lin1 and lin2 with `hasDerivAt` proofs, as `Proposition3.lean` does for E3 and E4.
- The four series S_i: one expression per equation over any commutative ℝ-algebra, with X standing for h. At real h ≠ 0 it is h²·lin_i at n = 1/h² (`field_simp; ring`), and an algebra map takes the series in ℝ[[X]] to that value for polynomial truncations.
- B and C vanish to order j₀ + 2 by induction on the order: at order k the coefficient of B_k in S2 is 1 − xΦ′ = −x²/(1 − x²) ≠ 0, and of C_k in S1 it is −xΦ′ ≠ 0; the sources are U and V below order k − 2 and B, C below k. A term that vanishes on the open strip has zero derivative there.
- With U = X^(j₀)Û, the coefficients j₀ and j₀ + 2 of S3 and S4 are T30, T40, T31 and T41 of `Proposition3.lean` with A = U_{j₀} and a₁ = U_{j₀+2} (the h¹ coefficient of c is 0, so U_{j₀+1} does not enter). `leading_B` and `solv_identity` give target 1. A prototype of the coefficient j₀ + 2 compiles.

**Controls**, false statements proved false:
- target 2 at n = 2. The free wave at F = 0, s = 0 (U₀ = x/(1 − x), V₀ = x/(1 + x), every other term 0) solves every order exactly, and its fast mode e^(−2Φ)(U₀ − V₀) is 2, bounded;
- target 2 with boundedness at order 0 only, using the same wave moved to order 1;
- the order-(j₀ + 2) identity with b = 1 + O(h²);
- B_{j₀+2} = 0 with p = O(1).

**Review and check.** Review files `MustFail1135zr…` and `Axioms1135zr`. The independent check is sympy. It derives the linearized equations from eq:E12–E4 by its own differentiation (not from lin_i) and inserts truncated sums to order 6. It expands in h and solves order by order, with a generic background: B, C start at h³, the order-2 combination is −2/(1 + x) times the defect, the two controls' waves solve every order, and the identity changes with b = 1 + O(h²). It shares with the Lean only the transcription of eq:E12–E4 from the paper.

**What Mathlib lacks:** nothing that makes the item larger; the work uses the `PowerSeries` ring, `X_pow_dvd_iff` and `coeff_X_pow_mul'`.

**Reading kept as given:** "a regular solution" read as "every term of its WKB series is bounded at the centre at fixed n". The paper flags that reading itself ("If the regularity of a solution at the centre carries over…").
