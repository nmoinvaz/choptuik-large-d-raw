import DSS.EchoFreeCapstone
import DSS.EchoFreeZero

namespace DSS.EchoFreeUnif

open Set PowerSeries DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart DSS.EchoFreeNode DSS.EchoFreeDecay DSS.EchoFreeCone DSS.EchoFreeSigns DSS.EchoFreeAlgebra DSS.EchoFreeCapstone
open scoped PowerSeries Topology
open Filter

noncomputable section

/-- **The plane solution from a start in the cone with g > 0.** -/
theorem plane_sol {n N y₁ χ₁ : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hy : 1 < y₁) (h0 : 0 < χ₁) (h1 : y₁ * χ₁ < 1)
    (hg : 0 < gg y₁ χ₁) :
    ∃ χ : ℝ → ℝ, χ y₁ = χ₁ ∧
      (∀ y ∈ Ioc 1 y₁, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 y₁) y) ∧
      (∀ y ∈ Ioc 1 y₁, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) := by
  have hN0 : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ (by linarith)]; linarith
  have hκN : 1 + (2 * N / n - 1) < 2 * N := by
    have : 2 * N / n < 2 * N := by
      rw [div_lt_iff₀ (by linarith)]; nlinarith
    linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := cone_exists_Ioc (κ := 2 * N / n - 1) (N := N) hκ0 hN0 hy h0 h1
  have hg0 : 0 < gg y₁ (χ y₁) := by rw [hχb]; exact hg
  have hS4 := S4_invariant_Ioc hκ0 hκN hode hcone hg0
  exact ⟨χ, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2, hS4 y hy⟩⟩

/-- The data of the center's curve for the parameter N: the datum a with 2a² = 1 − n/(2N), a start x₁ in the cone (x < c, 0 < χ,
y χ < 1, g > 0, y strictly decreasing in x on (0, x₁]) and the plane solution χ through its end point (y(x₁), χ(x₁)). -/
def ValidCenter (n N a x₁ : ℝ) (χ : ℝ → ℝ) : Prop :=
  0 < a ∧ 2 * a ^ 2 = 1 - n / (2 * N) ∧ 0 < x₁ ∧ x₁ < rho0 n a ∧
  (∀ x ∈ Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧ yc n a x * chic n a x < 1 ∧
    0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) ∧
  χ (yc n a x₁) = chic n a x₁ ∧
  (∀ y ∈ Ioc 1 (yc n a x₁), HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 (yc n a x₁)) y) ∧
  (∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1)

/-- A start from `center_start_unif` and the plane solution through its end point give a `ValidCenter`. -/
theorem valid_of_start {n N a x₁ : ℝ} (hn : 1 < n) (hN : n / 2 < N) (ha : 0 < a) (h2a : 2 * a ^ 2 = 1 - n / (2 * N))
    (hx₁ : 0 < x₁) (hρ : x₁ < rho0 n a)
    (hst : ∀ x ∈ Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧ yc n a x * chic n a x < 1 ∧
      0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) :
    ∃ χ : ℝ → ℝ, ValidCenter n N a x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y) := by
  obtain ⟨hxc, hχ1, hyχ1, hg1, -⟩ := hst x₁ ⟨hx₁, le_rfl⟩
  have hy1 : 1 < yc n a x₁ := by unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := plane_sol hn hN hy1 hχ1 hyχ1 hg1
  exact ⟨χ, ⟨ha, h2a, hx₁, hρ, hst, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2.1⟩⟩,
    fun y hy => (hcone y hy).2.2⟩

