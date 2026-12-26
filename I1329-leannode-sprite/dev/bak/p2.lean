
/-- θ(w) = R/(2 (N − k)) (w^k − w^N): the resonant part a_k (w^k − w^N) of the reference curve (R = R_k(N)). -/
def theta (R N : ℝ) (k : ℕ) (w : ℝ) : ℝ := R / (2 * (N - k)) * (w ^ k - w ^ N)

/-- Its derivative. -/
def theta' (R N : ℝ) (k : ℕ) (w : ℝ) : ℝ := R / (2 * (N - k)) * ((k : ℝ) * w ^ (k - 1) - N * w ^ (N - 1))

theorem theta_deriv (R N : ℝ) (k : ℕ) {w : ℝ} (hw : 0 < w) : HasDerivAt (theta R N k) (theta' R N k w) w := by
  have h1 := hasDerivAt_pow k w
  have h2 := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hw.ne')
  exact (h1.sub h2).const_mul (R / (2 * (N - k)))

/-- R w^k + 2 w θ′ − 2 N θ = 0: the resonant term cancels the first residual of the polynomial part. -/
theorem theta_resonance {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) {w : ℝ} (hw : 0 < w) :
    R * w ^ k + 2 * w * theta' R N k w - 2 * N * theta R N k w = 0 := by
  have hτ : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e1 : w * w ^ (k - 1) = w ^ k := by
    rw [← pow_succ']; congr 1; omega
  have e2 : w * w ^ (N - 1) = w ^ N := by
    rw [Real.rpow_sub_one hw.ne']; field_simp
  unfold theta theta'
  have : 2 * w * (R / (2 * (N - k)) * ((k : ℝ) * w ^ (k - 1) - N * w ^ (N - 1))) =
      R / (2 * (N - k)) * (2 * k * (w * w ^ (k - 1)) - 2 * N * (w * w ^ (N - 1))) := by ring
  rw [this, e1, e2]
  field_simp
  ring

theorem theta_bound {R N : ℝ} {k : ℕ} (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta R N k w| ≤ 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ N = w ^ k * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]; congr 1; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  unfold theta
  rw [e, show w ^ k - w ^ k * w ^ (N - k) = w ^ k * (1 - w ^ (N - k)) by ring, abs_mul, abs_mul, abs_div,
    abs_of_pos (pow_pos hw k)]
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have : |2 * (N - k)| = 2 * |N - k| := by rw [abs_mul, abs_two]
  rw [this]
  calc |R| / (2 * |N - k|) * (w ^ k * |1 - w ^ (N - k)|) ≤ |R| / (2 * |N - k|) * (w ^ k * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by
        gcongr
    _ = 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring

theorem theta'_bound {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta' R N k w| ≤ |R| / 2 * (1 + 4 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ (N - 1) = w ^ (k - 1) * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]
    congr 1
    have : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by rw [Nat.cast_sub hk]; simp
    rw [this]; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  have hw0 : (1 : ℝ) ≤ w ^ (-(1 / 2 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have key : theta' R N k w = -(R / 2) * w ^ (k - 1) + R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k))) := by
    unfold theta'
    rw [e]
    field_simp
    ring
  rw [key]
  have hp : 0 < w ^ (k - 1) := pow_pos hw _
  have h1 : |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| ≤ |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    simp only [abs_mul, abs_div, abs_two, abs_of_pos hp]
    calc |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * |1 - w ^ (N - k)|)
        ≤ |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by gcongr
      _ = |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring
  have h2 : |-(R / 2) * w ^ (k - 1)| ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    rw [abs_mul, abs_neg, abs_div, abs_two, abs_of_pos hp]
    have hq := mul_nonneg (mul_nonneg (abs_nonneg R) hp.le) (sub_nonneg.2 hw0)
    nlinarith [hq]
  calc _ ≤ |-(R / 2) * w ^ (k - 1)| + |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| := abs_add_le _ _
    _ ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) + |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := add_le_add h2 h1
    _ = |R| / 2 * (1 + 4 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by ring

