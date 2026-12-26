
/-- **A uniform rate gives continuity.** If r(N, w) is continuous in N at N₀ for each w in (0, v₀) and |r(N, w) − C(N)| ≤ A w^ε
for all N near N₀ and w in (0, v₀), then C is continuous at N₀. -/
theorem cont_of_rate {r : ℝ → ℝ → ℝ} {C : ℝ → ℝ} {N₀ v0 A ε : ℝ} (hε : 0 < ε) (hv0 : 0 < v0)
    (hr : ∀ w ∈ Set.Ioo 0 v0, ContinuousAt (fun N => r N w) N₀)
    (hrate : ∀ᶠ N in 𝓝 N₀, ∀ w ∈ Set.Ioo 0 v0, |r N w - C N| ≤ A * w ^ ε) : ContinuousAt C N₀ := by
  rw [Metric.continuousAt_iff]
  intro η hη
  -- a w in (0, v0) with |A| w^ε < η / 3
  have hlim : Tendsto (fun w : ℝ => |A| * w ^ ε) (𝓝[>] 0) (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 ε (Or.inr hε.le)).tendsto
    rw [Real.zero_rpow hε.ne'] at h
    have := (h.const_mul |A|).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
    simpa using this
  obtain ⟨w, hw1, hw2⟩ : ∃ w ∈ Set.Ioo 0 v0, |A| * w ^ ε < η / 3 := by
    have e1 : ∀ᶠ w in 𝓝[>] (0 : ℝ), |A| * w ^ ε < η / 3 := hlim.eventually (gt_mem_nhds (by linarith))
    have e2 : ∀ᶠ w in 𝓝[>] (0 : ℝ), w ∈ Set.Ioo 0 v0 := by
      filter_upwards [Ioo_mem_nhdsGT hv0] with w hw using hw
    exact (e1.and e2).exists.imp fun w h => ⟨h.2, h.1⟩
  have hwε : 0 ≤ w ^ ε := Real.rpow_nonneg hw1.1.le ε
  have hAw : A * w ^ ε ≤ |A| * w ^ ε := mul_le_mul_of_nonneg_right (le_abs_self A) hwε
  have hrN := Metric.continuousAt_iff.mp (hr w hw1) (η / 3) (by linarith)
  obtain ⟨δ1, hδ1, hδ1'⟩ := hrN
  obtain ⟨δ2, hδ2, hδ2'⟩ := Metric.eventually_nhds_iff.mp hrate
  refine ⟨min δ1 δ2, lt_min hδ1 hδ2, fun N hN => ?_⟩
  have hN1 : dist N N₀ < δ1 := lt_of_lt_of_le hN (min_le_left _ _)
  have hN2 : dist N N₀ < δ2 := lt_of_lt_of_le hN (min_le_right _ _)
  have h1 := hδ2' hN2 w hw1
  have h0 : |r N₀ w - C N₀| ≤ A * w ^ ε := hδ2' (by simpa using hδ2) w hw1
  have h2 := hδ1' hN1
  rw [Real.dist_eq] at h2 ⊢
  have e : C N - C N₀ = -(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀) := by ring
  rw [e]
  calc |-(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀)|
      ≤ |-(r N w - C N) + (r N w - r N₀ w)| + |r N₀ w - C N₀| := abs_add_le _ _
    _ ≤ |-(r N w - C N)| + |r N w - r N₀ w| + |r N₀ w - C N₀| := by gcongr; exact abs_add_le _ _
    _ < η := by rw [abs_neg]; linarith
