# Derivation of the majorant along γ′ and the bridge, M = 3 (#364, second implementation)

Written from proof/B5_inner.md 1 to 4, B_chain.md 2, 8, 16, 17, J1_lemma.md 3, B3_scope.md 13 to 15 and J1_M3.md. Source lines
are `file:line` of the worktree at 37d7232de. The code is `solver/proof/j1_h2_second.py`; every formula below that the code
uses is checked there against `b5_system.Model` (an oracle that shares no code with it).

Notation. M = 3. Odd harmonics μ ∈ {−3, −1, 1, 3} (4), even ν ∈ {−4, −2, 0, 2, 4} (5). State Y = (P, Φ, C, ϑ) (4 + 4 + 5 + 5).
s_μ = iμω, D = 1 + s, D₂ = 2 + s. [a b] is the convolution projected on the result's set (odd × even → odd, odd × odd → even,
even × even → even). 𝒞X = [CX] (4 × 4), ℬ = [[CΘ]·], Θ = ϑ + [PP]/2, E₀ = [PP]/2. W = Y_out − Y_in, ε = 1/n, τ = ε/z.
m_P = m_C = m_ϑ = 1, m_Φ = |z|, x_j = n|W_j|/m_j.

## 1. The field, row by row

**1.0 The exact field** (B5_inner.md:99 to 131, Lemma 1; 1.3 at :120 to 132). With 𝓜 = I − τ𝒞², 𝓔 = 𝒞(I − εD) + ε(1−ε)z ℬ,
ε′ = ε(1−ε):

    P_z = Φ/(2z)
    Q   = 𝓔⁻¹(𝓜Φ + DP − ε′𝒞ℬP),   A₂ = −zD₂Q + (1−ε)zℬP,   S = 𝒞Φ + A₂
    Φ_z = 𝓜⁻¹[𝓔 S/(2z²) − 𝓜_zΦ + 𝓔_zQ − (D − ε′𝒞ℬ)Φ/(2z) + ε′𝒞_zℬP + (1−ε)𝒞(εℬ_z)P]
    C_z = (1−ε)[CΘ]/2,   ϑ_z = −(1+ε)ϑ/(2εz) + Ξ
    εΘ_z = h/(2z), h = Ê − (1+ε)Θ + εz([ΘÊ] − (1−ε)[ΘΘ]), Ê = E₀ + εz[QQ]/2
    Ξ = (−E₀ + z[QQ]/2 − [PΦ])/(2z) − ([E₀ϑ] + [ϑϑ])/2 + (ε/2)([ΘΘ] + (z/2)[Θ[QQ]])

Written with εΘ_z = h/(2z) no 1/ε appears. `field_exact` (j1_h2_second.py) implements it for any M by index sets and equals
`b5_system.Model.f_eps` to 1.5×10⁻⁴⁴ at M = 3 with ϑ ≠ 0 (`check`, field).

**1.1 P row** (B5_inner.md:179 to 190). W_P,z = W_Φ/(2z) exactly (both P_z = Φ/(2z)). Along the path
|W_P(s)| ≤ |W_P(0)| + ∫|W_Φ|/(2|z′|) ds′, so x_P(s) = x_P(0) + ½∫ x_Φ ds′. Kernel 1 (no decay). Forcing 0. This is the
P ← Φ entry of L (B5_inner.md:357, Z/2) written along γ′.

**1.2 Φ row.** W_Φ,z = W_Φ/(2z²) + [G⁰(Y_out) − G⁰(Y_in)] + [Δ_ε(Y_out) − Δ_ε(Y_in)] + r_Φ (B5_inner.md:188), where
G⁰ = f⁰_Φ − Φ/(2z²) and Δ_ε = f^ε_Φ − f⁰_Φ.
* *Fast term and kernel.* (e^{1/(2z)}W_Φ)′ = e^{1/(2z)}R, so
  W_Φ(s) = e^{1/(2z₀) − 1/(2z)}W_Φ(0) + ∫e^{1/(2z′) − 1/(2z)}R z′_s ds′ and the kernel is
  |K(s, s′)| = exp((h(s′) − h(s))/2), h(s) = Re(1/z(s)) (code: the damping `dmin`). On the ray z = re^{iα}, α = π/2 + κ:
  h = −sin κ/r, h′ = sin κ/r² > 0, damping h′/2 = sin κ/(2r²) (decay). On the spiral ρ = t e^{−cθ}, θ falling from α to 0:
  ds = ρ√(1+c²)|dθ|, h = cos θ/ρ and dh/ds = (sin θ − c cos θ)/(ρ²√(1+c²)). It is negative (growth) where tan θ < c: the weakly
  damped end of the spiral. (Checked by finite differences in `check`.)
