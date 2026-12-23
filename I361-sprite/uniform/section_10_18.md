### 10.18 H1 for every ν: the crude bound grows at most 4.2^ν, the template level and Lemma Z do not close (#361)

Script `solver/proof/route3_super.py` (modes `--uniform`, `--uniform_direct`, `--uniform_at`, `--levelscan`, `--lemmaz_big`,
`--lemmaz_cross`, `--template_big`, `--exact_hi`; arb at 200 bits, `--exact_hi` at 3200). Written 2026-12-23 for issue #361.
Status words as in AGENTS.md. Logs in folder `I361-sprite/uniform/` of the raw-data repository. Notation of 10.17 (X_ν, vs_ν,
ε_ν, γ_k, G_k, Q_ν, ω); t_l = |T¹_l|, u_ν = x_ν/T¹, template of 10.15.2 with shape ratio μ and rate q.

**Verdict.** Part A closes. Part B does not: H1 for every ν is not proved, and Conjecture C stays open.

- **Lemma U** (*proved* by hand down to finite conditions, which are *certified* in arb; *conditional* on the model of 10.10.4,
  10.10.2's sups and L1 to L5 of 10.17.2). For every odd ν: X_ν ≤ x_h K^ν/ν², vs_ν ≤ v_h K^ν/ν, ε_ν ≤ e_h K^ν/ν, with K = 4.2
  and (x_h, v_h, e_h) = (0.27017, 0.1593, 1.486). Also K = 4.5, 5, 6 (x_h = 0.2222, 0.2, 0.1667). K ≤ 4.15 does not close with
  the closed constants (a direct float sum to ν = 400 closes at 4.0, not at 3.8). So sup_l |u_ν(l)| ≤ 0.27·4.2^ν/ν²: the
  rate is 4.2 against the computed 2.953 and 39, and H1 needs only a template level above it.
- **Level: first step that fails (not on the list of 10.17.3).** H1 in the template route is |x_{ν,L0}| ≤ T_ν(L0), not the
  Ymax test, so no lower bound on X_ν(0) is needed. max over L0 of T_ν(L0)/t_{L0} grows like (q^{1/2}e^{ω√μ})^ν, L0 ≈ ω√μ ν/2.
  For 10.16's template (μ = 0.54, q = 1/50) that is 2.35^ν, below even the computed 2.953^ν: the level is 10⁶⁰ to 10⁵⁴⁰ under
  Lemma U for ν = 101 to 2001, at every L0. The factor 13 per unit of 10.17.3 is for Ymax only. With K = 4.2 a level above the
  bound at every ν ≥ 251 needs μ ≥ 0.9, q = 0.035 (10.4), or μ ≥ 0.95, q = 0.02 (10.5).
- **Lemma Z at L0 = cν: not closed.** (a) counting: not needed, B0/D falls with l (10⁻²⁵ to 10⁻³¹⁶). (b) polynomials: for each l
  the bounds B1, B2 are nonincreasing in ν (proved, fixed degree 2l + 3), so it is a check at ν_min(l) = ⌈l/c⌉ for every l, an
  infinite family. (c) shape u_l beyond 25: μ trades against D = (1 − μ)·(ω²/4(l + 1))u_l. **B2 (two tails) fails from l = 113
  (μ = ½, q = 1/50), 132 (μ = 0.9), 174 (μ = 0.9, q = 0.035), for every ν** (value at ν = 10⁵ + 1): it grows ×2^l because each
  tail m_i^{2l_i} is replaced by ν^{2l_i}. B1/D ≈ 1.2×10³ l/ν² (μ = ½), ×5 at μ = 0.9: below 1 at l = 1.8ν only for ν ≳ 10⁴.
- **Direct run** (`--template_big 200 9/10 99 301`, q = 1/50 and 7/200): X_ν(l) ≤ T_ν(l) for every odd ν in (99, 301], l < 200
  (worst 0.804 at l = 199): the B2 failure is of the bound, not of the template. A fixed L0 = 460 fails at ν = 101 (1.8×10³²):
  the lower orders must be cut at their own L0(m) = cm and bounded by Lemma U beyond it.
- **Finite range** (`--table_crude 351 420 0`): TBD.

#### 10.18.1 Part A: Lemma U and its proof

Hypothesis H: the three bounds hold for every odd m < ν (m = 1: X₁ = 1 ≤ x_hK, vs₁ = ε₁ = 0). Base: m ≤ 149 from Crude's table (arb),
which gives x_h, v_h, e_h at least (0.27017, 0.0836, 1.486) at K = 4.2. Step for odd ν ≥ ν₀ = 151, using only orders ≤ ν − 2:

1. **Pair sums.** For parities (pe, pm), ν^min Σ_{k+m=ν}k⁻²m⁻ᵇ (b = 1, 2) is bounded for all ν ≥ N_d = 600 by Z(pe) + Z(pm) + 12H/ν
   (b = 2), Z(pe) + (3H + 3)/ν (b = 1), H = 1 + ln(ν/2): every pair has k ≤ ν/2 or m < ν/2, (1 − s)^{−b} ≤ 1 + (2^b − 1)2s on
   [0, ½], Σ_{k≤ν/2}1/k ≤ H. Below N_d the sums are exact. Constants (odd+odd, even+even, even+odd, ...): 4, 1.139, 1.779, 0.4498.
2. **Derived sequences.** γ_k ≤ γ_hK^kk⁻², γ_h = x_h²·4/8; G_k ≤ g_hK^kk⁻², g_h = τγ_h/(1 − c_Sτγ_h·1.139); Gb_n ≤ b_hK^nn⁻²,
   b_h = (γ_h/ω)/(1 − 1.139γ_h/ω), since mP̄_m = 2γ_m/ω; Q_ν = Gb_{ν−1}. (K = 4.2: g_h = 0.2648, b_h = 0.00965.)
3. **Weights.** |ρ_{j+1}/ρ_j| = |a¹_j/a^ν_j| ≤ θ = 0.5228 for j < 2ν (increasing in j; ball arithmetic in x = 1/ν), so
   Σ_{j≥l}|ρ_j/ρ_l|ZB_j ≤ sup_j ZB_j/(1 − θ). With the weights ≤ 1 alone the sum costs 2ν per order and the growth is factorial.
4. **Kernels.** E_j = |c_j|/|a^ν_j| ≤ (j + 1)/((2j + 1)√((j + ½)² + (νω/2)²)), r_jU_j ≤ B_a, r_jV′_j, V_j ≤ B_b, 2j − 1 + mω
   ≤ 2√2√((j + ½)² + (νω/2)²). Hence sup_j |r_j|·(coefficient of γ_kX_m, γ_kvs_m/ν, G_kX_m, G_kvs_m/ν) ≤ κ = 0.5068, 0.0934,
   0.5072, 0.0948 (actual 0.30, 0.078, 0.27, 0.071 at ν = 1001). The factors ν and m of vs, U, V′ are paid by 1/|a^ν_j|: no
   power of ν multiplies X_m, and vs enters as vs_m/ν.
5. **Ψ.** n_i(ν) (coefficient of j^i in N) is a quadratic in ν, fitted on ν = 1, 2, 3 and checked at 5, 9, 41; n₂ has no ν²: Ψ_ν ≤ 18.10ν.
6. **Closing.** The bounds of X_ν, vs_ν, ε_ν from 1 to 5 are F(x_h, v_h, e_h)·(K^νν⁻², K^νν⁻¹, K^νν⁻¹), F nondecreasing; the least fixed
   point above the base satisfies F ≤ itself, which is the step. Table (`--uniform 151 600 …`, exit 0 / 1):

| K | closes | x_h | v_h | e_h |
|---|---|---|---|---|
| 6 | yes | 0.1667 | 0.03365 | 0.5096 |
| 5 | yes | 0.2 | 0.05975 | 0.8807 |
| 4.5 | yes | 0.2222 | 0.08375 | 1.208 |
| 4.2 | yes | 0.27017 | 0.1593 | 1.486 |
| 4.15, 4.1, 4.05, 4, 3.5, 2.9 | no | | | |

Gates (worst actual/bound, K = 4.2): X 1.000 (the base maximum), vs 0.525, ε 1.000, γ 0.777, G 0.685, Gb 0.768, Ψ 0.993, θ 1.000,
κ₁..κ₄ 0.64, 0.83, 0.59, 0.75 at ν = 11, 51, 151, 251; the step with the actual lower orders: X 0.201, vs 0.330, ε 1.000.
Controls, each exit 1: K ≤ 4.15 (K = 2.9: x_h = 273), `uni_kappa` (κ₁, κ₃ / 10: κ₁ gate 6.4), `uni_w1` (weights ≤ 1: x_h = 6000).
A second evaluation, `--uniform_direct` (float64, direct convolution to ν = 400, no pair-sum constants), shares the recursions, κ and θ:
it closes at K = 4.2, 4.0 and runs away at 3.8, 3.5, 2.9 (exit 1).

#### 10.18.2 What follows, and the check at ν = 253, 301, 501

| statement of 10.15.4 | before (10.17) | after | hypotheses |
|---|---|---|---|
| \|f_ν\| ≤ ½X_ν(0) ≤ C·0.00923^{(ν−1)/2}, ν ≤ 251 | *certified* | *certified* (to ν = TBD) | model of 10.10.4 |
| the same for every ν | *conditional* | *conditional*, no change | H1, template (10.16), model |
| growth of the crude bound for every ν | open | *proved*: ≤ 4.2^ν | model, 10.10.2, L1 to L5 |
| H1 for every ν > 251 | open | open: bound known, level fails (10.4) | template with μ ≥ 0.9 |
| Lemma Z at L0 = cν | not on the list | not proved: B2 from l = 113 to 174 | |
| lower bound on \|f_ν\|, θ_ν → θ_∞ | open | open | |

Check: TBD.

**Not covered.** The template with μ ≥ 0.9 and a repaired B2 (the multinomial identity Σ_{l₁+l₂=l}(l choose l₁)m₁^{2l₁}m₂^{2l₂} =
(m₁² + m₂²)^l ≤ ν^{2l} would give a factor 2^{−l}; not carried through), a template cut at L0(m) = cm for the lower orders, the
step ν₀ < 151, a second implementation of the pair sums. **Discrepancy:** 10.17.3's factor 13 is for Ymax, not the template.
