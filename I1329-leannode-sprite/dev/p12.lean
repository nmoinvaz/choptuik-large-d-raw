
theorem coeff_trunc_high {n N : ℝ} {K j : ℕ} (hKj : K ≤ j) (hj : 2 ≤ j) (a : ℕ → ℝ) (ha0 : a 0 = 0) :
    coeff j (Eser n N (trunc' K a)) = Rj n N (trunc' K a) j := by
  have hb0 : trunc' K a 0 = 0 := by simp [trunc', ha0]
  obtain ⟨-, -, hg⟩ := coeff_ser (n := n) (N := N) hb0
  rw [hg j hj]
  have e1 : trunc' K a j = 0 := by simp [trunc', show ¬ j < K by omega]
  unfold Rj
  rw [e1]; ring

/-- The constants of the pole (sums of |a_i|, of i |a_i|, of the residual's coefficients, and R_K) are continuous in N at K. -/
theorem pole_consts_cont {n : ℝ} {K : ℕ} (hK : 2 ≤ K) :
    ContinuousAt (fun N => ∑ i ∈ Finset.range K, |echoA n N i|) (K : ℝ) ∧
    ContinuousAt (fun N => ∑ i ∈ Finset.range K, |echoA n N i| * i) (K : ℝ) ∧
    ContinuousAt (fun N => ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))|) (K : ℝ) ∧
    ContinuousAt (fun N => Rj n N (echoA n N) K) (K : ℝ) := by
  have hK1 : (1 : ℝ) < K := by have : (2 : ℝ) ≤ K := by exact_mod_cast hK
                               linarith
  have hecA : ∀ i < K, ContinuousAt (fun N => echoA n N i) (K : ℝ) := fun i hi =>
    echoA_cont_le hK1 i (fun i' h2 h3 h => by
      have : K = i' := by exact_mod_cast h
      omega)
  have cfs : ∀ (s : Finset ℕ) (f : ℕ → ℝ → ℝ), (∀ i ∈ s, ContinuousAt (f i) (K : ℝ)) →
      ContinuousAt (fun y => ∑ i ∈ s, f i y) (K : ℝ) := fun s f h => tendsto_finsetSum s h
  have htr : ∀ i, ContinuousAt (fun N => trunc' K (echoA n N) i) (K : ℝ) := by
    intro i
    by_cases hi : i < K
    · simpa [trunc', hi] using hecA i hi
    · have : (fun N => trunc' K (echoA n N) i) = fun _ => 0 := by funext N; simp [trunc', hi]
      rw [this]; exact continuousAt_const
  refine ⟨cfs _ _ fun i hi => (hecA i (Finset.mem_range.1 hi)).abs,
    cfs _ _ fun i hi => (hecA i (Finset.mem_range.1 hi)).abs.mul continuousAt_const, ?_,
    DSS.EchoFreeSlowCont.Rj_cont (a := fun i N => echoA n N i) (by omega) (fun i hi => hecA i hi)⟩
  have e : (fun N => ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))|) =
      fun N => ∑ j ∈ Finset.Ico (K + 1) (3 * K), |Rj n N (fun i => trunc' K (echoA n N) i) j| := by
    funext N
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [Finset.mem_Ico] at hj
    rw [coeff_trunc_high (by omega) (by omega) (echoA n N) (echoA_zero n N)]
  rw [e]
  refine cfs _ _ fun j hj => ?_
  rw [Finset.mem_Ico] at hj
  exact (DSS.EchoFreeSlowCont.Rj_cont (a := fun i N => trunc' K (echoA n N) i) (by omega) (fun i _ => htr i)).abs

theorem Bpole_cont {n N₀ : ℝ} {K : ℕ} {wd Tb Mp Mp' Mres RR : ℝ} :
    ContinuousAt (fun N => Bpole n N K wd Tb Mp Mp' Mres RR) N₀ := by
  unfold Bpole M5 kap
  fun_prop

