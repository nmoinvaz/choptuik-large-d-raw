
theorem coeff_Eser_congr {n N : ℝ} {a b : ℕ → ℝ} (ha0 : a 0 = 0) (hb0 : b 0 = 0) {j : ℕ} (h : ∀ i ≤ j, a i = b i) :
    coeff j (Eser n N a) = coeff j (Eser n N b) := by
  obtain ⟨a0, a1, ag⟩ := coeff_ser (n := n) (N := N) ha0
  obtain ⟨b0, b1, bg⟩ := coeff_ser (n := n) (N := N) hb0
  rcases j with _ | _ | j
  · rw [a0, b0]
  · rw [a1, b1, h 1 le_rfl]
  · rw [ag (j + 2) (by omega), bg (j + 2) (by omega), h (j + 2) le_rfl, h (j + 2 - 1) (by omega),
      cub_congr (fun i hi => h i (by omega))]

/-- Below k the residual of the cut slow series vanishes (the recursion of `echoA`). -/
theorem Eser_trunc_low {n N : ℝ} {k : ℕ} (hN : N ≠ 1) (hNj : ∀ i : ℕ, i < k → (i : ℝ) ≠ N) {j : ℕ} (hj : j < k) :
    coeff j (Eser n N (trunc' k (echoA n N))) = 0 := by
  have hb0 : trunc' k (echoA n N) 0 = 0 := by simp [trunc', echoA_zero]
  rw [coeff_Eser_congr (a := trunc' k (echoA n N)) (b := echoA n N) hb0 (echoA_zero n N) (fun i hi => by simp [trunc', show i < k by omega])]
  exact coeff_ser_echoA hN j (hNj j hj)

/-- At order k the residual of the cut series is R_k = `Rj n N a k`. -/
theorem Eser_trunc_k {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) (ha0 : a 0 = 0) :
    coeff k (Eser n N (trunc' k a)) = Rj n N a k := by
  have hb0 : trunc' k a 0 = 0 := by simp [trunc', ha0]
  obtain ⟨-, -, hg⟩ := coeff_ser (n := n) (N := N) hb0
  rw [hg k hk]
  unfold Rj
  have e1 : trunc' k a k = 0 := by simp [trunc']
  have e2 : trunc' k a (k - 1) = a (k - 1) := by simp [trunc', show k - 1 < k by omega]
  rw [e1, e2, cub_congr (a := trunc' k a) (b := a) (fun i hi => by simp [trunc', hi])]
  ring

theorem tt_trunc_zero {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) {i : ℕ} (hi : k ≤ i) : DSS.EchoFreeSigns.tt (trunc' k a) i = 0 := by
  unfold DSS.EchoFreeSigns.tt trunc'
  have h1 : ¬ i < k := by omega
  have h2 : ¬ i = 1 := by omega
  simp [h1, h2]

theorem sq2_trunc_zero {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) {m : ℕ} (hm : 2 * k ≤ m) : DSS.EchoFreeSigns.sq2 (trunc' k a) m = 0 := by
  unfold sq2
  refine Finset.sum_eq_zero fun i hi => ?_
  rw [Finset.mem_Ioo] at hi
  by_cases h : k ≤ i
  · rw [tt_trunc_zero hk a h, zero_mul]
  · rw [tt_trunc_zero hk a (by omega : k ≤ m - i), mul_zero]

/-- From order 3 k on the residual of the cut series vanishes: it is a polynomial of degree < 3 k. -/
theorem Eser_trunc_high {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) (ha0 : a 0 = 0) {j : ℕ} (hj : 3 * k ≤ j) :
    coeff j (Eser n N (trunc' k a)) = 0 := by
  have hb0 : trunc' k a 0 = 0 := by simp [trunc', ha0]
  obtain ⟨-, -, hg⟩ := coeff_ser (n := n) (N := N) hb0
  rw [hg j (by omega)]
  have e1 : trunc' k a j = 0 := by simp [trunc', show ¬ j < k by omega]
  have e2 : trunc' k a (j - 1) = 0 := by simp [trunc', show ¬ j - 1 < k by omega]
  have e3 : cub (trunc' k a) j = 0 := by
    unfold cub
    refine Finset.sum_eq_zero fun m hm => ?_
    rw [Finset.mem_Icc] at hm
    by_cases h : 2 * k ≤ m
    · rw [sq2_trunc_zero hk a h, zero_mul]
    · have : trunc' k a (j - m + 1) = 0 := by simp [trunc', show ¬ j - m + 1 < k by omega]
      rw [this]; ring
  rw [e1, e2, e3]; ring