* *Main part.* G⁰ is the ε → 0 rate (Lemma 2, B5_inner.md:134 to 153): G⁰ = (𝒞² − I)Φ/(2z²) + 𝒞(ℬ₀P − D₂Q₀)/(2z) +
  [C₀′Q₀] − DΦ/(2z), Q₀ = 𝒞⁻¹(Φ + DP), ℬ₀ = [[CE₀]·], C₀′ = [CE₀]/2. It does not depend on ϑ. With C = δ + zCt,
  (𝒞² − I) = zCt_op(𝒞 + I), so zG⁰ = Ct_op(𝒞 + I)Φ/2 + 𝒞(ℬ₀P − D₂Q₀)/2 + z[C₀′Q₀] − DΦ/2: no negative power of z. The
  gains are γ_FP, γ_FF, γ_FC = |∂(zG⁰)/∂(P, Φ, C)|, entrywise upper bounds of the AD Jacobian over a cell and the state ball
  (Y_N(cell) + lemma S's tube + the bootstrap ball r_w). The mean value theorem along the segment [Y_in, Y_out] ⊂ ball gives
  |G⁰(Y_out) − G⁰(Y_in)| ≤ (1/|z|)Σ_j γ_j|W_j|, and with |W_Φ| = x_Φ|z|/n the Φ ← Φ term is γ_FF x_Φ/n and the P, C terms
  are γ x/(n|z|).
* *ε-part.* ΔΔ_ε over the same ball: Schwarz in τ and Cauchy in the state (B5_inner.md:333 to 340): with
  G = sup|z f^{τz}_Φ| over the polydisc (radius ρ = 0.01, Φ̃ = Φ/z) and |τ| = τ₁ = 0.01, ℓ = 4Gτ₀/(ρτ₁), τ₀ = e^{−0.6 ln n}
  (= sup ε/|z| for |z| ≥ r_n). `g_exact` computes z f_Φ without division by z (equal to `field_exact` to 5×10⁻⁹⁴). The code
  fixes G ≤ G_IN = 100 and checks it on every cell (the largest value met is 7.5 on the sector); ℓ = 1.6×10⁻¹⁵ from G_IN. It is in the
  code so that no row is missing; it moves no gain in the first 14 digits.
* *Forcing r_Φ = Δ_ε(Y_in) (Lemma 3, B5_inner.md:198 to 240).* I do not transcribe Lemma 3's formula. z r_Φ/ε =
  (f(τ) − f(0))/τ ∈ ∂_τ f over the τ-disc, f(τ) = Φ_z(τz). ∂_τ f = 𝓜⁻¹(𝒞²f + ∂_τK), K the bracket above. The only O(1/z²)
  cancellation (Y_in solves the ε = 0 system) is S/(2z²) = Q₀′: I take it from the series, S₀/(2z²) with S₀ the polynomial
  𝒞Φ + A₂⁰ divided exactly by z² (the two lowest coefficients are structural zeros), and its τ-dependence from
  ∂_τ(S/(2z²)) = −(D₂q₁ + ℬP)/2, q₁ = ∂_τQ/z = 𝓔⁻¹{−𝒞²Φ̃ − (1−2ε)𝒞ℬP + (𝒞D − z(1−2ε)ℬ)Q}. R_Φ,μ = |∂_τ f_μ| (upper bound,
  per harmonic). Checked against `b5_system` (f_ε − f₀)z/ε at ε = 10⁻⁴⁰: 8 digits, all four harmonics (`check`).
* *Majorant row.* With y = x_Φ|z|:  y′ = −(h′/2)y + (1/|z|)[γ_FF y + γ_FP x_P + γ_FC x_C + ℓ-terms + R_Φ].

**1.3 C row.** W_C,z = (1−ε)·½(mean-value Jacobian of [CΘ])·(W_P, W_C, W_ϑ) − (ε/2)[C_in E₀,in], exact (ϑ_in = 0, so
C_in′ = [CE₀]/2 at ε = 0 and the (1−ε) factor only lowers the gain). Gains γ_CP, γ_CC, γ_Cϑ = |∂(½[C(E₀ + ϑ)])/∂(P, C, ϑ)|
(B5_inner.md:321). Forcing R_C = |[CE₀]|/2 (B5_inner.md:324). There is no ε₀(γ+1) term here: B5's L carries one
(B5_inner.md:358) because it evaluates the ε-rate at Y_out; the mean value form above needs none. Majorant row:
x_C′ = γ_CP x_P + γ_CC x_C + γ_Cϑ x_ϑ + R_C.

**1.4 The b-mode (ϑ) row.** W_ϑ,z = −(1+ε)W_ϑ/(2εz) + Ξ(Y_out), kernel |K| = (ρ(s′)/ρ(s))^{(n+1)/2} on a path along which
|z| does not decrease (B_chain.md:1271). With |zΞ(Y_in)| ≤ T_F and dρ/ds = sin φ (1 on the ray, c/√(1+c²) on the spiral):
∫(ρ′/ρ)^{(n+1)/2}T_F/ρ′ ds′ ≤ 2T_F/((n+1) sin φ). So x_ϑ(s) ≤ x_ϑ(0) + 2T_F/sin φ (the start term decays). The Lipschitz term
(Ξ(Y_out) − Ξ(Y_in)) adds 2εΛ_ϑ·max x/sin φ with Λ_ϑ = 2G_Ξ/ρ (Cauchy); it is ε₀·10²⁶ smaller than x_ϑ and is
checked a posteriori (`check`), not fed back. T_F = |zΞ(Y_in)| = |(−E₀ + z[QQ]/2 − z[PΦ̃])/2 + O(ε)|, per ν, no cancellation.

**1.5 The quadratic rest.** F′ (B_chain.md:1274) keeps second-order terms over the ball 2x ≤ XBALL. Here every Jacobian is the
enclosure over the whole ball of radius r_w around Y_in, so the mean value theorem needs no rest. The ball must contain
the segment: 2εx_j m_j ≤ r_w along the path (checked a posteriori; r_w = 10⁻²⁰, the largest 2εx is ≈ 10⁻²⁸ at ln n = 82).

## 2. The majorant along γ′ and the continuity argument

γ′(t): ray z = re^{iα}, r from z₀ = 0.002 to r₁ = t e^{−cα}, then ρ = t e^{−cθ}, θ: α → 0, t real. Unknown
u = (x_P (4), y (4), x_C (5)); the system of 1.1 to 1.4 is u′ = A(s)u + f(s), with A Metzler (off-diagonal ≥ 0: every entry
is an absolute value) and f ≥ 0. On a cell (box z_b, |z| ≥ r_min, length ℓ exact, damping ≥ d_min, gains = suprema over the cell)
replace A, f by their cell bounds: Ā ≥ A entrywise on the off-diagonal, d̄ = d_min on the y diagonal. By Kamke's comparison
for Metzler systems u(s_{i+1}) ≤ e^{Āℓ}u(s_i) + ∫₀^ℓ e^{Ā(ℓ−τ)}f̄dτ, and the augmented 14 × 14 matrix exponential gives it
(arb_mat.exp). The integral equation form of u is the Volterra system of J1_M3.md 1 with the path-ordered kernel.

*Continuity (F′, B_chain.md:1269 to 1281, proof at M = 3).* Let s* = sup{s: |W_j| ≤ 2x_jm_j/n up to s}. s* > 0 since the start is
below x. On [0, s*] the state lies in the ball, so 1.1 to 1.4 hold with the cell gains and u_W := n|W|/m satisfies the Volterra
inequality u_W ≤ b + L u_W with the same positive kernel, hence u_W ≤ x (comparison for positive Volterra operators), x < 2x.
So s* is the end. Differences from the M = 1 text:
* the dimension of the state (13 instead of 7) enters nowhere (no Lemma Π, see 5);
* sin φ = c/√(1+c²) with c from 0.005 to 0.23: the term 2T_F/sin φ is larger (1600 at c = 0.005) but it only enters the C row;
* **(H8)(i) is not available at M = 3 as written** (5, item A).

## 3. The start

B5(1) at the fixed edge (B5_inner.md:381 to 418) gives |W_j(z)| ≤ x_j m_j/n on 𝒲⁺(Z_e), Z = z₀/cos κ = 0.0020935, from the
super-solution b + Lx < x, b = F + δ, δ = (1, 200, 10, 20) for (P, Φ, C, ϑ) (B3_scope.md:1796, borrowed from M = 1; A4 of 15.4 says B5(3)'s
own (H8)(ii) is not written). L is the table of B5_inner.md:351 to 360 with f₁ = 1/(a − sin κ Z), f₂ = 1/(a − 2 sin κ Z),
a = sin κ/2, built per harmonic from the sector sups of this code (polar cells, r from 0 to Z, 0 ≤ θ ≤ α, all in D). The strict
inequality is verified in arb. The sector cells contain z = 0: nothing in the code divides by z (Ct, Φ̃, S₀/(2z²) are exact
polynomial shifts, τ replaces ε/z).

## 4. The real axis in the label frame

On real z the secant system for W is the system of lemma L (B_chain.md:107 to 207) with the mean-value Jacobian over the ball of
radius pad (state ball r_w = pad). 𝒢 = J_F(0) (4 × 4), 𝒢 = VΛV⁻¹, ã = (Vz^Λ)⁻¹e^{1/(2z)}W_Φ, then
ã′ = z^{−Λ}V⁻¹((J_F − 𝒢)/z)Vz^Λ ã + z^{−Λ}V⁻¹e^{1/(2z)}[(J_PW_P + J_CW_C)/z + E_Φ + r_Φ]. With û_P = e^{1/(2z)}|W_P|,
û_C = e^{1/(2z)}|W_C| the slow rows are û_P′ ≤ −û_P/(2z²) + |Vz^Λã|/(2z) and
û_C′ ≤ −û_C/(2z²) + γ_CP û_P + γ_CC û_C + e^{1/(2z)}(γ_Cϑ x_ϑ + R_C)ε. The system (a, û_P, û_C) is Metzler again; the
damping 1/(2z²) is exact and no Grönwall exponent ∫g is formed. Cells of relative width 0.4 %; the physical bound is
e^{−1/(2z)} times the label variable, bounded inside the cell by the undamped companion system. The bridge reaches z where
2ε x′ ≤ pad fails. I do not use J1_lemma's L_J (Cauchy in the state for the Jacobian's variation): the Jacobian is enclosed
over the pad ball directly.

