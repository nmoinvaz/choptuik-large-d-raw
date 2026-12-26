import Mathlib
import DSS.EchoFreeSlowCont

namespace DSS.EchoFreeIcc

open Set DSS.EchoFreeNode DSS.EchoFreeSigns

noncomputable section

/-- **The slow curve on a compact interval between two whole numbers.** For k < N₁ ≤ N₂ < k + 1 (k ≥ 1) there are one gap constant c,
one lower bound ρm of the radius `slowRho n N c` and one upper bound of `slowB N`, for every N in [N₁, N₂] (explicit formulas). -/
theorem slow_Icc {n N1 N2 : ℝ} {k : ℕ} (hk : 1 ≤ k) (h1 : (k : ℝ) < N1) (h12 : N1 ≤ N2) (h2 : N2 < k + 1) :
    ∃ c ρm Bm : ℝ, 0 < c ∧ 0 < ρm ∧ ∀ N ∈ Icc N1 N2, (∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|) ∧ ρm ≤ slowRho n N c ∧
      slowB N ≤ Bm := by
  have hk1 : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hk0 : (0 : ℝ) < k := by linarith
  have hd1 : 0 < N1 - k := by linarith
  have hd2 : 0 < (k : ℝ) + 1 - N2 := by linarith
  set c : ℝ := min ((N1 - k) / k) ((k + 1 - N2) / (k + 1)) with hc
  have hc0 : 0 < c := lt_min (by positivity) (by positivity)
  have hcb1 : c * k ≤ N1 - k := (le_div_iff₀ hk0).1 (min_le_left _ _)
  have hcb2 : c * (k + 1) ≤ (k : ℝ) + 1 - N2 := (le_div_iff₀ (by linarith)).1 (min_le_right _ _)
  have hc1 : c ≤ 1 := by
    have : c * (k + 1) ≤ k + 1 := by linarith
    nlinarith
  have hN11 : 1 < N1 := by linarith
  set Bm : ℝ := 2 * (1 + 1 / (N1 - 1)) with hBm
  set Kmax : ℝ := 2 * N2 / |n| + 1 with hKmax
  have hBm0 : 0 < Bm := by rw [hBm]; have : 0 < N1 - 1 := by linarith
                           positivity
  have hKmax0 : 0 ≤ Kmax := by rw [hKmax]; positivity
  set Dbar : ℝ := (1 + N2) + Kmax * (1 + Bm) ^ 2 with hDbar
  have hDbar0 : 0 < Dbar := by rw [hDbar]; have : 0 < N2 := by linarith
                               positivity
  refine ⟨c, c / Dbar, Bm, hc0, by positivity, fun N hN => ⟨fun j hj => ?_, ?_, ?_⟩⟩
  · by_cases hjk : j ≤ k
    · have hjk' : (j : ℝ) ≤ k := by exact_mod_cast hjk
      rw [abs_of_pos (by linarith [hN.1])]
      calc c * j ≤ c * k := mul_le_mul_of_nonneg_left hjk' hc0.le
        _ ≤ N1 - k := hcb1
        _ ≤ N - j := by linarith [hN.1]
    · have hjk' : (k : ℝ) + 1 ≤ j := by exact_mod_cast (by omega : k + 1 ≤ j)
      rw [abs_of_neg (by linarith [hN.2])]
      have : c * (j - (k + 1)) ≤ j - (k + 1) := by nlinarith
      nlinarith [hN.2]
  · have hB : slowB N ≤ Bm := by
      have hNm1 : 0 < N - 1 := by linarith [hN.1]
      have h3 : 1 / (N - 1) ≤ 1 / (N1 - 1) := one_div_le_one_div_of_le (by linarith) (by linarith [hN.1])
      have e : N / (N - 1) = 1 + 1 / (N - 1) := by field_simp; ring
      unfold slowB; rw [hBm, e]; linarith
    have hB0 : 0 ≤ slowB N := (slowB_pos (by linarith [hN.1])).le
    have hκ : |kap n N| ≤ Kmax := by
      unfold kap
      calc |2 * N / n - 1| ≤ |2 * N / n| + |(1 : ℝ)| := abs_sub _ _
        _ ≤ 2 * N2 / |n| + 1 := by
            rw [abs_one, abs_div, abs_mul, abs_two, abs_of_pos (by linarith [hN.1] : (0 : ℝ) < N)]
            have : 2 * N / |n| ≤ 2 * N2 / |n| := by
              apply div_le_div_of_nonneg_right (by linarith [hN.2]) (abs_nonneg n)
            linarith
    have hD : (1 + N) + |kap n N| * (1 + slowB N) ^ 2 ≤ Dbar := by
      rw [hDbar]
      have h4 : (1 + slowB N) ^ 2 ≤ (1 + Bm) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
      have h5 : |kap n N| * (1 + slowB N) ^ 2 ≤ Kmax * (1 + Bm) ^ 2 :=
        mul_le_mul hκ h4 (by positivity) hKmax0
      linarith [hN.2]
    have hDpos : 0 < (1 + N) + |kap n N| * (1 + slowB N) ^ 2 := by
      have : 0 < N := by linarith [hN.1]
      positivity
    unfold slowRho
    exact div_le_div_of_nonneg_left hc0.le hDpos hD
  · unfold slowB
    have hNm1 : 0 < N - 1 := by linarith [hN.1]
    have h3 : 1 / (N - 1) ≤ 1 / (N1 - 1) := one_div_le_one_div_of_le (by linarith) (by linarith [hN.1])
    have e : N / (N - 1) = 1 + 1 / (N - 1) := by field_simp; ring
    rw [hBm, e]; linarith

end

end DSS.EchoFreeIcc
