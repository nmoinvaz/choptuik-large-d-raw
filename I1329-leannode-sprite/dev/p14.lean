
/-- **The pole of the center's constant at a whole K ≥ 2.** C(N) (N − K) → −R_K/2 as N → K (N ≠ K), R_K = `Rk n K`. -/
theorem pole_limit {n : ℝ} (hn : 1 < n) (h4 : n < 4) {K : ℕ} (hK : 2 ≤ K) :
    Tendsto (fun N => Cc n N * (N - K)) (𝓝[≠] (K : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n K) / 2)) := by
  have hK2 : (2 : ℝ) ≤ K := by exact_mod_cast hK
  have hKn : n / 2 < K := by linarith
  obtain ⟨M, δ, hδ, hM⟩ := pole_bound_at hn hK hKn
  obtain ⟨-, -, -, cR⟩ := pole_consts_cont (n := n) hK
  have hR : Tendsto (fun N => Rj n N (echoA n N) K) (𝓝[≠] (K : ℝ)) (𝓝 (DSS.EchoFreeZero.Rk n K)) :=
    cR.tendsto.mono_left nhdsWithin_le_nhds
  have hsq : Tendsto (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
    have hlin : Tendsto (fun N : ℝ => |M| * |N - K|) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
      have h : ContinuousAt (fun N : ℝ => |M| * |N - K|) (K : ℝ) :=
        continuousAt_const.mul (continuousAt_id.sub continuousAt_const).abs
      have h0 : |M| * |(K : ℝ) - K| = 0 := by simp
      have := h.tendsto.mono_left (nhdsWithin_le_nhds (s := ({(K : ℝ)}ᶜ : Set ℝ)))
      rw [h0] at this
      exact this
    refine squeeze_zero_norm' ?_ hlin
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (Metric.ball_mem_nhds (K : ℝ) hδ)] with N hNK hNball
    have hNK' : N ≠ K := hNK
    have hb := hM N hNK' (by simpa [Metric.mem_ball, Real.dist_eq] using hNball)
    have haK : 2 * (N - K) * echoA n N K = Rj n N (echoA n N) K := echoA_spec n N hK hNK'
    have e : Cc n N * (N - K) + Rj n N (echoA n N) K / 2 = (N - K) * (Cc n N + echoA n N K) := by
      rw [← haK]; ring
    rw [Real.norm_eq_abs, e, abs_mul]
    calc |N - K| * |Cc n N + echoA n N K| ≤ |N - K| * M := mul_le_mul_of_nonneg_left hb (abs_nonneg _)
      _ ≤ |N - K| * |M| := mul_le_mul_of_nonneg_left (le_abs_self M) (abs_nonneg _)
      _ = |M| * |N - K| := mul_comm _ _
  have h2 := hsq.sub (hR.div_const 2)
  have h3 : (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2 - Rj n N (echoA n N) K / 2) =
      fun N => Cc n N * (N - K) := by funext N; ring
  have h4 : (0 : ℝ) - DSS.EchoFreeZero.Rk n K / 2 = -(DSS.EchoFreeZero.Rk n K) / 2 := by ring
  rw [h3, h4] at h2
  exact h2

/-- **`NormalFormData` for the center's constant** (row 57's hypothesis, now a theorem): for 1 < n < 4 and k₀ ≥ 2, C = `Cc n` is
continuous on every (k, k + 1) with k ≥ k₀, and near k it has step 3's form C(N) = ξ₀^(−N) η(N) − ρ(N) ξ₀^(k−N)/(2 (k − N)) with
ξ₀ = 1, η = 0, ρ(N) = 2 (N − k) C(N) (N ≠ k), ρ(k) = −R_k, continuous at k by `pole_limit`. -/
theorem normalFormData_Cc {n : ℝ} (hn : 1 < n) (h4 : n < 4) {k₀ : ℕ} (hk₀ : 2 ≤ k₀) :
    DSS.EchoFreeZero.NormalFormData n (Cc n) k₀ := by
  refine ⟨fun k hk => Cc_continuousOn_gap hn h4 (by omega), fun k hk => ?_⟩
  have hpole := pole_limit hn h4 (K := k) (by omega)
  refine ⟨1, 0, fun _ => 0, fun N => if N = k then -(DSS.EchoFreeZero.Rk n k) else 2 * (N - k) * Cc n N, one_pos, ?_, ?_,
    Filter.Eventually.of_forall fun _ => by simp, ?_⟩
  · rw [continuousAt_iff_punctured_nhds]
    have hq : (if (k : ℝ) = k then -(DSS.EchoFreeZero.Rk n k) else 2 * ((k : ℝ) - k) * Cc n k) =
        -(DSS.EchoFreeZero.Rk n k) := by simp
    rw [hq]
    have : Tendsto (fun N : ℝ => 2 * (N - k) * Cc n N) (𝓝[≠] (k : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n k))) := by
      have h := hpole.const_mul 2
      have e : (fun N : ℝ => 2 * (Cc n N * (N - k))) = fun N : ℝ => 2 * (N - k) * Cc n N := by funext N; ring
      have e2 : 2 * (-(DSS.EchoFreeZero.Rk n k) / 2) = -(DSS.EchoFreeZero.Rk n k) := by ring
      rw [e, e2] at h
      exact h
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with N hN
    have : N ≠ k := hN
    simp [this]
  · simp
  · filter_upwards [self_mem_nhdsWithin] with N hN
    have hNk : N ≠ k := hN
    have hτ : (k : ℝ) - N ≠ 0 := sub_ne_zero.2 (Ne.symm hNk)
    simp only [hNk, ↓reduceIte, Real.one_rpow, mul_zero, zero_sub, mul_one]
    field_simp
    ring

/-- **Theorem 1 (b) for the center's constant, no hypothesis left:** for every real n with 1 < n < 4 and k₀ > 1, k₀ > 2/(4 − n),
the constant C(N) = `Cc n N` of the center's curve at the node has a zero in every (k, k + 1), k ≥ k₀: infinitely many N,
strictly increasing and unbounded. -/
theorem echoFree_zeros_center {n : ℝ} {k₀ : ℕ} (h1 : 1 < n) (h4 : n < 4) (hk1 : 1 < k₀) (hk : 2 / (4 - n) < k₀) :
    ∃ N : ℕ → ℝ, StrictMono N ∧ Tendsto N atTop atTop ∧
      ∀ j : ℕ, Cc n (N j) = 0 ∧ ((k₀ + j : ℕ) : ℝ) < N j ∧ N j < ((k₀ + j : ℕ) : ℝ) + 1 :=
  DSS.EchoFreeZero.echoFree_zeros h1 h4 hk1 hk (normalFormData_Cc h1 h4 (by omega))

end

end DSS.EchoFreeUnif