## 5. Steps the notes prove only at M = 1: what holds at M = 3

**A. (H8)(i), F′(c) (B_chain.md:1272).** *Fails as certified.* F′ needs Y⁺_out analytic on {|z| ≤ Z_B, 0 ≤ arg z ≤ α}. At
M = 1 that is B8's full mode (Lemma D′, ρ_max = Z_B). At M = 3 B3_scope.md:1774 to 1850 (15.1) certifies the arc mode only:
|x| ≤ n^γ, γ = 0.3, that is |z| = |x|²/n ≤ n^{−0.4} = e^{−32.8} at ln n = 82. The path needs |z| ∈ [0.002, 0.00855].
B3_scope.md:1693 to 1735 (14.1): the full mode closes at ln n ≥ 180 (bound; sampled 158.9) with ρ_max = 0.0035, which is below u*. So
(H8)(i) on γ′ is neither certified at ln n = 82 nor reaches 0.00855 at 180. What the argument really uses is continuation of Y_out
along γ′: the M-model's vector field is analytic near Y_in(z) + ball for z ≠ 0 (𝓔, 𝓜 invertible: 𝓔 = 𝒞 + O(z), the code
inverts them on the ball), so continuation exists while the bound holds, which is what s* measures. I use that and mark it
*conjecture* until a reader confirms that the monodromy of the continued solution around the singular set of the outer system
({x = ±1}, z = 1/n) does not enter: the path stays at |z| ≥ 0.002 ≫ 1/n.

