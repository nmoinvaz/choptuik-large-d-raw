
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

/-- **The pole of the center's constant at the whole numbers k ≥ k₀ (the one remaining hypothesis).** C(N) (N − k) → −R_k/2 as
N → k from above and C(N) (N − k − 1) → −R_(k+1)/2 as N → k + 1 from below (step 3 of Theorem 1; Dulac's normal form with a
parameter). Not proved in Lean. -/
structure PoleLimits (n : ℝ) (k₀ : ℕ) : Prop where
  below : ∀ k : ℕ, k₀ ≤ k →
    Tendsto (fun N => Cc n N * (N - k)) (𝓝[>] (k : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n k) / 2))
  above : ∀ k : ℕ, k₀ ≤ k →
    Tendsto (fun N => Cc n N * (N - (k + 1))) (𝓝[<] ((k : ℝ) + 1)) (𝓝 (-(DSS.EchoFreeZero.Rk n (k + 1)) / 2))

/-- **Theorem 1 (b) with the center's constant, given the pole.** For 1 < n < 4 and k₀ > 1, k₀ > 2/(4 − n): the constant C(N) of
the center's curve (`Cc n`, not an arbitrary function) is continuous on every (k, k + 1), k ≥ k₀, so with `PoleLimits` it has a zero
in each: infinitely many N, one in each gap, strictly increasing and unbounded. -/
theorem echoFree_zeros_Cc {n : ℝ} {k₀ : ℕ} (h1 : 1 < n) (h4 : n < 4) (hk1 : 1 < k₀) (hk : 2 / (4 - n) < k₀)
    (H : PoleLimits n k₀) :
    ∃ N : ℕ → ℝ, StrictMono N ∧ Tendsto N atTop atTop ∧
      ∀ j : ℕ, Cc n (N j) = 0 ∧ ((k₀ + j : ℕ) : ℝ) < N j ∧ N j < ((k₀ + j : ℕ) : ℝ) + 1 := by
  have hNF : DSS.EchoFreeZero.NormalForm n (Cc n) k₀ :=
    ⟨fun k hk' => Cc_continuousOn_gap h1 h4 (by omega), H.below, H.above⟩
  choose f hf using fun j : ℕ => DSS.EchoFreeZero.zero_in_gap h1 h4 hk1 hk hNF (k := k₀ + j) (by omega)
  refine ⟨f, ?_, ?_, fun j => ⟨(hf j).2, (hf j).1.1, (hf j).1.2⟩⟩
  · refine strictMono_nat_of_lt_succ fun j => ?_
    have a := (hf j).1.2
    have b := (hf (j + 1)).1.1
    have : ((k₀ + (j + 1) : ℕ) : ℝ) = ((k₀ + j : ℕ) : ℝ) + 1 := by push_cast; ring
    linarith
  · refine tendsto_atTop_mono (fun j => (hf j).1.1.le) ?_
    have : Tendsto (fun j : ℕ => ((k₀ + j : ℕ) : ℝ)) atTop atTop :=
      tendsto_natCast_atTop_atTop.comp (tendsto_atTop_mono (fun j => Nat.le_add_left j k₀) tendsto_id)
    exact this
