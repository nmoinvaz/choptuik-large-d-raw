
/-- **C is continuous on every gap (k, k + 1) with k ≥ 2, for 1 < n < 4.** -/
theorem Cc_continuousOn_gap {n : ℝ} (hn : 1 < n) (h4 : n < 4) {k : ℕ} (hk : 2 ≤ k) :
    ContinuousOn (Cc n) (Ioo (k : ℝ) (k + 1)) := by
  intro N hN
  have hk2 : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have hint : ∀ j : ℕ, N ≠ j := by
    intro j hj
    rcases le_or_gt j k with h | h
    · have : (j : ℝ) ≤ k := by exact_mod_cast h
      linarith [hN.1]
    · have : (k : ℝ) + 1 ≤ j := by exact_mod_cast h
      linarith [hN.2]
  exact (Cc_continuousAt hn (by linarith [hN.1]) (by linarith [hN.1]) hint).continuousWithinAt