**B. B5(1) at the edge z₀ and (H8)(ii).** B5(1)'s super-solution exists at M = 3 (Perron 0.8537, strict inequality verified in arb with this
code's sups). δ_Φ = 200 holds for ln n ≥ 65.4 (B3_scope.md:1856: T_Φ = 181.4 + certified R_Φ). δ_C = 3.727, δ_ϑ = 7.455 are below the borrowed 10, 20; δ_P < 10⁻⁶. B5(3)'s wording of (H8)(ii) is
not written (B3_scope.md:1832, A4): a gap shared with the first certificate.

**C. D at M = 3 (B_chain.md:1327 to 1333, 17.6).** U₀ = √2/r_p² with r_p = 0.110 (J1_lemma.md:7): U₀ = 116.88. Every cell is tested in arb:
0 ≤ θ ≤ π and U₀ρ_b ≤ min(cos + sin at both θ ends) (the right side is concave on [−π/4, 3π/4]). The smallest c in D at 0.00855 is
0.23; at 0.0045 c = 0.005 is allowed (ratio 0.79). The real segment: U₀ · 0.00855 = 0.9993 < 1.

**D. Lemma Π (B_chain.md:1334 to 1347).** Proof (G = XX̄⁻¹, G′ = G X̄EX̄⁻¹, ‖X̄EX̄⁻¹‖ ≤ q, Grönwall twice) uses no property of the
dimension except q = (dim)·ε‖X̄‖‖X̄⁻¹‖ for |E_ij| ≤ ε in the row-sum norm: dim = 13 at M = 3 (4 P + 4 Φ + 5 C) against 7. *Holds.* The
numbers ‖X̄⁻¹‖ ≤ 20.6 and 8.9×10³ are M = 1's and are not recomputed. This majorant uses absolute values along γ′ and does not invoke Π; Π is
needed only for the exact flow of 16.2 (4). A script with 7 written in (J1_flow_M3.md 6 says `perturbation_factor` has 7) is wrong at M = 3 by ε_G × 13/7.

