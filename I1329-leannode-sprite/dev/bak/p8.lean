
/-- The values of the polynomial P = Σ_(i<k) a_i w^i and of its derivative. -/
def Pv (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : ℝ := ∑ i ∈ Finset.range k, a i * w ^ i

def Pd (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : ℝ := ∑ i ∈ Finset.range k, a i * ((i : ℝ) * w ^ (i - 1))

theorem Pv_deriv (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : HasDerivAt (Pv k a) (Pd k a w) w := by
  unfold Pv Pd
  exact HasDerivAt.fun_sum (u := Finset.range k) (A := fun i x => a i * x ^ i) (A' := fun i => a i * ((i : ℝ) * w ^ (i - 1)))
    (x := w) (fun i _ => (hasDerivAt_pow i w).const_mul (a i))

theorem eval_Ppoly (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Ppoly k a) = Pv k a w ∧ Polynomial.eval w (Polynomial.derivative (Ppoly k a)) = Pd k a w := by
  constructor
  · simp [Ppoly, Pv, Polynomial.eval_finsetSum]
  · simp [Ppoly, Pd, Polynomial.eval_finsetSum, Polynomial.derivative_X_pow]

theorem eval_Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Epoly n N k a) =
      (w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - 2 * N * ((1 + w) * Pv k a w - w) := by
  obtain ⟨h1, h2⟩ := eval_Ppoly k a w
  simp [Epoly, h1, h2]

theorem Epoly_coeff (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (j : ℕ) :
    (Epoly n N k a).coeff j = coeff j (Eser n N (trunc' k a)) := by
  rw [← coe_Epoly, Polynomial.coeff_coe]

/-- **The residual of the polynomial part.** For 0 < w ≤ 1: |E(P)(w) − R_k w^k| ≤ M_res w^(k+1) with R_k = `Rj n N a k` and
M_res = Σ_(k < j < 3k) |coeff_j|, the coefficients of the residual of the cut series (those below k vanish by the recursion). -/
theorem Epoly_resid {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (hN : N ≠ 1) (hNj : ∀ i : ℕ, i < k → (i : ℝ) ≠ N)
    (a : ℕ → ℝ) (ha0 : a 0 = 0) (hak : a = echoA n N) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |(w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - 2 * N * ((1 + w) * Pv k a w - w) - Rj n N a k * w ^ k| ≤
      (∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))|) * w ^ (k + 1) := by
  rw [← eval_Epoly]
  have hdeg : (Epoly n N k a).natDegree < 3 * k := by
    have : (Epoly n N k a).natDegree ≤ 3 * k - 1 := by
      rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
      intro j hj
      rw [Epoly_coeff]
      exact Eser_trunc_high hk a ha0 (by omega)
    omega
  rw [Polynomial.eval_eq_sum_range' hdeg]
  have hsplit : ∑ j ∈ Finset.range (3 * k), (Epoly n N k a).coeff j * w ^ j =
      ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j + ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    (Finset.sum_range_add_sum_Ico _ (by omega)).symm
  have hlow : ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    rw [Epoly_coeff, hak, Eser_trunc_low hN hNj (Finset.mem_range.mp hj), zero_mul]
  have hk' : ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j =
      (Epoly n N k a).coeff k * w ^ k + ∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    Finset.sum_eq_sum_Ico_succ_bot (by omega) _
  rw [hsplit, hlow, zero_add, hk', Epoly_coeff, Eser_trunc_k hk a ha0, add_sub_cancel_left]
  calc |∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j|
      ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |(Epoly n N k a).coeff j * w ^ j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))| * w ^ (k + 1) := by
        refine Finset.sum_le_sum fun j hj => ?_
        rw [Finset.mem_Ico] at hj
        rw [abs_mul, abs_of_pos (pow_pos hw j), Epoly_coeff]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hw.le hw1 hj.1) (abs_nonneg _)
    _ = _ := by rw [← Finset.sum_mul]

/-- |P(w)| ≤ M_p w and |P′(w)| ≤ M_p′ for 0 < w ≤ 1 and a₀ = 0. -/
theorem Pv_bound (k : ℕ) (a : ℕ → ℝ) (ha0 : a 0 = 0) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |Pv k a w| ≤ (∑ i ∈ Finset.range k, |a i|) * w ∧ |Pd k a w| ≤ ∑ i ∈ Finset.range k, |a i| * i := by
  constructor
  · unfold Pv
    calc |∑ i ∈ Finset.range k, a i * w ^ i| ≤ ∑ i ∈ Finset.range k, |a i * w ^ i| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * w := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_of_pos (pow_pos hw i)]
          rcases Nat.eq_zero_or_pos i with rfl | hi0
          · simp [ha0]
          · exact mul_le_mul_of_nonneg_left (by simpa using pow_le_pow_of_le_one hw.le hw1 (Nat.one_le_of_lt hi0)) (abs_nonneg _)
      _ = _ := by rw [Finset.sum_mul]
  · unfold Pd
    calc |∑ i ∈ Finset.range k, a i * ((i : ℝ) * w ^ (i - 1))| ≤ ∑ i ∈ Finset.range k, |a i * ((i : ℝ) * w ^ (i - 1))| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * i := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_mul, abs_of_nonneg (Nat.cast_nonneg i : (0 : ℝ) ≤ i), abs_of_pos (pow_pos hw _)]
          have : w ^ (i - 1) ≤ 1 := pow_le_one₀ hw.le hw1
          have h0 : 0 ≤ |a i| * i := by positivity
          nlinarith [mul_nonneg h0 (sub_nonneg.2 this)]

end

end DSS.EchoFreeUnif