/-- **The plane solution does not depend on the start x₁.** Two `ValidCenter` data with the same N and a agree on (1, y(x₁)] for
x₂ ≤ x₁: along the center's curve both are solutions of dχ/dx = fld · dy/dx (y strictly decreasing), so they agree from x₂ to x₁
(Grönwall), and then by `cone_unique`. -/
theorem valid_agree {n N a x₁ x₂ : ℝ} {χ χ₂ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N)
    (h₁ : ValidCenter n N a x₁ χ) (h₂ : ValidCenter n N a x₂ χ₂) (hx : x₂ ≤ x₁) :
    ∀ y ∈ Ioc 1 (yc n a x₁), χ y = χ₂ y := by
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := h₁
  obtain ⟨-, -, hx₂0, hρ₂, hst₂, hb₂, hd₂, hc₂⟩ := h₂
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hnN : 0 < n / (2 * N) := by positivity
  have ha2 : 2 * a ^ 2 < 1 := by rw [h2a]; linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have h1a : 1 - 2 * a ^ 2 = n / (2 * N) := by linarith
  have hNa : Nof n a = N := by unfold Nof; rw [h1a]; field_simp
  have hka : kof a = 2 * N / n - 1 := by
    unfold kof; rw [h1a, h2a]; field_simp
  have hρ : ∀ x ∈ Ioc 0 x₁, |x| < rho0 n a := fun x hx => by
    rw [abs_of_pos hx.1]; exact lt_of_le_of_lt hx.2 hρ₁
  have hder : ∀ x ∈ Ioc 0 x₁, HasDerivAt (yc n a) (dyc n a x) x ∧
      HasDerivAt (chic n a) (fld (2 * N / n - 1) N (yc n a x) (chic n a x) * dyc n a x) x := by
    intro x hx
    obtain ⟨hy', hχ'⟩ := center_curve_ode hn ha ha2 (hρ x hx) hx.1 (hst₁ x hx).1
    rw [hka, hNa] at hχ'
    exact ⟨hy', hχ'⟩
  have hy1 : ∀ x ∈ Ioc 0 x₁, 1 < yc n a x := fun x hx => by
    unfold yc; rw [lt_div_iff₀ hx.1]; linarith [(hst₁ x hx).1]
  have hanti : StrictAntiOn (yc n a) (Ioc 0 x₁) := by
    refine strictAntiOn_of_deriv_neg (convex_Ioc 0 x₁) (fun x hx => (hder x hx).1.continuousAt.continuousWithinAt)
      (fun x hx => ?_)
    rw [interior_Ioc] at hx
    rw [(hder x ⟨hx.1, hx.2.le⟩).1.deriv]
    exact (hst₁ x ⟨hx.1, hx.2.le⟩).2.2.2.2
  have hI : Icc x₂ x₁ ⊆ Ioc 0 x₁ := fun x hx => ⟨lt_of_lt_of_le hx₂0 hx.1, hx.2⟩
  have hyle : ∀ x ∈ Icc x₂ x₁, yc n a x₁ ≤ yc n a x ∧ yc n a x ≤ yc n a x₂ := fun x hxx =>
    ⟨hanti.antitoneOn (hI hxx) ⟨hx₁0, le_rfl⟩ hxx.2, hanti.antitoneOn ⟨hx₂0, hx⟩ (hI hxx) hxx.1⟩
  have hyx₂1 : yc n a x₁ ≤ yc n a x₂ := (hyle x₂ ⟨le_rfl, hx⟩).1
  have hy11 : 1 < yc n a x₁ := hy1 x₁ ⟨hx₁0, le_rfl⟩
  -- the bound on dy/dx
  have hdycc : ContinuousOn (dyc n a) (Icc x₂ x₁) := by
    obtain ⟨hb, hc, hp, hm⟩ := ok_built (a := a) hn
    intro x hx
    have hxρ := hρ x (hI hx)
    have c1 : ContinuousAt (ev (d⁄dX (cS n a))) x := (hasDerivAt_ev hc.deriv hxρ).continuousAt
    have c2 : ContinuousAt (ev (cS n a)) x := (hasDerivAt_ev hc hxρ).continuousAt
    have hx0 : x ≠ 0 := (hI hx).1.ne'
    unfold dyc
    exact (((c1.mul continuousAt_id).sub c2).div (continuousAt_id.pow 2) (pow_ne_zero 2 hx0)).continuousWithinAt
  obtain ⟨D, hD⟩ := isCompact_Icc.exists_bound_of_continuousOn hdycc
  obtain ⟨K, hK⟩ := clField_lipschitz (κ := 2 * N / n - 1) (N := N) (a := yc n a x₁) (b := yc n a x₂) hκ0 hy11
  have hlip : ∀ y ∈ Icc (yc n a x₁) (yc n a x₂), ∀ u v : ℝ, 0 < u → y * u < 1 → 0 < v → y * v < 1 →
      |fld (2 * N / n - 1) N y u - fld (2 * N / n - 1) N y v| ≤ K * |u - v| := by
    intro y hy u v hu hu1 hv hv1
    have hyp : 0 < y := by linarith [hy.1]
    have hmem : ∀ {w : ℝ}, 0 < w → y * w < 1 → w ∈ Icc 0 (1 / y) := fun {w} h0 h1 =>
      ⟨h0.le, by rw [le_div_iff₀ hyp]; linarith⟩
    have h := (hK y hy).dist_le_mul u v
    have ex : clField (2 * N / n - 1) N y u = fld (2 * N / n - 1) N y u := by
      unfold clField; rw [cl_of_mem (hmem hu hu1).1 (hmem hu hu1).2]
    have ey : clField (2 * N / n - 1) N y v = fld (2 * N / n - 1) N y v := by
      unfold clField; rw [cl_of_mem (hmem hv hv1).1 (hmem hv hv1).2]
    rw [ex, ey] at h
    simpa [Real.dist_eq] using h
  set f : ℝ → ℝ := fun x => χ₂ (yc n a x) with hf
  set g : ℝ → ℝ := chic n a with hg
  have hcm : ∀ x ∈ Icc x₂ x₁, yc n a x ∈ Ioc 1 (yc n a x₂) := fun x hx => ⟨hy1 x (hI hx), (hyle x hx).2⟩
  have hfd : ∀ x ∈ Icc x₂ x₁, HasDerivWithinAt f (dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x)) (Icc x₂ x₁) x := by
    intro x hx
    have h1 := hd₂ (yc n a x) (hcm x hx)
    have h2 := (hder x (hI hx)).1.hasDerivWithinAt (s := Icc x₂ x₁)
    have h3 : HasDerivWithinAt (fun x => χ₂ (yc n a x)) (dyc n a x • fld (2 * N / n - 1) N (yc n a x) (χ₂ (yc n a x)))
        (Icc x₂ x₁) x := h1.scomp x h2 (fun x' hx' => hcm x' hx')
    rw [smul_eq_mul] at h3
    exact h3
  have hgd : ∀ x ∈ Icc x₂ x₁, HasDerivAt g (fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x) x := fun x hx =>
    (hder x (hI hx)).2
  have hΔ0 : ∀ x ∈ Icc x₂ x₁, g x - f x = 0 := by
    refine eq_zero_of_abs_deriv_le_mul_abs_self_of_eq_zero_right (f := fun x => g x - f x)
      (f' := fun x => fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x - dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x))
      (K := |D| * K) (a := x₂) (b := x₁) ?_ ?_ ?_ ?_
    · intro x hx
      exact ((hgd x hx).continuousAt.continuousWithinAt).sub (hfd x hx).continuousWithinAt
    · intro x hx
      have hnh : Icc x₂ x₁ ∈ 𝓝[Ici x] x :=
        mem_nhdsGE_iff_exists_Icc_subset.2 ⟨x₁, hx.2, Icc_subset_Icc hx.1 le_rfl⟩
      exact ((hgd x ⟨hx.1, hx.2.le⟩).hasDerivWithinAt.sub (hfd x ⟨hx.1, hx.2.le⟩)).mono_of_mem_nhdsWithin hnh
    · simp only [hf, hg]; rw [hb₂]; ring
    · intro x hx
      have hxI : x ∈ Icc x₂ x₁ := ⟨hx.1, hx.2.le⟩
      have hyI : yc n a x ∈ Icc (yc n a x₁) (yc n a x₂) := hyle x hxI
      have hcf := hc₂ (yc n a x) (hcm x hxI)
      have hcg := hst₁ x (hI hxI)
      have hgy : yc n a x * g x < 1 := hcg.2.2.1
      have := hlip (yc n a x) hyI (g x) (f x) hcg.2.1 hgy hcf.1 hcf.2
      rw [Real.norm_eq_abs, Real.norm_eq_abs, show fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x -
        dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x) = dyc n a x * (fld (2 * N / n - 1) N (yc n a x) (g x) -
        fld (2 * N / n - 1) N (yc n a x) (f x)) by ring, abs_mul]
      have hdD0 : ‖dyc n a x‖ ≤ D := hD x hxI
      have hdD : |dyc n a x| ≤ |D| := by rw [Real.norm_eq_abs] at hdD0; exact hdD0.trans (le_abs_self D)
      calc |dyc n a x| * |fld (2 * N / n - 1) N (yc n a x) (g x) - fld (2 * N / n - 1) N (yc n a x) (f x)|
          ≤ |D| * (K * |g x - f x|) := mul_le_mul hdD this (abs_nonneg _) (abs_nonneg _)
        _ = |D| * K * |g x - f x| := by ring
  have hx1 : g x₁ = f x₁ := by have := hΔ0 x₁ ⟨hx, le_rfl⟩; linarith
  have hχeq : χ₂ (yc n a x₁) = χ (yc n a x₁) := by
    have : chic n a x₁ = χ₂ (yc n a x₁) := hx1
    rw [← this, hb₁]
  intro y hy
  have hay : (1 + y) / 2 < y := by linarith [hy.1]
  have ha' : 1 < (1 + y) / 2 := by linarith [hy.1]
  have hsub1 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₁) := fun z hz => ⟨by linarith [hz.1], hz.2⟩
  have hsub2 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₂) := fun z hz => ⟨by linarith [hz.1], hz.2.trans hyx₂1⟩
  exact cone_unique (κ := 2 * N / n - 1) (N := N) (a := (1 + y) / 2) (b := yc n a x₁) (χ₁ := χ) (χ₂ := χ₂) hκ0 ha'
    (fun z hz => (hd₁ z (hsub1 hz)).mono hsub1) (fun z hz => hc₁ z (hsub1 hz))
    (fun z hz => (hd₂ z (hsub2 hz)).mono hsub2) (fun z hz => hc₂ z (hsub2 hz)) hχeq.symm ⟨hay.le, hy.2⟩

end

end DSS.EchoFreeUnif