**E. J1_lemma 3's label bound at 4 × 4 (J1_lemma.md:63 to 78, B_chain.md:153 to 207).** Re-derived in 4. What it needs: 𝒢 has simple
eigenvalues (here 2.2370 ± 11.2786i, 2.2176 ± 3.8876i, enclosed with the box ±10⁻⁹; gap ≥ 7.4), δ = max|Re(λ_i − λ_j)| = 0.0194 < 1 so
|z^{λ_j − λ_i}| ≤ z^{−δ} on z < 1; ∫₀^z e^{−1/(2t)}t^q dt ≤ 2z^{q+2}e^{−1/(2z)} for q + 2 ≥ 0 (q = Re λ − 1 ≥ 1.2). All hold at 4 × 4. Two
M = 1 inputs do not carry: ‖V‖‖V⁻¹‖ = 1.84 (here 2.32 per J1_M3; mine 2.323, `check`) and L_J = 7.1×10⁶ (here G_max is 111 against 35: L_J
×3). My bridge does not use either.

**F. Not proved at M = 3 and used by both programs.** |C|, |C⁻¹| ≤ 1.001 and "secant = derivative" of J1_lemma.md 8 (the Jacobian over the
ball is the mean-value matrix, so the second is exact here, the first is not used); the p-box ±10⁻⁹ of the parameters is
enclosed in Y_N by ball parameters but the tube is lemma S's centre-run constant times 5781 (J1_tube_box.md 2), not rerun;
Braaksma's theorem.
