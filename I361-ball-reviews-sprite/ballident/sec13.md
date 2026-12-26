## 13. The multipliers are the growing modes: Lemma I

The count of §9 to §12 is a count of eigenvalues of the monodromy M of y′ = A(θ)y on X = ℓ². A growing mode of the
physical problem is defined elsewhere, in a space of power series. This section proves that the two are the same, with
multiplicity. The definitions are those of A_all.md §2, A_all_modes.md §1, A_all_modes_second.md §1 and A_all_spacetime_review.md §5; this section only
states them in one place. The proof is complete for the true solution, with H1 of §12; the review's sketch (§7 of
[A_all_modes_cut_review2.md](A_all_modes_cut_review2.md)) used M X ⊂ D(D) from cited theorems and left "the recursion
is solvable chain by chain" unproved; both are replaced.

### 13.1 Definitions

*The physical space.* 𝒜₁ of A_all.md §2: series f = Σ f_(j,μ) u^j e^(iμθ) with odd μ and ‖f‖ = Σ|f_(j,μ)|ρ^j < ∞, that
is, ℓ¹ of the scaled coefficients f[j, μ] = f_(j,μ)ρ^j. The notes define a mode by membership in this space (A_all_modes.md
§1: "a perturbation e^(λτ)h with odd harmonics"; A_all_spacetime_review.md §5: "spherical perturbations in 𝒜_ρ"). A series in 𝒜₁ is analytic at the centre u = 0 and
converges for |u| ≤ ρ. That every mode analytic through the past light cone is in 𝒜₁, and that every member of
𝒜₁-modes is analytic through the cone, is not proved by any note: it is item 6 of the table of §7 of
A_all_spacetime_review.md ("smooth modes are analytic"). It is not proved here and not needed: the count is of the
modes in 𝒜₁, which is the definition of A_all_modes.md §1 and of Theorem M. 𝒫 = 𝒜₁ × 𝒜₁, the pairs v = (h, k) (the perturbations of Y and
of Z).

*The operator.* L of A_all_modes_second.md §1, at the true solution (Y\*, ω\*):

```math
(Lv)_h = -(2j + 1 + i\mu\omega)h + G\,I(Yh) + c\,k, \qquad (Lv)_k = -(2j + 2 + i\mu\omega)k + \tfrac{2(j + 1)}{\rho}\big[W I(Yh) + c h\big]_{j+1},
```

on coefficients (type, j, μ), μ odd, acting coefficientwise (each coefficient of Lv is a finite sum over j′ ≤ j + 1 and
an absolutely convergent sum over μ′ for v with polynomial growth). In the scaled basis (k̃ = k/s_j) it is −D − iμω + C,
with C(θ) the multiplication by the θ-dependent matrix of 12.1 in the Fourier basis.

*A mode.* A perturbation e^(λτ)v(u, θ) of the solution, τ = −ln(−t), with v ∈ 𝒫 not zero, is a **mode** at λ iff
Lv = λv (equivalently h = K(λ)h, A_all_modes.md §1, k = B_λ(W I(Yh) + c h), Lemma 1 of A_all_modes_second.md). A
**chain** at λ is v₁, …, v_m ∈ 𝒫 with (L − λ)v₁ = 0 and (L − λ)v_i = v_(i−1); a perturbation with a chain of length m
grows like τ^(m−1)e^(λτ). The **root space** 𝒢(λ) ⊂ 𝒫 is the span of all chains at λ, and the **multiplicity** of the
mode at λ is dim 𝒢(λ), when finite. A **growing mode** is a mode with Re λ > 0. (The notes before this one counted
the multiplicity of the singular point λ of 1 − K(λ) in the sense of Gohberg and Sigal. By Lemma 1 of
A_all_modes_second.md, λ − L and (λ + D₁)(1 − K(λ)) are equivalent analytic families, so the two multiplicities agree
by the invariance of the Gohberg–Sigal multiplicity under equivalence, and for the linear family λ − L it is the
dimension of the root space (Gohberg–Sigal 1971; Gohberg, Goldberg and Kaashoek, *Classes of Linear Operators* I,
Ch. XI): *quoted, not re-proved*. The statement proved below is for 𝒢(λ), which is what a physical growing mode is.)
The modes with even μ are the odd ones at λ + iω, and λ and λ + 2iω give the same modes (A_all_modes_second.md Lemma
2), so the strip −ω < Im λ ≤ ω holds each once.

