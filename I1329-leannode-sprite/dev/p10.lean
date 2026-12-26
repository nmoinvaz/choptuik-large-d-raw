
/-- The coefficient a_j(N) of the slow series is continuous in N at N₀ > 1 when N₀ is not one of 2, …, j. -/
theorem echoA_cont_le {n N₀ : ℝ} (hN1 : 1 < N₀) (j : ℕ) (hint : ∀ i : ℕ, 2 ≤ i → i ≤ j → N₀ ≠ i) :
    ContinuousAt (fun N => echoA n N j) N₀ := by
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    match j with
    | 0 => exact continuousAt_const
    | 1 =>
      simp only [echoA_one]
      exact continuousAt_id.div (continuousAt_id.sub continuousAt_const) (by show N₀ - 1 ≠ 0; intro h; linarith)
    | j + 2 =>
      have e : (fun N => echoA n N (j + 2)) = fun N => stepA n N (echoA n N) (j + 2) :=
        funext fun N => echoA_eq_step n N (j + 1)
      rw [e]
      simp only [stepA]
      refine ContinuousAt.div ?_ (continuousAt_const.mul (continuousAt_id.sub continuousAt_const)) ?_
      · exact DSS.EchoFreeSlowCont.Rj_cont (a := fun i N => echoA n N i) (by omega)
          (fun i hi => ih i (by omega) (fun i' h2 h3 => hint i' h2 (by omega)))
      · have := hint (j + 2) (by omega) le_rfl
        show 2 * (N₀ - ((j + 2 : ℕ) : ℝ)) ≠ 0
        intro h; apply this; linarith

