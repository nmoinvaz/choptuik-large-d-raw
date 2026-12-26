
/-- **The tail of the slow series is O(w^(k+1)).** For the series of `echoA` with |N − j| ≥ c j (j ≥ 2) and 0 < w ≤ ρ/2:
|ψ₀(w) − P(w) − a_k w^k| ≤ (2 B/ρ^k) w^(k+1), P = Σ_(i<k) a_i w^i, B = `slowB N`, ρ = `slowRho n N c`. -/
theorem tail_bound {n N c w : ℝ} {k : ℕ} (hc : 0 < c) (hN : 1 < N) (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hw : 0 < w) (hwρ : w ≤ slowRho n N c / 2) :
    |ev (ser (echoA n N)) w - Pv k (echoA n N) w - echoA n N k * w ^ k| ≤ (2 * slowB N / slowRho n N c ^ k) * w ^ (k + 1) := by
  have hρ := slowRho_pos (n := n) hc hN
  have hB := slowB_pos hN
  have hcoef : ∀ j, |echoA n N j| * slowRho n N c ^ j ≤ slowB N * slowRho n N c := fun j => by
    have := slow_bound (n := n) hc hN hden j
    have h2 : |echoA n N j| * slowRho n N c ^ j ≤ ∑ l ∈ Finset.range (j + 2), |echoA n N l| * slowRho n N c ^ l :=
      Finset.single_le_sum (f := fun l => |echoA n N l| * slowRho n N c ^ l) (fun l _ => by positivity)
        (Finset.mem_range.mpr (by omega))
    linarith
  have hsum : Summable fun i => echoA n N i * w ^ i := by
    have := (slow_ok (n := n) hc hN hden).summable (x := w) (by rw [abs_of_pos hw]; linarith)
    simpa [ser] using this
  have hsplit := hsum.sum_add_tsum_nat_add (k + 1)
  have e1 : ∑ i ∈ Finset.range (k + 1), echoA n N i * w ^ i = Pv k (echoA n N) w + echoA n N k * w ^ k := by
    rw [Finset.sum_range_succ]; rfl
  have e2 : ev (ser (echoA n N)) w = ∑' i, echoA n N i * w ^ i := by simp [ev, ser]
  have hdiff : ev (ser (echoA n N)) w - Pv k (echoA n N) w - echoA n N k * w ^ k =
      ∑' i, echoA n N (i + (k + 1)) * w ^ (i + (k + 1)) := by
    rw [e2, ← hsplit, e1]; ring
  rw [hdiff]
  set C : ℝ := slowB N * slowRho n N c / slowRho n N c ^ (k + 1) * w ^ (k + 1) with hC
  have hgeo : HasSum (fun i : ℕ => C * (1 / 2 : ℝ) ^ i) (C * 2) := by
    have := (hasSum_geometric_two).mul_left C
    simpa using this
  have hbd : ∀ i : ℕ, ‖echoA n N (i + (k + 1)) * w ^ (i + (k + 1))‖ ≤ C * (1 / 2 : ℝ) ^ i := by
    intro i
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (pow_pos hw _)]
    have h1 := hcoef (i + (k + 1))
    have hρp : 0 < slowRho n N c ^ (i + (k + 1)) := pow_pos hρ _
    have h2 : |echoA n N (i + (k + 1))| ≤ slowB N * slowRho n N c / slowRho n N c ^ (i + (k + 1)) := by
      rw [le_div_iff₀ hρp]; exact h1
    have h3 : (w / slowRho n N c) ^ i ≤ (1 / 2) ^ i := by
      apply pow_le_pow_left₀ (by positivity)
      rw [div_le_iff₀ hρ]; linarith
    calc |echoA n N (i + (k + 1))| * w ^ (i + (k + 1)) ≤ slowB N * slowRho n N c / slowRho n N c ^ (i + (k + 1)) * w ^ (i + (k + 1)) := by
          gcongr
      _ = slowB N * slowRho n N c / slowRho n N c ^ (k + 1) * w ^ (k + 1) * (w / slowRho n N c) ^ i := by
          rw [div_pow]; field_simp; ring
      _ ≤ C * (1 / 2) ^ i := by rw [hC]; gcongr
  have := tsum_of_norm_bounded hgeo hbd
  rw [Real.norm_eq_abs] at this
  refine this.trans (le_of_eq ?_)
  rw [hC]
  field_simp
  ring

