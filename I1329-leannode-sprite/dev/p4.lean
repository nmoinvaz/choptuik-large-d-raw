
/-- **A linear equation with an integrable forcing stays bounded.** If q′ = h q + f on (0, v) with |h| ≤ L w^(ε−1) and
|f| ≤ M w^(−3/4), then q(w)² ≤ (1 + q(u)²) exp (2 (L/ε) u^ε + 4 M u^(1/4)) for 0 < w < u < v. -/
theorem forced_bound {q h f : ℝ → ℝ} {v L M ε : ℝ} (hε : 0 < ε) (hL : 0 ≤ L) (hM : 0 ≤ M)
    (hd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt q (h w * q w + f w) w)
    (hh : ∀ w ∈ Set.Ioo 0 v, |h w| ≤ L * w ^ (ε - 1))
    (hf : ∀ w ∈ Set.Ioo 0 v, |f w| ≤ M * w ^ (-(3 / 4 : ℝ))) :
    ∀ u ∈ Set.Ioo 0 v, ∀ w ∈ Set.Ioo 0 u,
      q w ^ 2 ≤ (1 + q u ^ 2) * Real.exp (2 * (L / ε * u ^ ε) + 4 * M * u ^ (1 / 4 : ℝ)) := by
  set G : ℝ → ℝ := fun w => 2 * (L / ε * w ^ ε) + 4 * M * w ^ (1 / 4 : ℝ) with hG
  have hGd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt G (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))) w := by
    intro w hw
    have h1 := ((Real.hasDerivAt_rpow_const (p := ε) (x := w) (Or.inl hw.1.ne')).const_mul (L / ε)).const_mul 2
    have h2 := (Real.hasDerivAt_rpow_const (p := (1 / 4 : ℝ)) (x := w) (Or.inl hw.1.ne')).const_mul (4 * M)
    refine (h1.add h2).congr_deriv ?_
    have : (1 / 4 : ℝ) - 1 = -(3 / 4) := by norm_num
    rw [this]
    field_simp
  set Y : ℝ → ℝ := fun w => (1 + q w ^ 2) * Real.exp (G w) with hY
  have hYd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt Y (Real.exp (G w) * (2 * q w * (h w * q w + f w) +
      (1 + q w ^ 2) * (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))))) w := by
    intro w hw
    have h1 := (((hd w hw).pow 2).const_add 1).mul (hGd w hw).exp
    refine h1.congr_deriv ?_
    simp only [Pi.pow_apply]
    ring
  have hmono : MonotoneOn Y (Set.Ioo 0 v) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 v) (fun w hw => (hYd w hw).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => (hYd w hw).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      rw [(hYd w hw).deriv]
      refine mul_nonneg (Real.exp_pos _).le ?_
      have hp1 : 0 ≤ w ^ (ε - 1) := Real.rpow_nonneg hw.1.le _
      have hp2 : 0 ≤ w ^ (-(3 / 4 : ℝ)) := Real.rpow_nonneg hw.1.le _
      have h1 := hh w hw
      have h2 := hf w hw
      have hq := sq_nonneg (q w)
      have e1 : h w * q w ^ 2 ≥ -(L * w ^ (ε - 1)) * q w ^ 2 := by
        have := (abs_le.mp h1).1
        nlinarith
      have e2 : f w * q w ≥ -(M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
        have h4 : |q w| ≤ (1 + q w ^ 2) / 2 := by nlinarith [sq_nonneg (|q w| - 1), sq_abs (q w)]
        have h6 : |f w * q w| ≤ (M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
          rw [abs_mul]; exact mul_le_mul h2 h4 (abs_nonneg _) (by positivity)
        have := neg_abs_le (f w * q w)
        linarith
      nlinarith [mul_nonneg hL hp1, mul_nonneg hM hp2, mul_nonneg (mul_nonneg hM hp2) hq]
  intro u hu w hw
  have hw' : w ∈ Set.Ioo 0 v := ⟨hw.1, hw.2.trans hu.2⟩
  have h1 := hmono hw' hu hw.2.le
  simp only [hY] at h1
  have hGw : 0 ≤ G w := by
    simp only [hG]
    have := Real.rpow_nonneg hw.1.le ε
    have := Real.rpow_nonneg hw.1.le (1 / 4 : ℝ)
    positivity
  calc q w ^ 2 ≤ (1 + q w ^ 2) * Real.exp (G w) := by
        have : 1 ≤ Real.exp (G w) := Real.one_le_exp hGw
        nlinarith [sq_nonneg (q w)]
    _ ≤ (1 + q u ^ 2) * Real.exp (G u) := h1

