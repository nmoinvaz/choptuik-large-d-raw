
/-! ### The pole: the reference curve Φ = P + a_k (w^k − w^N) -/

/-- **(1 − w^τ)/τ is at most 4 w^(−1/2)** for 0 < w ≤ 1 and 0 < |τ| ≤ 1/4. -/
theorem one_sub_rpow_bound {w τ : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (hτ0 : τ ≠ 0) (hτ : |τ| ≤ 1 / 4) :
    |1 - w ^ τ| ≤ 4 * |τ| * w ^ (-(1 / 2 : ℝ)) := by
  set L : ℝ := -Real.log w with hL
  have hL0 : 0 ≤ L := by rw [hL]; linarith [Real.log_nonpos hw.le hw1]
  have hwτ : w ^ τ = Real.exp (-(τ * L)) := by
    rw [Real.rpow_def_of_pos hw, hL]; congr 1; ring
  have hLb : L ≤ 4 * w ^ (-(1 / 4 : ℝ)) := by
    have h1 := Real.log_le_sub_one_of_pos (Real.rpow_pos_of_pos hw (-(1 / 4 : ℝ)))
    rw [Real.log_rpow hw] at h1
    rw [hL]; linarith
  have hw4 : w ^ (-|τ|) ≤ w ^ (-(1 / 4 : ℝ)) :=
    Real.rpow_le_rpow_of_exponent_ge hw hw1 (by linarith)
  have hsq : w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ)) = w ^ (-(1 / 2 : ℝ)) := by
    rw [← Real.rpow_add hw]; norm_num
  have hwt : 0 < w ^ (-(1 / 4 : ℝ)) := Real.rpow_pos_of_pos hw _
  rcases lt_or_gt_of_ne hτ0 with hneg | hpos
  · -- τ < 0: w^τ = exp(|τ| L) ≥ 1
    have hy : 0 ≤ -τ * L := by nlinarith
    have hexp : w ^ τ = Real.exp (-τ * L) := by rw [hwτ]; congr 1; ring
    have hge : 1 ≤ w ^ τ := by rw [hexp]; exact Real.one_le_exp hy
    have h2 : Real.exp (-τ * L) - 1 ≤ (-τ * L) * Real.exp (-τ * L) := by
      have := Real.add_one_le_exp (-(-τ * L))
      have h3 : 0 < Real.exp (-τ * L) := Real.exp_pos _
      have h4 : Real.exp (-(-τ * L)) * Real.exp (-τ * L) = 1 := by rw [← Real.exp_add]; simp
      nlinarith
    have h5 : Real.exp (-τ * L) = w ^ (-|τ|) := by
      rw [← hexp, abs_of_neg hneg, neg_neg]
    rw [abs_of_nonpos (by linarith), abs_of_neg hneg]
    have : w ^ τ - 1 ≤ (-τ * L) * w ^ τ := by rw [hexp]; exact h2
    have hwτ' : w ^ τ = w ^ (-|τ|) := by rw [← h5, hexp]
    calc -(1 - w ^ τ) = w ^ τ - 1 := by ring
      _ ≤ (-τ * L) * w ^ τ := this
      _ = (-τ) * (L * w ^ (-|τ|)) := by rw [hwτ']; ring
      _ ≤ (-τ) * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ (by linarith)
          exact mul_le_mul hLb hw4 (Real.rpow_pos_of_pos hw _).le (by positivity)
      _ = 4 * (-τ) * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring
  · -- τ > 0: 0 ≤ 1 − w^τ ≤ τ L
    have hy : 0 ≤ τ * L := by positivity
    have h1 : 1 - τ * L ≤ Real.exp (-(τ * L)) := by linarith [Real.add_one_le_exp (-(τ * L))]
    have h2 : Real.exp (-(τ * L)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    rw [hwτ, abs_of_pos hpos, abs_of_nonneg (by linarith)]
    have hw3 : 1 ≤ w ^ (-(1 / 4 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
    calc 1 - Real.exp (-(τ * L)) ≤ τ * L := by linarith
      _ ≤ τ * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ hpos.le
          nlinarith
      _ = 4 * τ * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring

