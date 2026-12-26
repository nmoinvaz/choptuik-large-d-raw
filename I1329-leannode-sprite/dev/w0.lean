
/-- **One T for all N in a range.** For N between Nlo and Nhi, n/2 < N, wd ≤ min (wd₀, 1, b − 1) with wd₀ small enough for (Nlo, κhi),
a cone solution χ on (1, b] with g > 0 has ψ² ≤ max (2/wd^ε, Y²) w^(1+ε) on (0, wd], T = max (2/wd^ε, Y²) independent of N. -/
theorem decay_unif {n Nlo Nhi N wd0 wd b : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : Nlo ≤ N) (hN' : N ≤ Nhi)
    (hNn : n / 2 < N)
    (hsm : ∀ w ∈ Ioc 0 wd0, (1 + (n - 1) / (2 * (n + 1))) * ((1 + (2 * Nhi / n - 1)) * w +
      2 * (2 * Nhi / n - 1) * Real.sqrt (2 * w)) ≤ 2 * Nlo * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)))
    (hwd : 0 < wd) (hwd0 : wd ≤ wd0) (hwd1 : wd ≤ 1) (hwb : wd ≤ b - 1)
    (hd : ∀ y ∈ Ioc 1 b, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 b) y)
    (hcone : ∀ y ∈ Ioc 1 b, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) :
    ∀ w ∈ Ioc 0 wd, (1 - χ (1 + w)) ^ 2 ≤
      max (2 / wd ^ ((n - 1) / (2 * (n + 1)))) ((4 * n * (n + 1) / ((2 * n + 1) * (n - 1))) ^ 2) *
        w ^ (1 + (n - 1) / (2 * (n + 1))) := by
  have hn0 : 0 < n := by linarith
  have hN0' : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hs : ∀ w ∈ Ioc 0 wd, (1 + (n - 1) / (2 * (n + 1))) * ((1 + (2 * N / n - 1)) * w +
      2 * (2 * N / n - 1) * Real.sqrt (2 * w)) ≤ 2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)) := by
    intro w hw
    have h0 := hsm w ⟨hw.1, hw.2.trans hwd0⟩
    have hκle : 2 * N / n - 1 ≤ 2 * Nhi / n - 1 := by
      have : 2 * N / n ≤ 2 * Nhi / n := by gcongr
      linarith
    have h1 : (1 + (2 * N / n - 1)) * w + 2 * (2 * N / n - 1) * Real.sqrt (2 * w) ≤
        (1 + (2 * Nhi / n - 1)) * w + 2 * (2 * Nhi / n - 1) * Real.sqrt (2 * w) := by
      have := Real.sqrt_nonneg (2 * w)
      nlinarith [hw.1]
    have h2 : 2 * Nlo * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)) ≤ 2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)) := by
      have hn1 : 0 < n - 1 := by linarith
      gcongr
    have hε1' : 0 < 1 + (n - 1) / (2 * (n + 1)) := by
      have : 0 < n - 1 := by linarith
      positivity
    calc _ ≤ (1 + (n - 1) / (2 * (n + 1))) * ((1 + (2 * Nhi / n - 1)) * w + 2 * (2 * Nhi / n - 1) * Real.sqrt (2 * w)) :=
          mul_le_mul_of_nonneg_left h1 hε1'.le
      _ ≤ _ := h0.trans h2
  exact cone_s_decay_explicit (n := n) (N := N) (b := b) (w1 := wd) (χ := χ) hn hN0' hκ0 hwd hwd1 hwb hs hd hcone
