
/-! ### The polynomial part P = Σ_(i<k) a_i w^i and its residual -/

/-- The sequence cut below k. -/
def trunc' (k : ℕ) (a : ℕ → ℝ) : ℕ → ℝ := fun j => if j < k then a j else 0

/-- The polynomial Σ_(i<k) a_i X^i. -/
def Ppoly (k : ℕ) (a : ℕ → ℝ) : Polynomial ℝ := ∑ i ∈ Finset.range k, Polynomial.C (a i) * Polynomial.X ^ i

/-- The residual of the plane system at the polynomial P. -/
def Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) : Polynomial ℝ :=
  (Polynomial.X * (Polynomial.X + 2) + Polynomial.C (kap n N) * (Polynomial.X + Ppoly k a) ^ 2) *
      Polynomial.derivative (Ppoly k a) - Polynomial.C (2 * N) * ((1 + Polynomial.X) * Ppoly k a - Polynomial.X)

theorem coe_Ppoly (k : ℕ) (a : ℕ → ℝ) : ((Ppoly k a : Polynomial ℝ) : ℝ⟦X⟧) = ser (trunc' k a) := by
  ext j
  rw [Polynomial.coeff_coe, ser, coeff_mk]
  simp only [Ppoly, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow, trunc']
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem coe_Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) : ((Epoly n N k a : Polynomial ℝ) : ℝ⟦X⟧) = Eser n N (trunc' k a) := by
  unfold Epoly Eser
  simp only [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_add, Polynomial.coe_pow, Polynomial.coe_C,
    Polynomial.coe_X, Polynomial.coe_one, ← PowerSeries.derivative_coe, coe_Ppoly]
  rw [show ((2 : Polynomial ℝ) : ℝ⟦X⟧) = 2 from map_ofNat Polynomial.coeToPowerSeries.ringHom 2]

