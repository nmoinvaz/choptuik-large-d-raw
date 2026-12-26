
open Classical in
/-- **C(N), the center's constant** (0 where it is not defined). -/
def Cc (n N : ℝ) : ℝ := if h : ∃ C, CenterConstProp n N C then Classical.choose h else 0

theorem Cc_spec {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hint : ∀ k : ℕ, N ≠ k) :
    CenterConstProp n N (Cc n N) := by
  have h := center_const_exists hn hN hN1 hint
  unfold Cc
  split_ifs
  exact Classical.choose_spec h

theorem Lf_cont {n N₀ T : ℝ} (hN1 : 1 < N₀) : ContinuousAt (fun N => Lf n N T) N₀ := by
  have hB : ContinuousAt slowB N₀ := by
    unfold slowB
    exact continuousAt_const.mul (continuousAt_id.div (continuousAt_id.sub continuousAt_const) (by show N₀ - 1 ≠ 0; intro h; linarith))
  have hκ : ContinuousAt (fun N : ℝ => 2 * N / n - 1) N₀ :=
    ((continuousAt_const.mul continuousAt_id).div_const n).sub continuousAt_const
  unfold Lf
  have h1 : ContinuousAt (fun N : ℝ => 2 * slowB N) N₀ := continuousAt_const.mul hB
  fun_prop
