**Scope: row 15, Lemma B6′ in full (the existence of the solution, U's structure, the bound on r′)**

Mathlib has no theory of regular singular points, and this route does not need one. When 𝓣₀ is diagonalizable and the spread ρ of its eigenvalues' real parts is below 1, the singular part becomes integrable once conjugated by t^{𝓣₀}. Then every step is a linear Volterra equation with a kernel bounded by c s^(−ρ), and no Frobenius series is needed.

Hypotheses:
- V is a finite-dimensional complex space.
- 𝓣₀ = Σᵢ λᵢPᵢ, where the Pᵢ are idempotents with PᵢPⱼ = 0 for i ≠ j and ΣPᵢ = I. This is 𝓣₀ diagonalizable.
- a ≤ Re λᵢ ≤ a + ρ, with 0 ≤ ρ < 1 and a ≥ 0.
- 𝓣₁, 𝓠, 𝓡, 𝓢 are continuous on [0, t₀], t₀ < 1, and bounded by B. They may depend on n.

The paper's values put these hypotheses in place. Its eigenvalues are distinct, ρ < 0.02 and a ≈ ⟨F²⟩ − 1 ≈ 2.7 (lines 1185–1187 and 498). These are *numerical evidence* from `lightcone_exponents.py`, so applying the lemma to the M-harmonic model is *conditional* on them.

| part | statement | new Lean |
| --- | --- | --- |
| (a) | Linear Volterra equation x = f + Lx on C([0, T], E), with ‖(Lx − Ly)(t)‖ ≤ ∫₀ᵗ c₀τ^(−ρ) B(τ) dτ for every increasing bound B of ‖x − y‖: one solution, ‖x‖ ≤ 2e^{2g}‖f‖ with g(t) = c₀t^(1−ρ)/(1−ρ). The proof weights by e^{−2g} (Bielecki), which makes L a contraction with q = ½ for any c₀. | ~250 lines |
| (b) | t^{𝓣₀} = Σ t^{λᵢ}Pᵢ, its derivative and inverse, and ‖τ^{−𝓣₀}X s^{𝓣₀}‖ ≤ κ²τ^{−(a+ρ)}s^a‖X‖ for s ≤ τ ≤ 1, with κ = Σ‖Pᵢ‖. Then U = t^{𝓣₀}W with W = I + ∫₀ᵗ s^{−𝓣₀}𝓣₁s^{𝓣₀}W solves tU′ = (𝓣₀ + t𝓣₁)U exactly. W⁻¹ comes from its own equation, and ‖W − I‖ ≤ C t^(1−ρ). | ~350 lines |
| (c) | Ξ, the propagator of v′ = 𝓢v. v = Ξ∫₀ᵗ Ξ⁻¹𝓡a. r solves r = ∫₀ᵗ e^{−nψ}U⁻¹𝓠v, which is (a) again. So (a, v) solves the system exactly with a = e^{nψ}U(k + r). From (b), ‖r′(τ)‖ ≤ k₀e^{−nψ(τ)}∫₀^τ e^{nψ(s)}s^(−ρ) ds (‖k‖ + sup‖r‖), which is `remainder_bound`'s hypothesis, now proved. Hence sup‖r‖ ≤ C‖k‖/n and ‖v‖ ≤ C e^{nψ}t‖k‖/n, with one C for every n ≥ 1, k, and 𝓣₁, 𝓠, 𝓡, 𝓢 within B. | ~400 lines |

Not in scope:
- the block splitting into fast and slow components, which is the lemma's premise;
- the eigenvalue facts above;
- Lemma B6(M).

Review: Axioms and MustFail files with the usual controls. Planned controls:
- the 2×2 example below, where W − I is not O(t);
- the Volterra lemma without its weight, on an interval where L is not a contraction;
- ρ = 1, where ∫₀ s^(−ρ) diverges.

Independent check: mpmath on a sample system with two fast and two slow components and ρ = 0.3, chosen larger than the paper's ρ so that the effect shows. It integrates the ODEs directly, not the Volterra form, and checks that ‖W − I‖/t^(1−ρ) and n·sup‖r‖/‖k‖ stay bounded. Mutations must fail: the e^{nψ} weight dropped, ℓ(0) = 1, and ρ ≥ 1.

**Expected finding, to confirm in Lean and mpmath.** The proof's step (3) writes U(t) = t^{𝓣₀}(I + O(t)). For ρ > 0 this is false in general. Take 𝓣₀ = diag(0, ρ) and 𝓣₁ = E₂₁. Then U = [[1, 0], [t/(1 − ρ), t^ρ]] solves tU′ = (𝓣₀ + t𝓣₁)U. Every fundamental matrix is UC with C constant, and t^{−𝓣₀}UC = [[1, 0], [t^(1−ρ)/(1 − ρ), 1]]C, which is I + O(t) for no C. The true forms are (I + O(t))t^{𝓣₀} (Frobenius) and t^{𝓣₀}(I + O(t^(1−ρ))). The proof's conclusion, that U⁻¹(𝓠𝓡)U is O(t^(−ρ)), holds with either. Proposed text, if confirmed: "With $U(t) = t^{\mathcal T_0}(I + O(t^{1-\rho}))$". In the appendix table's row, "$U = t^{\mathcal T_0}(I + O(t))$" would change the same way, or leave the row once the row is closed.

The smallest statement that closes the row is (a)–(c) as above. If (a) runs long, the fallback is (b) and (c) with the solution's existence taken as a hypothesis. That fallback leaves only existence open.

Estimate: 16–24 h, under the 3-day bound, so I take row 15 now and Proposition 3's uniformity in n after it. ETA 2026-12-04 14:00 UTC. Branch `wip/i1135-b6p`, on `wip/i1135-stepv3` (a695b84b) until main has it; raw `I1135-mac/b6p/`.