*The two shifts and the others.* The modes λ = 0 (shift of θ: a rescaling of the coordinates) and λ = 1 (shift of t: a
translation of the origin of time) are exact (A_all_modes_second.md §2); λ = 2 (shift of r²) is the third exact mode
and the physical growing mode of the first solution (Theorem M of A_all_spacetime_review.md). §14 uses these three.

### 13.2 Regularity

For s ∈ ℝ let w_s(j, μ) = (1 + j + |μ|)^s and ℓ^p_s (p = 1, 2) the sequences on (type, j, μ) with w_s v ∈ ℓ^p. 𝒮 =
∩_s ℓ²_s. Since ℓ¹_s ⊂ ℓ²_s ⊂ ℓ¹_(s−2), 𝒮 = ∩_s ℓ¹_s too. 𝒫 ⊃ ℓ¹_0 (the scaled k̃ = k/s_j of a k ∈ 𝒜₁ is in ℓ¹, since
s_j ≥ (2/ρ)^(1/2) > 1, and conversely k = s_j k̃ is in ℓ¹ when k̃ ∈ ℓ¹_(1/2)). By Parseval, v ∈ 𝒮 iff v is an antiperiodic
function of θ with values in X_∞, smooth in θ into every X_b: v ∈ C^∞(ℝ; X_b) for all b (the Fourier coefficients in
X_b decay faster than any power of μ, and conversely).

**Lemma R.** (i) For p = 1, 2 and every real s, ‖C v‖_(ℓ^p_(s−1/2)) ≤ Γ_|s−1/2| ‖v‖_(ℓ^p_s). (ii) For Re λ > −1, the
diagonal operator T_λ = (λ + D + iμω)⁻¹ maps ℓ^p_s into ℓ^p_(s+1) with norm at most c_λ⁻¹, c_λ > 0. (iii) If v ∈ ℓ¹_0
(or ℓ²_0) and (L − λ)v = f ∈ 𝒮 for Re λ > −1, then v ∈ 𝒮. In particular every chain at λ lies in 𝒮, and 𝒢(λ) ⊂ 𝒮.

*Proof.* (i) By Lemma γ, |(Cv)_(i,j,μ)| ≤ Σ κ(j − j′, μ − μ′)(1 + j′)^(1/2)|v_(i′,j′,μ′)|. For the norm |x| = j + |μ| of
ℤ², Peetre's inequality with constant 1 holds: (1 + |x|)^σ ≤ (1 + |x − x′|)^|σ| (1 + |x′|)^σ for every real σ (for σ ≥ 0
it is 1 + |x| ≤ (1 + |x − x′|)(1 + |x′|); for σ < 0 it is 1 + |x′| ≤ (1 + |x|)(1 + |x − x′|)); `ball_ident_check.py
weights` checks it in balls at 4000 random points, largest ratio 1.000, and with the exponent halved (`--mutate=halfexp`)
the ratio is 11.2 and the command exits 1. Take σ = s − 1/2: w_(s−1/2)(x)(1 + j′)^(1/2) ≤ (1 + |x − x′|)^|s−1/2| w_s(x′),
since (1 + j′)^(1/2)(1 + |x′|)^(s−1/2) ≤ (1 + |x′|)^s. Young's inequality on ℤ² (p = 1, 2) gives (i). (ii) |λ + d + iμω| ≥
max(d + Re λ, |μω + Im λ|) ≥ ½(d + Re λ + |μω + Im λ|) ≥ c_λ(1 + j + |μ|), because d + Re λ > 0. (iii) v = T_λ(Cv − f)
by the coefficients' equation; Cv ∈ ℓ^p_(s−1/2) and T_λ gains 1, so v ∈ ℓ^p_s implies v ∈ ℓ^p_(s+1/2) (f ∈ 𝒮);
iterate from s = 0. ∎

### 13.3 The lemma

Fix λ with Re λ > −1 and ν = −exp(λπ/ω) (ω = ω\*). Let V = ∪_k ker(M − ν)^k ⊂ X, the generalized eigenspace of the
compact M at ν ≠ 0: finite-dimensional, by Riesz–Schauder, its dimension is the algebraic multiplicity of ν.

**Lemma I.** (a) V ⊂ X_∞. (b) Let M_V = M|_V, S = log(ν⁻¹M_V) (nilpotent, a polynomial in M_V − ν), S′ = (ω/π)S, and for
z ∈ V

```math
w_z(\theta) = U(\theta, 0)\,e^{-S\theta/\pi} z, \qquad v_z(\theta) = e^{-\lambda\theta/\omega} w_z(\theta).
```

Then v_z extends to an antiperiodic function in 𝒮 (a perturbation in 𝒫), and (L − λ)v_z = v_(S′z). (c) z ↦ v_z is a linear bijection from V onto 𝒢(λ). So 𝒢(λ) is finite-dimensional, its dimension is the algebraic
multiplicity of ν as an eigenvalue of M, and the Jordan structures of L − λ on 𝒢(λ) and of M − ν on V are the same:
the chain lengths are the same. In particular λ is a mode iff ν is an eigenvalue of M, and the multiplicities agree.

*Proof.* (a) A vector z with (M − ν)^k z = 0 is in X_∞ by induction on k: (M − ν)z ∈ X_∞ by the case k − 1, and z =
ν⁻¹(Mz − (M − ν)z) ∈ X_∞ since M X ⊂ X_∞ (12.2 (f)).

(b) Antiperiodicity. w_z(π) = M e^(−S)z = ν e^S e^(−S)z = νz = ν w_z(0), since M e^(−S)z = ν e^S e^(−S) z on V. Then
v_z(π) = e^(−λπ/ω)νz = −z = −v_z(0). The extension to ℝ by v(θ + π) = −v(θ) is smooth: on [0, π] w_z is smooth into
every X_b (12.2 (d): w_z′ = A w_z − ω⁻¹ w_(S′z) and the equation iterated, with C ∈ C^∞ in operator norm, Lemma γ),
and every derivative matches at π and 0 up to the factor ν: A(π) = A(0) and w_(z′)(π) = ν w_(z′)(0) for every z′ ∈ V. So v_z ∈ C^∞(ℝ; X_b) for all b and v_z ∈ 𝒮 (13.2).
The Jordan relation: w_z′ = A w_z − (U(θ, 0)e^(−Sθ/π) S z)/π, hence

ω(A − ∂_θ) w_z = (ω/π) U(θ, 0) e^(−Sθ/π) S z = w_(S′z),

and (L − λ)(e^(−λθ/ω)w) = e^(−λθ/ω) ω(A − ∂_θ)w (L = ω(A − ∂_θ) on functions, with ω∂_θ ↔ iμω; one computes
L(e^(−λθ/ω)w) = e^(−λθ/ω)[ω(A − ∂_θ)w + λw]). So (L − λ)v_z = v_(S′z). S′ is nilpotent on V, so v_z ∈ 𝒢(λ).

(c) *Injective:* v_z(0) = z. *Onto.* Let v₁, …, v_m be a chain at λ (every vector of 𝒢(λ) is a combination of chain vectors, and every chain vector
v_i is the top of the chain v₁, …, v_i, so it is enough to treat the top v_m). By Lemma R, v_i ∈ 𝒮. Put
w_i = e^(λθ/ω)v_i, so that w_i(θ + π) = νw_i(θ) and w_i′ = A w_i − w_(i−1)/ω (w_0 = 0). Then W = (w₁, …, w_m) is a classical solution in
X^m of W′ = (A ⊗ 1 − N/ω)W, where N is the nilpotent shift (NW)_i = w_(i−1); N commutes with A ⊗ 1. The Hermitian part of
−N/ω is bounded by 1/ω, so the energy estimate of 12.2 (e) holds with the rate (γ²/4 + 1)/ω, and the classical solution
with the initial value Z = W(0) ∈ X_∞^m is unique. The function e^(−Nθ/ω)(U(θ, 0) ⊗ 1)Z is a classical solution with the
same initial value (12.2 (d); N commutes with A), so

W(θ) = e^(−Nθ/ω)(U(θ, 0) ⊗ 1)Z, that is w_i(θ) = U(θ, 0) Σ_(l≥0) (−θ/ω)^l/l! z_(i−l), z_i = w_i(0).

Quasi-periodicity W(π) = νW(0) reads (M ⊗ 1)Z = ν e^(aN)Z with a = π/ω, that is
(M − ν)z_i = ν Σ_(l≥1) (a^l/l!) z_(i−l). So (M − ν)z₁ = 0 and, by induction on i, (M − ν)^i z_i = 0: every z_i ∈ V. On V,
M = νe^S, so e^(S⊗1)Z = e^(aN)Z, where S ⊗ 1 and aN are commuting nilpotent operators on V^m. Then e^T Z = Z for T = S ⊗ 1
− aN, and e^T − 1 = Tφ(T) with φ(T) = Σ T^k/(k + 1)! invertible (T is nilpotent), so TZ = 0: S z_i = a z_(i−1), that
is z_(i−1) = S′z_i (S′ = S/a = (ω/π)S). Hence z_(m−l) = S′^l z_m, and

w_m(θ) = U(θ, 0) Σ_l (−θ/ω)^l/l! S′^l z_m = U(θ, 0) e^(−S′θ/ω) z_m = U(θ, 0) e^(−Sθ/π) z_m = w_(z_m)(θ),

since S′/ω = S/π. So v_m = v_(z_m) and 𝒢(λ) = {v_z : z ∈ V}.

Jordan structure: (L − λ)v_z = v_(S′z) and S′ = (ω/π)log(ν⁻¹M_V) has, on V, the same chain lengths as M_V − ν = ν(e^S − 1) = νSφ̃(S) (φ̃ invertible): the kernels of the powers are those of S^k. ∎

*Check* (`ball_ident_check.py jordan`). Planted systems y′ = ((a + iκ)·1 + f(θ)N)y with N nilpotent of size n, f = f₀ + 2f₂cos 2θ, on odd harmonics |μ| ≤ 13, ω = 5/2 and 7/3: the exact ranks over ℚ (real embedding of the complex matrices) of (L − λ)^k, λ = ωa, k = 1 … n + 1, against the numerical ranks of (M − ν)^k with M integrated by an ODE solver (DOP853, rtol 10⁻¹³) and ν = −exp(λπ/ω): n = 3, f₀ = 1: nullities 1, 2, 3, 3 on both sides (one chain of 3); n = 3, f₀ = 0: 3, 3, 3, 3 (three eigenvectors; the truncation does not break it); n = 4, κ = 3: 1, 2, 3, 4, 4. `--mutate=nu` (ν = −exp(λπ), the 1/ω lost) and `--mutate=sign` (ν = +exp(λπ/ω)) give M − ν invertible, the partitions differ, exit 1.

### 13.4 The exact modes, and what the count covers

The three exact modes of A_all_modes_second.md §2 are in 𝒮, hence in 𝒫: (h, k) = (iμωY, iμωZ), (G, (2j + 2 +
iμω)Z) and (∂_uY − ¼ζ̃G, ∂_uZ − ½ζ̃∂_uW) with ζ̃ = (1 + ω∂_θ)⁻¹Y₀², whose coefficients are those of Y, Z, G, W times
polynomials in (j, μ), finite by Lemma Mom (the coefficient of u^j of ∂_u f is (j + 1)f_(j+1)/ρ in the scaled form).
They are eigenvectors of L, so by Lemma I −1, −e^(π/ω\*) = −2.1128 and −e^(2π/ω\*) = −4.4639 are eigenvalues of M, of
multiplicity at least 1.

**What the identification gives.** Both directions hold, so no mode is lost in either direction. A mode of the physical
problem in 𝒫 (analytic at the centre and across the cone, in ℓ¹ of the scaled coefficients) is an eigenvector of M in
X, and an eigenvector of M in X is a mode in 𝒫 (it lies in 𝒮 ⊂ ℓ¹). The multiplicities agree. So a count of the
eigenvalues of M with |ν| > e^(Re λ₀π/ω) is a count of the modes at Re λ > λ₀ with multiplicity, in the strip
−ω < Im λ ≤ ω. **No claim of completeness is made**: that the perturbations of the physical problem that grow are
spanned by these modes (a spectral decomposition of the linearized flow), and Theorem M, which carries the statement from
D = ∞ to large finite D, are separate.

**What changes in the sketch of the review.** (1) The review took M X ⊂ D(D) from Tanabe–Sobolevskii; here M X ⊂ X_∞
(12.2 (f)). (2) "The recursion is solvable chain by chain" is proved by the explicit w_z (the surjectivity, which also
gives the Jordan structure and not only the dimension). (3) The review's M̃ = −e^(−λπ/ω)M with the eigenvalue 1 is the
same as the statement with ν = −e^(λπ/ω). (4) The review's remark that the scaling k/s_j is a similarity on D(D^∞) is
used implicitly: 𝒮 and X_∞ are invariant under it.
