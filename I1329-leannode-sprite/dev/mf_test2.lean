import DSS.EchoFreeCapstone
import DSS.EchoFreeZero

namespace DSS.EchoFreeCont

open PowerSeries Finset DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart
open scoped PowerSeries Topology
open Filter

noncomputable section

/-- Every coefficient of F a is continuous in a. -/
def CC (F : ℝ → ℝ⟦X⟧) : Prop := ∀ i, Continuous fun a => coeff i (F a)

theorem coeff_cont_built (n : ℝ) (i : ℕ) :
    Continuous (fun a => coeff i (bS n a)) ∧ Continuous (fun a => coeff i (cS n a)) ∧
    Continuous (fun a => coeff i (pS n a)) ∧ Continuous (fun a => coeff i (mS n a)) := by
  have cadd : ∀ F G : ℝ → ℝ⟦X⟧, CC F → CC G → CC (fun a => F a + G a) := fun F G hF hG i => by
    simp only [map_add]; exact (hF i).add (hG i)
  have csub : ∀ F G : ℝ → ℝ⟦X⟧, CC F → CC G → CC (fun a => F a - G a) := fun F G hF hG i => by
    simp only [map_sub]; exact (hF i).sub (hG i)
  have cmul : ∀ F G : ℝ → ℝ⟦X⟧, CC F → CC G → CC (fun a => F a * G a) := fun F G hF hG i => by
    simp only [coeff_mul]
    exact continuous_finsetSum _ fun q _ => (hF _).mul (hG _)
  have cC : ∀ (c : ℝ) (F : ℝ → ℝ⟦X⟧), CC F → CC (fun a => C c * F a) := fun c F hF i => by
    simp only [coeff_C_mul]; exact (hF i).const_mul c
  have cconst : ∀ G : ℝ⟦X⟧, CC (fun _ => G) := fun G i => continuous_const
  have cmid : ∀ (k : ℕ) (F G : ℝ → ℝ⟦X⟧), CC F → CC G → Continuous fun a => mid k (F a) (G a) :=
    fun k F G hF hG => continuous_finsetSum _ fun q _ => (hF _).mul (hG _)
  have csumd : ∀ (k : ℕ) (F G : ℝ → ℝ⟦X⟧), CC F → CC G → Continuous fun a => sumd k (F a) (G a) :=
    fun k F G hF hG => continuous_finsetSum _ fun q _ => (hF _).mul ((hG _).mul continuous_const)
  have cpow2 : ∀ F : ℝ → ℝ⟦X⟧, CC F → CC (fun a => F a ^ 2) := fun F hF => by
    have := cmul F F hF hF
    simpa only [pow_two] using this
  have vals : ∀ (k : ℕ) (B Cc P M : ℝ → ℝ⟦X⟧), CC B → CC Cc → CC P → CC M →
      Continuous (fun a => bval n k (B a) (P a) (M a)) ∧ Continuous (fun a => cval n k (B a) (Cc a) (P a) (M a)) ∧
      Continuous (fun a => pval n k (B a) (Cc a) (P a) (M a)) ∧
      Continuous (fun a => mval n k (B a) (Cc a) (P a) (M a)) := by
    intro k B Cc P M hB hC hP hM
    have hB1 : CC (fun a => B a - 1) := csub _ _ hB (cconst 1)
    have hPM : CC (fun a => P a + M a) := cadd _ _ hP hM
    have hP2M2 : CC (fun a => P a ^ 2 + M a ^ 2) := cadd _ _ (cpow2 _ hP) (cpow2 _ hM)
    have hG : CC (fun a => Gs n (B a) (Cc a)) := by
      unfold Gs; exact cC _ _ (cmul _ _ hC hB1)
    have m1 := cmid k P P hP hP
    have m2 := cmid k M M hM hM
    have m3 := cmid k B (fun a => P a ^ 2 + M a ^ 2) hB hP2M2
    have m4 := cmid k B (fun a => B a - 1) hB hB1
    have m5 := cmid k Cc (fun a => B a - 1) hC hB1
    have m6 := cmid k (fun a => Gs n (B a) (Cc a)) P hG hP
    have m7 := cmid k Cc P hC hP
    have m8 := cmid k Cc (fun a => P a + M a) hC hPM
    have m9 := cmid k (fun a => Gs n (B a) (Cc a)) M hG hM
    have m10 := cmid k Cc M hC hM
    have s1 := csumd k Cc P hC hP
    have s2 := csumd k Cc M hC hM
    have hbv : Continuous (fun a => bval n k (B a) (P a) (M a)) := by
      unfold bval Zb; fun_prop
    have hR3 : Continuous (fun a => R3 n k (B a) (Cc a) (P a) (M a)) := by
      unfold R3; have := hP 0; have := hP (k + 1); fun_prop
    have hR4 : Continuous (fun a => R4 n k (B a) (Cc a) (P a) (M a)) := by
      unfold R4; have := hM (k + 1); fun_prop
    refine ⟨hbv, ?_, ?_, ?_⟩
    · unfold cval; fun_prop
    · unfold pval; fun_prop
    · unfold mval; fun_prop
  have stage : ∀ k : ℕ, CC (fun a => (st n a (k + 2)).1) ∧ CC (fun a => (st n a (k + 2)).2.1) ∧
      CC (fun a => (st n a (k + 2)).2.2.1) ∧ CC (fun a => (st n a (k + 2)).2.2.2) := by
    intro k
    induction k with
    | zero =>
      refine ⟨cconst 1, cconst 1, fun i => ?_, fun i => ?_⟩
      · show Continuous fun a => coeff i (C a * X : ℝ⟦X⟧)
        simp only [coeff_C_mul]; exact continuous_id.mul continuous_const
      · show Continuous fun a => coeff i (-(C a * X) : ℝ⟦X⟧)
        simp only [map_neg, coeff_C_mul]; exact (continuous_id.mul continuous_const).neg
    | succ k ih =>
      obtain ⟨hB, hC, hP, hM⟩ := ih
      obtain ⟨v1, v2, v3, v4⟩ := vals k _ _ _ _ hB hC hP hM
      refine ⟨fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_⟩
      · show Continuous fun a => coeff i ((stepSt n k (st n a (k + 2))).1)
        simp only [stepSt, map_add, coeff_C_mul, coeff_X_pow]
        exact (hB i).add (v1.mul continuous_const)
      · show Continuous fun a => coeff i ((stepSt n k (st n a (k + 2))).2.1)
        simp only [stepSt, map_add, coeff_C_mul, coeff_X_pow]
        exact (hC i).add (v2.mul continuous_const)
      · show Continuous fun a => coeff i ((stepSt n k (st n a (k + 2))).2.2.1)
        simp only [stepSt, map_add, coeff_C_mul, coeff_X_pow]
        exact (hP i).add (v3.mul continuous_const)
      · show Continuous fun a => coeff i ((stepSt n k (st n a (k + 2))).2.2.2)
        simp only [stepSt, map_add, coeff_C_mul, coeff_X_pow]
        exact (hM i).add (v4.mul continuous_const)
  rcases i with _ | k
  · simp only [bS, cS, pS, mS, coeff_mk]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> simp [st] <;> exact continuous_const
  · obtain ⟨hB, hC, hP, hM⟩ := stage k
    simp only [bS, cS, pS, mS, coeff_mk]
    exact ⟨hB (k + 1), hC (k + 1), hP (k + 1), hM (k + 1)⟩

/-- A series family with locally uniform geometric bounds and continuous coefficients has a jointly continuous sum. -/
theorem ev_joint {F : ℝ → ℝ⟦X⟧} {s : Set ℝ} {r : ℝ} {u : ℕ → ℝ} (hc : ∀ i, Continuous fun a => coeff i (F a))
    (hu : Summable u) (hb : ∀ a ∈ s, ∀ i, |coeff i (F a)| * r ^ i ≤ u i) :
    ContinuousOn (fun p : ℝ × ℝ => ev (F p.1) p.2) (s ×ˢ Metric.closedBall (0 : ℝ) r) := by
  unfold ev
  refine continuousOn_tsum (u := u) (fun i => ?_) hu (fun i p hp => ?_)
  · exact ((hc i).comp continuous_fst).mul (continuous_snd.pow i) |>.continuousOn
  · obtain ⟨ha, hx⟩ := hp
    have hx' : |p.2| ≤ r := by simpa [Real.dist_eq] using hx
    rw [Real.norm_eq_abs, abs_mul, abs_pow]
    exact le_trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) hx' i) (abs_nonneg _)) (hb p.1 ha i)

theorem center_ev_joint {n a₀ : ℝ} (hn : 1 < n) :
    ∃ r δ : ℝ, 0 < r ∧ 0 < δ ∧ δ ≤ 1 ∧ (∀ a, |a - a₀| < δ → 4 * r ≤ rho0 n a) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (cS n p.1) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (d⁄dX (cS n p.1)) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (pS n p.1) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (mS n p.1) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (sh (pS n p.1)) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (sh (mS n p.1)) p.2) (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) ∧
      ContinuousOn (fun p : ℝ × ℝ => ev (sh (sh (pS n p.1 + mS n p.1))) p.2)
        (Metric.ball a₀ δ ×ˢ Metric.closedBall (0 : ℝ) r) := by
  obtain ⟨ρm, hρm⟩ : ∃ ρm : ℝ, ρm = X0 n / (4 * (|a₀| + 2)) := ⟨_, rfl⟩
  have hX := X0_pos hn
  have hρm0 : 0 < ρm := by rw [hρm]; positivity
  refine ⟨ρm / 4, 1, by positivity, one_pos, le_rfl, fun a ha => ?_, ?_⟩
  · have h1 : |a| < |a₀| + 1 := by
      have := abs_sub_abs_le_abs_sub a a₀
      linarith
    have : rho0 n a = X0 n / (4 * (|a| + 1)) := rfl
    have h2 : 4 * (ρm / 4) ≤ rho0 n a := by
      rw [this, hρm]
      have : 4 * (X0 n / (4 * (|a₀| + 2)) / 4) = X0 n / (4 * (|a₀| + 2)) := by ring
      rw [this]
      apply div_le_div_of_nonneg_left hX.le (by positivity)
      linarith
    exact h2
  · have hρa : ∀ a, |a - a₀| < 1 → ρm ≤ rho0 n a := fun a ha => by
      have h1 : |a| < |a₀| + 1 := by
        have := abs_sub_abs_le_abs_sub a a₀
        linarith
      show ρm ≤ X0 n / (4 * (|a| + 1))
      rw [hρm]
      apply div_le_div_of_nonneg_left hX.le (by positivity)
      linarith
    have hsh : ∀ (f : ℝ⟦X⟧) (M a : ℝ), |a - a₀| < 1 → (∀ i, |coeff i f| * rho0 n a ^ i ≤ M) →
        ∀ j i : ℕ, |coeff (i + j) f| * (ρm / 4) ^ i ≤ M / ρm ^ j * (1 / 4) ^ i := by
      intro f M a ha hM j i
      have hρ := hρa a ha
      have hρ0 : 0 < rho0 n a := lt_of_lt_of_le hρm0 hρ
      have h1 := hM (i + j)
      have hM0 : 0 ≤ M := le_trans (by positivity) h1
      have h2 : |coeff (i + j) f| * rho0 n a ^ i ≤ M / rho0 n a ^ j := by
        rw [le_div_iff₀ (by positivity)]
        calc |coeff (i + j) f| * rho0 n a ^ i * rho0 n a ^ j = |coeff (i + j) f| * rho0 n a ^ (i + j) := by
              rw [pow_add]; ring
          _ ≤ M := h1
      have h3 : M / rho0 n a ^ j ≤ M / ρm ^ j :=
        div_le_div_of_nonneg_left hM0 (by positivity) (pow_le_pow_left₀ hρm0.le hρ j)
      have h4 : (ρm / 4) ^ i ≤ rho0 n a ^ i * (1 / 4) ^ i := by
        rw [← mul_pow]; exact pow_le_pow_left₀ (by positivity) (by linarith) i
      calc |coeff (i + j) f| * (ρm / 4) ^ i ≤ |coeff (i + j) f| * (rho0 n a ^ i * (1 / 4) ^ i) :=
            mul_le_mul_of_nonneg_left h4 (abs_nonneg _)
        _ = (|coeff (i + j) f| * rho0 n a ^ i) * (1 / 4) ^ i := by ring
        _ ≤ (M / ρm ^ j) * (1 / 4) ^ i := by gcongr; exact h2.trans h3
    have hgeo : ∀ K : ℝ, Summable fun i : ℕ => K * (1 / 4 : ℝ) ^ i := fun K =>
      (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left K
    have hgeo' : ∀ K : ℝ, Summable fun i : ℕ => K * (((i : ℝ) + 1) * (1 / 4 : ℝ) ^ i) := fun K => by
      refine Summable.mul_left _ ?_
      have h1 := summable_pow_mul_geometric_of_norm_lt_one 1 (r := (1 / 4 : ℝ)) (by norm_num)
      have h2 := summable_geometric_of_lt_one (r := (1 / 4 : ℝ)) (by norm_num) (by norm_num)
      simpa [add_mul] using h1.add h2
    have hb := fun a (ha : |a - a₀| < 1) => (coeff_bound hn (built_rec n a))
    have hS : ∀ a ∈ Metric.ball a₀ 1, |a - a₀| < 1 := fun a ha => by simpa [Real.dist_eq] using ha
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · refine ev_joint (u := fun i => 2 * (1 / 4) ^ i) (fun i => (coeff_cont_built n i).2.1) (hgeo 2)
        (fun a ha i => ?_)
      simpa using hsh (cS n a) 2 a (hS a ha) (fun i => (hb a (hS a ha) i).2.1) 0 i
    · refine ev_joint (F := fun a => d⁄dX (cS n a)) (u := fun i => 2 / ρm ^ 1 * (((i : ℝ) + 1) * (1 / 4) ^ i))
        (fun i => ?_) (hgeo' (2 / ρm ^ 1)) (fun a ha i => ?_)
      · simp only [coeff_derivative]; exact (coeff_cont_built n (i + 1)).2.1.mul continuous_const
      · simp only [coeff_derivative]
        have := hsh (cS n a) 2 a (hS a ha) (fun i => (hb a (hS a ha) i).2.1) 1 i
        rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (i : ℝ) + 1)]
        calc |coeff (i + 1) (cS n a)| * ((i : ℝ) + 1) * (ρm / 4) ^ i
            = ((i : ℝ) + 1) * (|coeff (i + 1) (cS n a)| * (ρm / 4) ^ i) := by ring
          _ ≤ ((i : ℝ) + 1) * (2 / ρm ^ 1 * (1 / 4) ^ i) := mul_le_mul_of_nonneg_left this (by positivity)
          _ = _ := by ring
    · refine ev_joint (u := fun i => 1 * (1 / 4) ^ i) (fun i => (coeff_cont_built n i).2.2.1) (hgeo 1)
        (fun a ha i => ?_)
      simpa using hsh (pS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.1) 0 i
    · refine ev_joint (u := fun i => 1 * (1 / 4) ^ i) (fun i => (coeff_cont_built n i).2.2.2) (hgeo 1)
        (fun a ha i => ?_)
      simpa using hsh (mS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.2) 0 i
    · refine ev_joint (F := fun a => sh (pS n a)) (u := fun i => 1 / ρm ^ 1 * (1 / 4) ^ i) (fun i => ?_) (hgeo _) (fun a ha i => ?_)
      · simp only [coeff_sh]; exact (coeff_cont_built n (i + 1)).2.2.1
      · simp only [coeff_sh]
        exact hsh (pS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.1) 1 i
    · refine ev_joint (F := fun a => sh (mS n a)) (u := fun i => 1 / ρm ^ 1 * (1 / 4) ^ i) (fun i => ?_) (hgeo _) (fun a ha i => ?_)
      · simp only [coeff_sh]; exact (coeff_cont_built n (i + 1)).2.2.2
      · simp only [coeff_sh]
        exact hsh (mS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.2) 1 i
    · refine ev_joint (F := fun a => sh (sh (pS n a + mS n a))) (u := fun i => 2 / ρm ^ 2 * (1 / 4) ^ i) (fun i => ?_) (hgeo _) (fun a ha i => ?_)
      · simp only [coeff_sh, map_add]; exact (coeff_cont_built n (i + 1 + 1)).2.2.1.add (coeff_cont_built n (i + 1 + 1)).2.2.2
      · simp only [coeff_sh, map_add]
        have h1 := hsh (pS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.1) 2 i
        have h2 := hsh (mS n a) 1 a (hS a ha) (fun i => (hb a (hS a ha) i).2.2.2) 2 i
        calc |coeff (i + 1 + 1) (pS n a) + coeff (i + 1 + 1) (mS n a)| * (ρm / 4) ^ i
            ≤ (|coeff (i + 1 + 1) (pS n a)| + |coeff (i + 1 + 1) (mS n a)|) * (ρm / 4) ^ i :=
              mul_le_mul_of_nonneg_right (abs_add_le _ _) (by positivity)
          _ = |coeff (i + 1 + 1) (pS n a)| * (ρm / 4) ^ i + |coeff (i + 1 + 1) (mS n a)| * (ρm / 4) ^ i := by ring
          _ ≤ 1 / ρm ^ 2 * (1 / 4) ^ i + 1 / ρm ^ 2 * (1 / 4) ^ i := add_le_add h1 h2
          _ = 2 / ρm ^ 2 * (1 / 4) ^ i := by ring

/-- **The start in the cone, uniform in a near a₀.** -/
theorem center_start_unif {n a₀ : ℝ} (hn : 1 < n) (ha₀ : 0 < a₀) :
    ∃ δ x₁ : ℝ, 0 < δ ∧ 0 < x₁ ∧
      (∀ a, |a - a₀| < δ → 0 < a ∧ x₁ < rho0 n a ∧ ∀ x ∈ Set.Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧
        yc n a x * chic n a x < 1 ∧ 0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) ∧
      ContinuousAt (fun a => yc n a x₁) a₀ ∧ ContinuousAt (fun a => chic n a x₁) a₀ := by
  obtain ⟨r, δ₁, hr, hδ₁, hδ1, hρ, hc, hc', hp, hm, hsp, hsm, hss⟩ := center_ev_joint (n := n) (a₀ := a₀) hn
  have hS : Metric.ball a₀ δ₁ ×ˢ Metric.closedBall (0 : ℝ) r ∈ 𝓝 (a₀, (0 : ℝ)) :=
    prod_mem_nhds (Metric.ball_mem_nhds _ hδ₁) (Metric.closedBall_mem_nhds _ hr)
  have kc := hc.continuousAt hS
  have kc' := hc'.continuousAt hS
  have kp := hp.continuousAt hS
  have km := hm.continuousAt hS
  have ksp := hsp.continuousAt hS
  have ksm := hsm.continuousAt hS
  have kss := hss.continuousAt hS
  obtain ⟨b0, c0, p0, m0⟩ := coeff_zero_built n a₀
  have hC0 : ev (cS n a₀) 0 = 1 := by rw [ev_zero, c0]
  have hE0 := Ec_zero hn ha₀
  have kEc : ContinuousAt (fun p : ℝ × ℝ => Ec n p.1 p.2) (a₀, 0) := by
    unfold Ec
    exact ((ksp.sub ksm).sub (kc.mul kss)).div (continuous_const.mul continuous_fst).continuousAt (by simp; exact ha₀.ne')
  have hnn : n / (n + 1) < 1 := by rw [div_lt_one (by linarith)]; linarith
  have hnp : 0 < n / (n + 1) := by positivity
  have e1 : ∀ᶠ p : ℝ × ℝ in 𝓝 (a₀, 0), 0 < Ec n p.1 p.2 :=
    (continuousAt_const : ContinuousAt (fun _ : ℝ × ℝ => (0 : ℝ)) (a₀, 0)).eventually_lt kEc (by simp only [hE0]; exact hnp)
  have e2 : ∀ᶠ p : ℝ × ℝ in 𝓝 (a₀, 0), ev (cS n p.1) p.2 * Ec n p.1 p.2 < 1 :=
    (kc.mul kEc).eventually_lt (continuousAt_const : ContinuousAt (fun _ : ℝ × ℝ => (1 : ℝ)) (a₀, 0))
      (by show ev (cS n a₀) 0 * Ec n a₀ 0 < 1; rw [hC0, hE0, one_mul]; exact hnn)
  have e3 : ∀ᶠ p : ℝ × ℝ in 𝓝 (a₀, 0), 0 < 2 * (ev (cS n p.1) p.2 - p.2) * Ec n p.1 p.2 - (1 - p.2 * Ec n p.1 p.2) ^ 2 := by
    have hcont : ContinuousAt (fun p : ℝ × ℝ => 2 * (ev (cS n p.1) p.2 - p.2) * Ec n p.1 p.2 - (1 - p.2 * Ec n p.1 p.2) ^ 2) (a₀, 0) :=
      ((continuousAt_const.mul (kc.sub continuous_snd.continuousAt)).mul kEc).sub
        ((continuousAt_const.sub (continuous_snd.continuousAt.mul kEc)).pow 2)
    refine (continuousAt_const : ContinuousAt (fun _ : ℝ × ℝ => (0 : ℝ)) (a₀, 0)).eventually_lt hcont ?_
    show (0 : ℝ) < 2 * (ev (cS n a₀) 0 - 0) * Ec n a₀ 0 - (1 - 0 * Ec n a₀ 0) ^ 2
    rw [hC0, hE0]
    have : 2 * (1 - 0) * (n / (n + 1)) - (1 - 0 * (n / (n + 1))) ^ 2 = (n - 1) / (n + 1) := by field_simp; ring
    rw [this]
    exact div_pos (by linarith) (by linarith)
  have e4 : ∀ᶠ p : ℝ × ℝ in 𝓝 (a₀, 0), p.2 < ev (cS n p.1) p.2 :=
    (continuous_snd.continuousAt : ContinuousAt (fun p : ℝ × ℝ => p.2) (a₀, 0)).eventually_lt kc (by simp [hC0])
  have e6 : ∀ᶠ p : ℝ × ℝ in 𝓝 (a₀, 0), ev (d⁄dX (cS n p.1)) p.2 * p.2 - ev (cS n p.1) p.2 < 0 := by
    have hcont : ContinuousAt (fun p : ℝ × ℝ => ev (d⁄dX (cS n p.1)) p.2 * p.2 - ev (cS n p.1) p.2) (a₀, 0) :=
      (kc'.mul continuous_snd.continuousAt).sub kc
    refine hcont.eventually_lt (continuousAt_const : ContinuousAt (fun _ : ℝ × ℝ => (0 : ℝ)) (a₀, 0)) ?_
    show ev (d⁄dX (cS n a₀)) 0 * 0 - ev (cS n a₀) 0 < 0
    rw [hC0]; norm_num
  obtain ⟨ε, hε, hall⟩ := Metric.eventually_nhds_iff.mp (e1.and (e2.and (e3.and (e4.and e6))))
  obtain ⟨hr1, hr2⟩ : 0 < min (ε / 2) (r / 2) ∧ 0 < min ε (min δ₁ (a₀ / 2)) :=
    ⟨lt_min (by linarith) (by linarith), lt_min hε (lt_min hδ₁ (by linarith))⟩
  have hx1 : (min (ε / 2) (r / 2)) ∈ Metric.ball (0 : ℝ) r := by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos hr1]
    exact lt_of_le_of_lt (min_le_right _ _) (by linarith)
  have hnh : Metric.ball a₀ δ₁ ×ˢ Metric.ball (0 : ℝ) r ∈ 𝓝 (a₀, min (ε / 2) (r / 2)) :=
    prod_mem_nhds (Metric.ball_mem_nhds _ hδ₁) (Metric.isOpen_ball.mem_nhds hx1)
  have hsub : Metric.ball a₀ δ₁ ×ˢ Metric.ball (0 : ℝ) r ⊆ Metric.ball a₀ δ₁ ×ˢ Metric.closedBall (0 : ℝ) r :=
    Set.prod_mono subset_rfl Metric.ball_subset_closedBall
  have hcc : ContinuousAt (fun p : ℝ × ℝ => ev (cS n p.1) p.2) (a₀, min (ε / 2) (r / 2)) :=
    (hc.mono hsub).continuousAt hnh
  have hpp : ContinuousAt (fun p : ℝ × ℝ => ev (pS n p.1) p.2) (a₀, min (ε / 2) (r / 2)) :=
    (hp.mono hsub).continuousAt hnh
  have hcomp : ∀ {g : ℝ × ℝ → ℝ}, ContinuousAt g (a₀, min (ε / 2) (r / 2)) →
      ContinuousAt (fun a : ℝ => g (a, min (ε / 2) (r / 2))) a₀ := fun hg =>
    hg.comp (f := fun a : ℝ => (a, min (ε / 2) (r / 2))) (continuousAt_id.prodMk continuousAt_const)
  have h1 : ContinuousAt (fun a => yc n a (min (ε / 2) (r / 2))) a₀ := by
    unfold yc; exact (hcomp hcc).div_const _
  refine ⟨min ε (min δ₁ (a₀ / 2)), min (ε / 2) (r / 2), hr2, hr1, fun a haδ => ?_, h1, ?_⟩
  · have haε : |a - a₀| < ε := lt_of_lt_of_le haδ (min_le_left _ _)
    have haδ₁ : |a - a₀| < δ₁ := lt_of_lt_of_le haδ ((min_le_right _ _).trans (min_le_left _ _))
    have ha2 : |a - a₀| < a₀ / 2 := lt_of_lt_of_le haδ ((min_le_right _ _).trans (min_le_right _ _))
    have hapos : 0 < a := by have := (abs_lt.mp ha2).1; linarith
    have hx1ρ : min (ε / 2) (r / 2) < rho0 n a := by
      have := hρ a haδ₁
      have : min (ε / 2) (r / 2) ≤ r / 2 := min_le_right _ _
      linarith
    refine ⟨hapos, hx1ρ, fun x hx => ?_⟩
    have hx0 : 0 < x := hx.1
    have hxε : x < ε := lt_of_le_of_lt hx.2 (lt_of_le_of_lt (min_le_left _ _) (by linarith))
    have hdist : dist (a, x) (a₀, (0 : ℝ)) < ε := by
      rw [Prod.dist_eq]
      refine max_lt (by simpa [Real.dist_eq] using haε) ?_
      rw [Real.dist_eq, sub_zero, abs_of_pos hx0]; exact hxε
    obtain ⟨h1, h2, h3, h4, h6⟩ := hall hdist
    have hxρ : |x| < rho0 n a := by
      rw [abs_of_pos hx0]
      exact lt_of_le_of_lt hx.2 hx1ρ
    have hch := chic_eq hn hapos.ne' hxρ hx0.ne'
    have hy : yc n a x * chic n a x = ev (cS n a) x * Ec n a x := by
      rw [hch]; unfold yc; field_simp
    refine ⟨h4, by rw [hch]; exact mul_pos hx0 h1, by rw [hy]; exact h2, ?_, ?_⟩
    · have : gg (yc n a x) (chic n a x) = 2 * (ev (cS n a) x - x) * Ec n a x - (1 - x * Ec n a x) ^ 2 := by
        unfold gg
        rw [hch]; unfold yc; field_simp
      rw [this]; exact h3
    · unfold dyc
      exact div_neg_of_neg_of_pos h6 (by positivity)
  · unfold chic
    exact continuousAt_const.sub ((((h1.sub continuousAt_const).mul (hcomp hpp))).div continuousAt_id ha₀.ne')

end

end DSS.EchoFreeCont

namespace DSS.EchoFreeFlow

open Set Filter Topology DSS.EchoFreeCone

noncomputable section

/-- `fld` is Lipschitz in all four of its arguments on a box with y ≥ a > 1, 0 ≤ χ ≤ 1/a. -/
theorem fld_lip_joint {κhi Nlo Nhi a b : ℝ} (ha : 1 < a) :
    ∃ K : NNReal, LipschitzOnWith K (fun p : ℝ × ℝ × ℝ × ℝ => fld p.1 p.2.1 p.2.2.1 p.2.2.2)
      (Icc 0 κhi ×ˢ Icc Nlo Nhi ×ˢ Icc a b ×ˢ Icc 0 (1 / a)) := by
  have hcd : ContDiffOn ℝ 1 (fun p : ℝ × ℝ × ℝ × ℝ => fld p.1 p.2.1 p.2.2.1 p.2.2.2)
      (Icc 0 κhi ×ˢ Icc Nlo Nhi ×ˢ Icc a b ×ˢ Icc 0 (1 / a)) := by
    unfold fld br
    refine ContDiffOn.div ?_ ?_ ?_
    · fun_prop
    · fun_prop
    · intro p hp
      have := br_pos hp.1.1 (lt_of_lt_of_le ha hp.2.2.1.1) p.2.2.2
      unfold br at this
      exact this.ne'
  have hcvx : Convex ℝ (Icc 0 κhi ×ˢ Icc Nlo Nhi ×ˢ Icc a b ×ˢ Icc 0 (1 / a)) :=
    (convex_Icc _ _).prod ((convex_Icc _ _).prod ((convex_Icc _ _).prod (convex_Icc _ _)))
  have hcpt : IsCompact (Icc 0 κhi ×ˢ Icc Nlo Nhi ×ˢ Icc a b ×ˢ Icc 0 (1 / a)) :=
    isCompact_Icc.prod (isCompact_Icc.prod (isCompact_Icc.prod isCompact_Icc))
  obtain ⟨K, hK⟩ := hcd.exists_lipschitzOnWith (by norm_num) hcvx hcpt
  exact ⟨K, hK⟩

/-- **Grönwall in the cone, backward in y.** Two solutions of the plane system with parameters (κ, N), (κ', N') on [a, b]
inside the cone differ at y by at most `gronwallBound δ K (K (|κ − κ'| + |N − N'|)) (b − y)` when they differ by at most δ at b. -/
theorem flow_compare {κhi Nlo Nhi a b : ℝ} (ha : 1 < a) :
    ∃ K : ℝ, 0 < K ∧ ∀ (c κ κ' N N' δ : ℝ) (χ χ' : ℝ → ℝ), a ≤ c → c ≤ b →
      0 ≤ κ → κ ≤ κhi → 0 ≤ κ' → κ' ≤ κhi → Nlo ≤ N → N ≤ Nhi → Nlo ≤ N' → N' ≤ Nhi →
      (∀ y ∈ Icc a c, HasDerivWithinAt χ (fld κ N y (χ y)) (Icc a c) y) →
      (∀ y ∈ Icc a c, 0 < χ y ∧ y * χ y < 1) →
      (∀ y ∈ Icc a c, HasDerivWithinAt χ' (fld κ' N' y (χ' y)) (Icc a c) y) →
      (∀ y ∈ Icc a c, 0 < χ' y ∧ y * χ' y < 1) →
      |χ c - χ' c| ≤ δ →
      ∀ y ∈ Icc a c, |χ y - χ' y| ≤ gronwallBound δ K (K * (|κ - κ'| + |N - N'|)) (c - y) := by
  obtain ⟨K0, hK0⟩ := fld_lip_joint (κhi := κhi) (Nlo := Nlo) (Nhi := Nhi) (a := a) (b := b) ha
  refine ⟨(K0 : ℝ) + 1, by positivity, ?_⟩
  intro c κ κ' N N' δ χ χ' hac hcb hκ0 hκ1 hκ0' hκ1' hN0 hN1 hN0' hN1' hχd hχc hχ'd hχ'c hδ
  have hy1 : ∀ y ∈ Icc a b, 1 < y := fun y hy => lt_of_lt_of_le ha hy.1
  have hsubc : Icc a c ⊆ Icc a b := Icc_subset_Icc le_rfl hcb
  have hmem : ∀ {y u : ℝ}, y ∈ Icc a b → 0 < u → y * u < 1 → u ∈ Icc 0 (1 / y) := by
    intro y u hy h0 h1
    have hyp : 0 < y := by linarith [hy1 y hy]
    exact ⟨h0.le, by rw [le_div_iff₀ hyp]; linarith⟩
  have hbox : ∀ {κ N y u : ℝ}, 0 ≤ κ → κ ≤ κhi → Nlo ≤ N → N ≤ Nhi → y ∈ Icc a b → u ∈ Icc 0 (1 / y) →
      (κ, N, y, u) ∈ Icc 0 κhi ×ˢ Icc Nlo Nhi ×ˢ Icc a b ×ˢ Icc 0 (1 / a) := by
    intro κ N y u h1 h2 h3 h4 hy hu
    refine ⟨⟨h1, h2⟩, ⟨h3, h4⟩, hy, hu.1, hu.2.trans ?_⟩
    exact one_div_le_one_div_of_le (by linarith) hy.1
  set K' : NNReal := K0 + 1 with hK'
  have hKc : ((K' : NNReal) : ℝ) = (K0 : ℝ) + 1 := by simp [hK']
  have hlip : ∀ y ∈ Icc a b, LipschitzOnWith K' (fun u => fld κ' N' y u) (Icc 0 (1 / y)) := by
    intro y hy
    refine LipschitzOnWith.of_dist_le_mul fun u hu v hv => ?_
    have := hK0.dist_le_mul _ (hbox hκ0' hκ1' hN0' hN1' hy hu) _ (hbox hκ0' hκ1' hN0' hN1' hy hv)
    have e : dist ((κ', N', y, u) : ℝ × ℝ × ℝ × ℝ) (κ', N', y, v) = dist u v := by
      simp [Prod.dist_eq]
    rw [e] at this
    refine this.trans ?_
    have : (K0 : ℝ) ≤ K' := by rw [hKc]; linarith
    exact mul_le_mul_of_nonneg_right this dist_nonneg
  set f : ℝ → ℝ := fun t => χ (-t) with hf
  set g : ℝ → ℝ := fun t => χ' (-t) with hg
  have hnh : ∀ t ∈ Ico (-c) (-a), Icc a c ∈ 𝓝[Iic (-t)] (-t) := fun t ht => by
    have hlt : a < -t := by linarith [ht.2]
    exact mem_nhdsLE_iff_exists_Icc_subset.2 ⟨a, hlt, Icc_subset_Icc le_rfl (by linarith [ht.1])⟩
  have hfd : ∀ {κ N : ℝ} {cc : ℝ → ℝ}, (∀ y ∈ Icc a c, HasDerivWithinAt cc (fld κ N y (cc y)) (Icc a c) y) →
      ∀ t ∈ Ico (-c) (-a), HasDerivWithinAt (fun t => cc (-t)) (-fld κ N (-t) (cc (-t))) (Ici t) t := by
    intro κ N cc hc t ht
    have hy : -t ∈ Icc a c := ⟨by linarith [ht.2], by linarith [ht.1]⟩
    have h1 := (hc (-t) hy).mono_of_mem_nhdsWithin (hnh t ht)
    have h2 : HasDerivWithinAt (fun t : ℝ => -t) (-1) (Ici t) t := (hasDerivWithinAt_id t (Ici t)).neg
    have hmaps : MapsTo (fun t : ℝ => -t) (Ici t) (Iic (-t)) := fun s hs => by
      simp only [mem_Iic, mem_Ici] at *; linarith
    have h3 := h1.scomp t h2 hmaps
    refine h3.congr_deriv ?_
    simp only [smul_eq_mul]; ring
  have hcont : ∀ {κ N : ℝ} {cc : ℝ → ℝ}, (∀ y ∈ Icc a c, HasDerivWithinAt cc (fld κ N y (cc y)) (Icc a c) y) →
      ContinuousOn (fun t => cc (-t)) (Icc (-c) (-a)) := by
    intro κ N cc hc
    have h1 : ContinuousOn cc (Icc a c) := fun y hy => (hc y hy).continuousWithinAt
    exact h1.comp continuousOn_neg (fun t ht => ⟨by linarith [ht.2], by linarith [ht.1]⟩)
  have key := dist_le_of_approx_trajectories_ODE_of_mem (v := fun t u => -fld κ' N' (-t) u)
    (s := fun t => Icc 0 (1 / (-t))) (K := K') (f := f) (g := g)
    (f' := fun t => -fld κ N (-t) (χ (-t))) (g' := fun t => -fld κ' N' (-t) (χ' (-t)))
    (a := -c) (b := -a) (εf := (K' : ℝ) * (|κ - κ'| + |N - N'|)) (εg := 0) (δ := δ) ?_ (hcont hχd) (hfd hχd) ?_ ?_
    (hcont hχ'd) (hfd hχ'd) ?_ ?_ ?_
  · intro y hy
    have := key (-y) ⟨by linarith [hy.2], by linarith [hy.1]⟩
    simp only [hf, hg, neg_neg, Real.dist_eq] at this
    have e : -y - -c = c - y := by ring
    rw [e, add_zero] at this
    rw [← hKc]
    exact this
  · intro t ht
    have hy : -t ∈ Icc a b := hsubc ⟨by linarith [ht.2], by linarith [ht.1]⟩
    have h := hlip (-t) hy
    refine LipschitzOnWith.of_dist_le_mul fun u hu v hv => ?_
    have := h.dist_le_mul u hu v hv
    simp only [Real.dist_eq] at this ⊢
    rw [show -fld κ' N' (-t) u - -fld κ' N' (-t) v = -(fld κ' N' (-t) u - fld κ' N' (-t) v) by ring, abs_neg]
    exact this
  · intro t ht
    have hyc : -t ∈ Icc a c := ⟨by linarith [ht.2], by linarith [ht.1]⟩
    have hy : -t ∈ Icc a b := hsubc hyc
    have hu := hmem hy (hχc (-t) hyc).1 (hχc (-t) hyc).2
    have := hK0.dist_le_mul _ (hbox hκ0 hκ1 hN0 hN1 hy hu) _ (hbox hκ0' hκ1' hN0' hN1' hy hu)
    have e : dist ((κ, N, -t, χ (-t)) : ℝ × ℝ × ℝ × ℝ) (κ', N', -t, χ (-t)) ≤ |κ - κ'| + |N - N'| := by
      simp only [Prod.dist_eq, Real.dist_eq, dist_self]
      refine max_le ?_ (max_le ?_ (by positivity))
      · linarith [abs_nonneg (N - N')]
      · linarith [abs_nonneg (κ - κ')]
    simp only [Real.dist_eq] at this ⊢
    rw [show -fld κ N (-t) (χ (-t)) - -fld κ' N' (-t) (χ (-t)) =
      -(fld κ N (-t) (χ (-t)) - fld κ' N' (-t) (χ (-t))) by ring, abs_neg]
    refine this.trans ?_
    have hK0K : (K0 : ℝ) ≤ K' := by rw [hKc]; linarith
    calc (K0 : ℝ) * dist ((κ, N, -t, χ (-t)) : ℝ × ℝ × ℝ × ℝ) (κ', N', -t, χ (-t)) ≤ K' * (|κ - κ'| + |N - N'|) := by
          exact mul_le_mul hK0K e dist_nonneg (by positivity)
      _ = _ := by ring
  · intro t ht
    have hyc : -t ∈ Icc a c := ⟨by linarith [ht.2], by linarith [ht.1]⟩
    exact hmem (hsubc hyc) (hχc (-t) hyc).1 (hχc (-t) hyc).2
  · intro t ht
    simp [hg]
  · intro t ht
    have hyc : -t ∈ Icc a c := ⟨by linarith [ht.2], by linarith [ht.1]⟩
    exact hmem (hsubc hyc) (hχ'c (-t) hyc).1 (hχ'c (-t) hyc).2
  · simpa [hf, hg, Real.dist_eq] using hδ

/-- A solution in the cone is Lipschitz in y with constant 2N/(a² − 1). -/
theorem chi_lip {κ N a b : ℝ} {χ : ℝ → ℝ} (hκ : 0 ≤ κ) (hN : 0 < N) (ha : 1 < a)
    (hd : ∀ y ∈ Icc a b, HasDerivWithinAt χ (fld κ N y (χ y)) (Icc a b) y)
    (hc : ∀ y ∈ Icc a b, 0 < χ y ∧ y * χ y < 1) {y y' : ℝ} (hy : y ∈ Icc a b) (hy' : y' ∈ Icc a b) :
    |χ y - χ y'| ≤ 2 * N / (a ^ 2 - 1) * |y - y'| := by
  have := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le (f := χ) (f' := fun y => fld κ N y (χ y))
    (s := Icc a b) (C := 2 * N / (a ^ 2 - 1)) hd (fun x hx => ?_) (convex_Icc a b) hy' hy
  · simpa [Real.norm_eq_abs] using this
  · have hxp : 0 < x := by linarith [hx.1]
    obtain ⟨h0, h1⟩ := hc x hx
    rw [Real.norm_eq_abs]
    exact fld_bound hκ hN ha hx h0.le (by rw [le_div_iff₀ hxp]; linarith)

/-- **Continuity of the plane flow in the parameter and the start.** If the starts (Y N, X N) are continuous at N₀ and the
solutions χ N of dχ/dy = `fld` with κ = 2N/n − 1 on (1, Y N] stay in the cone, then N ↦ χ N y₀ is continuous at N₀
for every y₀ in (1, Y N₀). -/
theorem flow_cont {n N0 y0 : ℝ} {Y X : ℝ → ℝ} {χ : ℝ → ℝ → ℝ} (hn : 1 < n) (hN0 : 0 < N0)
    (hY : ContinuousAt Y N0) (hX : ContinuousAt X N0) (hy0 : 1 < y0) (hy0Y : y0 < Y N0)
    (hsol : ∀ᶠ N in 𝓝 N0, n / 2 < N ∧ (∀ y ∈ Ioc 1 (Y N), HasDerivWithinAt (χ N) (fld (2 * N / n - 1) N y (χ N y)) (Ioc 1 (Y N)) y) ∧
      (∀ y ∈ Ioc 1 (Y N), 0 < χ N y ∧ y * χ N y < 1) ∧ χ N (Y N) = X N) :
    ContinuousAt (fun N => χ N y0) N0 := by
  have hn0 : 0 < n := by linarith
  obtain ⟨hnN0, -⟩ := hsol.self_of_nhds
  set κhi : ℝ := 2 * (2 * N0) / n - 1 with hκhi
  obtain ⟨K, hK, hcmp⟩ := flow_compare (κhi := κhi) (Nlo := N0 / 2) (Nhi := 2 * N0) (a := y0) (b := Y N0) hy0
  set M : ℝ := 2 * (2 * N0) / (y0 ^ 2 - 1) with hM
  have hy02 : 0 < y0 ^ 2 - 1 := by nlinarith
  have hM0 : 0 ≤ M := by positivity
  have hev : ∀ᶠ N in 𝓝 N0, N0 / 2 < N ∧ N < 2 * N0 ∧ y0 < Y N := by
    have h1 : ∀ᶠ N in 𝓝 N0, N0 / 2 < N := lt_mem_nhds (show N0 / 2 < N0 by linarith)
    have h2 : ∀ᶠ N in 𝓝 N0, N < 2 * N0 := gt_mem_nhds (show N0 < 2 * N0 by linarith)
    exact h1.and (h2.and (hY.eventually (lt_mem_nhds hy0Y)))
  set δf : ℝ → ℝ := fun N => |X N - X N0| + M * |Y N - Y N0| with hδf
  set εf : ℝ → ℝ := fun N => K * (|(2 * N / n - 1) - (2 * N0 / n - 1)| + |N - N0|) with hεf
  have hG : ContinuousAt (fun N => gronwallBound (δf N) K (εf N) (Y N0 - y0)) N0 := by
    have hform : ∀ N, gronwallBound (δf N) K (εf N) (Y N0 - y0) =
        δf N * Real.exp (K * (Y N0 - y0)) + εf N / K * (Real.exp (K * (Y N0 - y0)) - 1) := fun N => by
      rw [gronwallBound_of_K_ne_0 hK.ne']
    simp only [hform]
    have c1 : ContinuousAt δf N0 := by
      simp only [hδf]
      exact ((hX.sub continuousAt_const).abs).add (((hY.sub continuousAt_const).abs).const_mul M)
    have c2 : ContinuousAt εf N0 := by
      simp only [hεf]
      refine continuousAt_const.mul (ContinuousAt.add ?_ ?_)
      · exact (((continuousAt_const.mul continuousAt_id).div_const n).sub continuousAt_const |>.sub continuousAt_const).abs
      · exact (continuousAt_id.sub continuousAt_const).abs
    exact (c1.mul continuousAt_const).add ((c2.div_const K).mul continuousAt_const)
  have hG0 : gronwallBound (δf N0) K (εf N0) (Y N0 - y0) = 0 := by
    have h1 : δf N0 = 0 := by simp [hδf]
    have h2 : εf N0 = 0 := by simp [hεf]
    rw [h1, h2, gronwallBound_ε0_δ0]
  have hGt := hG.tendsto
  rw [hG0] at hGt
  show Tendsto (fun N => χ N y0) (𝓝 N0) (𝓝 (χ N0 y0))
  rw [tendsto_iff_dist_tendsto_zero]
  refine squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg) ?_ hGt
  obtain ⟨-, hd0, hc0, hinit0⟩ := hsol.self_of_nhds
  filter_upwards [hev, hsol] with N hN hsolN
  obtain ⟨hN1, hN2, hyN⟩ := hN
  obtain ⟨hnN, hdN, hcN, hinit⟩ := hsolN
  have hN0pos : 0 < N := by linarith
  have hc1 : y0 ≤ min (Y N) (Y N0) := le_min hyN.le hy0Y.le
  have hc2 : min (Y N) (Y N0) ≤ Y N0 := min_le_right _ _
  have hsubN : Icc y0 (min (Y N) (Y N0)) ⊆ Ioc 1 (Y N) := fun y hy => ⟨by linarith [hy.1], hy.2.trans (min_le_left _ _)⟩
  have hsub0 : Icc y0 (min (Y N) (Y N0)) ⊆ Ioc 1 (Y N0) := fun y hy => ⟨by linarith [hy.1], hy.2.trans (min_le_right _ _)⟩
  have hκN : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκ0 : 0 ≤ 2 * N0 / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκN' : 2 * N / n - 1 ≤ κhi := by
    rw [hκhi]; have : 2 * N / n ≤ 2 * (2 * N0) / n := by gcongr
    linarith
  have hκ0' : 2 * N0 / n - 1 ≤ κhi := by
    rw [hκhi]; have : 2 * N0 / n ≤ 2 * (2 * N0) / n := by gcongr; linarith
    linarith
  have hinitd : |χ N (min (Y N) (Y N0)) - χ N0 (min (Y N) (Y N0))| ≤ δf N := by
    have hlN : ∀ {y y' : ℝ}, y ∈ Icc y0 (Y N) → y' ∈ Icc y0 (Y N) → |χ N y - χ N y'| ≤ 2 * N / (y0 ^ 2 - 1) * |y - y'| :=
      fun {y y'} hy hy' => chi_lip (κ := 2 * N / n - 1) (N := N) (a := y0) (b := Y N) hκN hN0pos hy0
        (fun y hy => (hdN y ⟨by linarith [hy.1], hy.2⟩).mono (fun z hz => ⟨by linarith [hz.1], hz.2⟩))
        (fun y hy => hcN y ⟨by linarith [hy.1], hy.2⟩) hy hy'
    have hl0 : ∀ {y y' : ℝ}, y ∈ Icc y0 (Y N0) → y' ∈ Icc y0 (Y N0) → |χ N0 y - χ N0 y'| ≤ 2 * N0 / (y0 ^ 2 - 1) * |y - y'| :=
      fun {y y'} hy hy' => chi_lip (κ := 2 * N0 / n - 1) (N := N0) (a := y0) (b := Y N0) hκ0 hN0 hy0
        (fun y hy => (hd0 y ⟨by linarith [hy.1], hy.2⟩).mono (fun z hz => ⟨by linarith [hz.1], hz.2⟩))
        (fun y hy => hc0 y ⟨by linarith [hy.1], hy.2⟩) hy hy'
    have hMN : 2 * N / (y0 ^ 2 - 1) ≤ M := by rw [hM]; gcongr
    have hMN0 : 2 * N0 / (y0 ^ 2 - 1) ≤ M := by rw [hM]; gcongr; linarith
    rcases le_total (Y N) (Y N0) with h | h
    · rw [min_eq_left h, hinit]
      have h1 := hl0 (y := Y N) (y' := Y N0) ⟨hyN.le, h⟩ ⟨hy0Y.le, le_rfl⟩
      rw [hinit0] at h1
      have h2 : |χ N0 (Y N) - X N0| ≤ M * |Y N - Y N0| :=
        h1.trans (mul_le_mul_of_nonneg_right hMN0 (abs_nonneg _))
      calc |X N - χ N0 (Y N)| ≤ |X N - X N0| + |X N0 - χ N0 (Y N)| := abs_sub_le _ _ _
        _ = |X N - X N0| + |χ N0 (Y N) - X N0| := by rw [abs_sub_comm (X N0)]
        _ ≤ δf N := by simp only [hδf]; linarith
    · rw [min_eq_right h, hinit0]
      have h1 := hlN (y := Y N0) (y' := Y N) ⟨hy0Y.le, h⟩ ⟨hyN.le, le_rfl⟩
      rw [hinit] at h1
      have h2 : |χ N (Y N0) - X N| ≤ M * |Y N0 - Y N| :=
        h1.trans (mul_le_mul_of_nonneg_right hMN (abs_nonneg _))
      calc |χ N (Y N0) - X N0| ≤ |χ N (Y N0) - X N| + |X N - X N0| := abs_sub_le _ _ _
        _ ≤ δf N := by simp only [hδf]; rw [abs_sub_comm (Y N0)] at h2; linarith
  have hmain := hcmp (min (Y N) (Y N0)) (2 * N / n - 1) (2 * N0 / n - 1) N N0 (δf N) (χ N) (χ N0) hc1 hc2 hκN hκN' hκ0 hκ0'
    hN1.le hN2.le (by linarith) (by linarith)
    (fun y hy => (hdN y (hsubN hy)).mono (fun z hz => hsubN hz))
    (fun y hy => hcN y (hsubN hy))
    (fun y hy => (hd0 y (hsub0 hy)).mono (fun z hz => hsub0 hz))
    (fun y hy => hc0 y (hsub0 hy)) hinitd y0 ⟨le_rfl, hc1⟩
  rw [Real.dist_eq]
  refine hmain.trans ?_
  have hδ0 : 0 ≤ δf N := by simp only [hδf]; positivity
  have hε0 : 0 ≤ K * (|(2 * N / n - 1) - (2 * N0 / n - 1)| + |N - N0|) := by positivity
  exact gronwallBound_mono hδ0 hε0 hK.le (by linarith [hc2])

end

end DSS.EchoFreeFlow

namespace DSS.EchoFreeSlowCont

open Set PowerSeries DSS.EchoFreeCenter DSS.EchoFreeNode DSS.EchoFreeSigns DSS.EchoFreeAlgebra
open scoped PowerSeries Topology
open Filter

noncomputable section

theorem Rj_cont {n N₀ : ℝ} {a : ℕ → ℝ → ℝ} {J : ℕ} (hJ : 1 ≤ J) (ha : ∀ i < J, ContinuousAt (fun N => a i N) N₀) :
    ContinuousAt (fun N => Rj n N (fun i => a i N) J) N₀ := by
  have cfs : ∀ (s : Finset ℕ) (f : ℕ → ℝ → ℝ), (∀ i ∈ s, ContinuousAt (f i) N₀) →
      ContinuousAt (fun y => ∑ i ∈ s, f i y) N₀ := fun s f h => tendsto_finsetSum s h
  unfold Rj kap cub sq2 DSS.EchoFreeSigns.tt
  refine ContinuousAt.add ?_ ?_
  · exact (continuousAt_const.sub (continuousAt_const.mul continuousAt_id)).mul (ha (J - 1) (by omega))
  · refine ContinuousAt.mul ?_ ?_
    · exact ((continuousAt_const.mul continuousAt_id).div_const n).sub continuousAt_const
    · refine cfs _ _ fun m hm => ?_
      rw [Finset.mem_Icc] at hm
      refine ContinuousAt.mul ?_ (continuousAt_const.mul (ha (J - m + 1) (by omega)))
      refine cfs _ _ fun i hi => ?_
      rw [Finset.mem_Ioo] at hi
      exact ((ha i (by omega)).add continuousAt_const).mul ((ha (m - i) (by omega)).add continuousAt_const)

theorem echoA_cont {n N₀ : ℝ} (hN1 : 1 < N₀) (hint : ∀ k : ℕ, N₀ ≠ k) (j : ℕ) :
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
      · exact Rj_cont (a := fun i N => echoA n N i) (by omega) (fun i hi => ih i (by omega))
      · have := hint (j + 2)
        show 2 * (N₀ - ((j + 2 : ℕ) : ℝ)) ≠ 0
        intro h; apply this; linarith

/-- **The slow curve, uniformly in N near a non-whole N₀.** One gap constant c, one lower bound ρm for the radius `slowRho`, and
one upper bound for `slowB` hold on an open neighborhood t of N₀, and for 0 < w < ρm the sum ψ₀(w; N) is continuous in N at N₀. -/
theorem slow_unif {n N₀ : ℝ} (hN1 : 1 < N₀) (hint : ∀ k : ℕ, N₀ ≠ k) :
    ∃ c ρm Bm : ℝ, 0 < c ∧ 0 < ρm ∧ ∃ t : Set ℝ, IsOpen t ∧ N₀ ∈ t ∧
      (∀ N ∈ t, 1 < N ∧ (∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|) ∧ ρm < slowRho n N c ∧ slowB N < Bm ∧ ∀ k : ℕ, N ≠ k) ∧
      ∀ w : ℝ, 0 < w → w < ρm → ContinuousAt (fun N => ev (ser (echoA n N)) w) N₀ := by
  obtain ⟨c₀, hc₀, hgap⟩ := exists_gap hN1 hint
  set c : ℝ := c₀ / 2 with hc
  have hc0 : 0 < c := by positivity
  have hρ0 : 0 < slowRho n N₀ c := slowRho_pos hc0 hN1
  have hρc : ContinuousAt (fun N => slowRho n N c) N₀ := by
    unfold slowRho slowB kap
    have hB : ContinuousAt (fun N : ℝ => 2 * (N / (N - 1))) N₀ :=
      continuousAt_const.mul (continuousAt_id.div (continuousAt_id.sub continuousAt_const) (by show N₀ - 1 ≠ 0; intro h; linarith))
    refine continuousAt_const.div ?_ ?_
    · refine (continuousAt_const.add continuousAt_id).add ?_
      refine ContinuousAt.mul ?_ ((continuousAt_const.add hB).pow 2)
      exact (((continuousAt_const.mul continuousAt_id).div_const n).sub continuousAt_const).abs
    · have := slowB_pos hN1
      have h : 0 < (1 + N₀) + |kap n N₀| * (1 + slowB N₀) ^ 2 := by positivity
      exact h.ne'
  have hBc : ContinuousAt slowB N₀ := by
    unfold slowB
    exact continuousAt_const.mul (continuousAt_id.div (continuousAt_id.sub continuousAt_const) (by show N₀ - 1 ≠ 0; intro h; linarith))
  have e1 : ∀ᶠ N in 𝓝 N₀, 1 < N := lt_mem_nhds hN1
  have e2 : ∀ᶠ N in 𝓝 N₀, |N - N₀| < c₀ := by
    have : ContinuousAt (fun N : ℝ => |N - N₀|) N₀ := (continuousAt_id.sub continuousAt_const).abs
    exact this.eventually (gt_mem_nhds (by simp [hc₀]))
  have e3 : ∀ᶠ N in 𝓝 N₀, slowRho n N₀ c / 2 < slowRho n N c := hρc.eventually (lt_mem_nhds (by linarith))
  have e4 : ∀ᶠ N in 𝓝 N₀, slowB N < slowB N₀ + 1 := hBc.eventually (gt_mem_nhds (by linarith))
  have e5 : ∀ᶠ N : ℝ in 𝓝 N₀, 1 < N ∧ (∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|) ∧ slowRho n N₀ c / 2 < slowRho n N c ∧
      slowB N < slowB N₀ + 1 ∧ ∀ k : ℕ, N ≠ k := by
    filter_upwards [e1, e2, e3, e4] with N h1 h2 h3 h4
    have hgapN : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j| := by
      intro j hj
      have hj' : (2 : ℝ) ≤ j := by exact_mod_cast hj
      have := hgap j
      have h5 : |N₀ - j| ≤ |N₀ - N| + |N - j| := abs_sub_le N₀ N j
      rw [abs_sub_comm N₀ N] at h5
      rw [hc]; nlinarith
    refine ⟨h1, hgapN, h3, h4, fun k hk => ?_⟩
    rcases Nat.lt_or_ge k 2 with hk2 | hk2
    · have : (k : ℝ) ≤ 1 := by exact_mod_cast Nat.lt_succ_iff.mp hk2
      linarith
    · have := hgapN k hk2
      have hk0 : (2 : ℝ) ≤ k := by exact_mod_cast hk2
      rw [hk, sub_self, abs_zero] at this
      nlinarith
  obtain ⟨t, ht, hto, ht0⟩ := eventually_nhds_iff.mp e5
  refine ⟨c, slowRho n N₀ c / 2, slowB N₀ + 1, hc0, by positivity, t, hto, ht0, fun N hN => ?_, ?_⟩
  · obtain ⟨a1, a2, a3, a4, a5⟩ := ht N hN
    exact ⟨a1, a2, a3, a4, a5⟩
  · intro w hw hwρ
    have hρm0 : 0 < slowRho n N₀ c / 2 := by positivity
    have hq : w / (slowRho n N₀ c / 2) < 1 := (div_lt_one hρm0).2 hwρ
    have hq0 : 0 ≤ w / (slowRho n N₀ c / 2) := by positivity
    have hsum : Summable fun j : ℕ => (slowB N₀ + 1) * c * (w / (slowRho n N₀ c / 2)) ^ j :=
      (summable_geometric_of_lt_one hq0 hq).mul_left _
    have hcont : ContinuousOn (fun N => ∑' j, coeff j (ser (echoA n N)) * w ^ j) t := by
      refine continuousOn_tsum (u := fun j => (slowB N₀ + 1) * c * (w / (slowRho n N₀ c / 2)) ^ j) (fun j => ?_) hsum
        (fun j N hN => ?_)
      · intro N hN
        obtain ⟨a1, -, -, -, a5⟩ := ht N hN
        simp only [coeff_ser_eq]
        exact ((echoA_cont (n := n) a1 a5 j).mul continuousAt_const).continuousWithinAt
      · obtain ⟨a1, a2, a3, a4, a5⟩ := ht N hN
        have hρN := slowRho_pos (n := n) hc0 a1
        have hb := slow_bound (n := n) hc0 a1 a2 j
        have hsingle : |echoA n N j| * slowRho n N c ^ j ≤ slowB N * slowRho n N c := by
          refine le_trans ?_ (hb)
          exact Finset.single_le_sum (f := fun l => |echoA n N l| * slowRho n N c ^ l) (fun l _ => by positivity)
            (Finset.mem_range.mpr (by omega))
        have hρle : slowRho n N c ≤ c := by
          have := slowRho_mul (n := n) hc0 a1
          have hD : 1 ≤ (1 + N) + |kap n N| * (1 + slowB N) ^ 2 := by
            have : 0 ≤ |kap n N| * (1 + slowB N) ^ 2 := by positivity
            linarith
          nlinarith
        rw [Real.norm_eq_abs, coeff_ser_eq, abs_mul, abs_pow, abs_of_pos hw]
        have hw' : w ^ j = (w / slowRho n N c) ^ j * slowRho n N c ^ j := by
          rw [← mul_pow]; field_simp
        have hratio : w / slowRho n N c ≤ w / (slowRho n N₀ c / 2) :=
          div_le_div_of_nonneg_left hw.le hρm0 a3.le
        have hB : slowB N ≤ slowB N₀ + 1 := a4.le
        calc |echoA n N j| * w ^ j = (|echoA n N j| * slowRho n N c ^ j) * (w / slowRho n N c) ^ j := by
              rw [hw']; ring
          _ ≤ (slowB N * slowRho n N c) * (w / (slowRho n N₀ c / 2)) ^ j := by
              have := (slowB_pos a1).le
              have hpos : 0 ≤ slowB N * slowRho n N c := by positivity
              exact mul_le_mul hsingle (pow_le_pow_left₀ (by positivity) hratio j) (by positivity) hpos
          _ ≤ ((slowB N₀ + 1) * c) * (w / (slowRho n N₀ c / 2)) ^ j := by
              have := slowB_pos hN1
              refine mul_le_mul_of_nonneg_right (mul_le_mul hB hρle hρN.le (by linarith)) (by positivity)
    exact hcont.continuousAt (hto.mem_nhds ht0)

end

end DSS.EchoFreeSlowCont

namespace DSS.EchoFreeUnif

open Set PowerSeries DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart DSS.EchoFreeNode DSS.EchoFreeDecay DSS.EchoFreeCone DSS.EchoFreeSigns DSS.EchoFreeAlgebra DSS.EchoFreeCapstone
open scoped PowerSeries Topology
open Filter

noncomputable section

/-- **The rate of convergence of r.** If r′ = r h on (0, v₀) with |h| ≤ L w^(ε−1) and |r| ≤ R, then r has a limit C at 0⁺ and
|r(w) − C| ≤ (L R/ε) w^ε. -/
theorem rate_lemma {r h : ℝ → ℝ} {v0 ε L R : ℝ} (hε : 0 < ε) (hL : 0 ≤ L) (hR : 0 ≤ R) (hv0 : 0 < v0)
    (hd : ∀ w ∈ Set.Ioo 0 v0, HasDerivAt r (r w * h w) w) (hh : ∀ w ∈ Set.Ioo 0 v0, |h w| ≤ L * w ^ (ε - 1))
    (hr : ∀ w ∈ Set.Ioo 0 v0, |r w| ≤ R) :
    ∃ C : ℝ, Tendsto r (𝓝[>] 0) (𝓝 C) ∧ ∀ w ∈ Set.Ioo 0 v0, |r w - C| ≤ L * R / ε * w ^ ε := by
  set A : ℝ := L * R / ε with hA
  have hA0 : 0 ≤ A := by positivity
  have hWd : ∀ w ∈ Set.Ioo 0 v0, HasDerivAt (fun w : ℝ => A * w ^ ε) (L * R * w ^ (ε - 1)) w := by
    intro w hw
    have h2 := (Real.hasDerivAt_rpow_const (p := ε) (x := w) (Or.inl hw.1.ne')).const_mul A
    refine h2.congr_deriv ?_
    rw [hA]; field_simp
  have hpow : ∀ w ∈ Set.Ioo 0 v0, 0 ≤ L * R * w ^ (ε - 1) := fun w hw => by
    have := Real.rpow_nonneg hw.1.le (ε - 1); positivity
  have hbd : ∀ w ∈ Set.Ioo 0 v0, |r w * h w| ≤ L * R * w ^ (ε - 1) := by
    intro w hw
    rw [abs_mul]
    calc |r w| * |h w| ≤ R * (L * w ^ (ε - 1)) := mul_le_mul (hr w hw) (hh w hw) (abs_nonneg _) hR
      _ = L * R * w ^ (ε - 1) := by ring
  have hmono : MonotoneOn (fun w => r w + A * w ^ ε) (Set.Ioo 0 v0) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 v0)
      (fun w hw => ((hd w hw).add (hWd w hw)).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => ((hd w hw).add (hWd w hw)).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      have hdw : HasDerivAt (fun w => r w + A * w ^ ε) (r w * h w + L * R * w ^ (ε - 1)) w := (hd w hw).add (hWd w hw)
      rw [hdw.deriv]
      have := (abs_le.mp (hbd w hw)).1
      linarith
  have hanti : AntitoneOn (fun w => r w - A * w ^ ε) (Set.Ioo 0 v0) := by
    refine antitoneOn_of_deriv_nonpos (convex_Ioo 0 v0)
      (fun w hw => ((hd w hw).sub (hWd w hw)).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => ((hd w hw).sub (hWd w hw)).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      have hdw : HasDerivAt (fun w => r w - A * w ^ ε) (r w * h w - L * R * w ^ (ε - 1)) w := (hd w hw).sub (hWd w hw)
      rw [hdw.deriv]
      have := (abs_le.mp (hbd w hw)).2
      linarith
  have hbdd : BddBelow ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0) := by
    refine ⟨-R, ?_⟩
    rintro _ ⟨w, hw, rfl⟩
    have := (abs_le.mp (hr w hw)).1
    have : 0 ≤ A * w ^ ε := by have := Real.rpow_nonneg hw.1.le ε; positivity
    simp only; linarith
  have hlim := hmono.tendsto_nhdsWithin_Ioo_right (Set.nonempty_Ioo.mpr hv0) hbdd
  have hlin : Tendsto (fun w : ℝ => A * w ^ ε) (𝓝[>] 0) (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 ε (Or.inr hε.le)).tendsto
    rw [Real.zero_rpow hε.ne'] at h
    have := (h.const_mul A).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
    simpa using this
  have hrlim : Tendsto r (𝓝[>] 0) (𝓝 (sInf ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0))) := by
    have := hlim.sub hlin
    rw [sub_zero] at this
    refine this.congr' ?_
    filter_upwards with w
    simp
  refine ⟨_, hrlim, fun w hw => ?_⟩
  set C := sInf ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0) with hC
  have e1 : ∀ᶠ w' in 𝓝[>] (0 : ℝ), r w' + A * w' ^ ε ≤ r w + A * w ^ ε ∧ r w - A * w ^ ε ≤ r w' - A * w' ^ ε := by
    filter_upwards [Ioo_mem_nhdsGT hw.1] with w' hw'
    have hw'' : w' ∈ Set.Ioo 0 v0 := ⟨hw'.1, hw'.2.trans hw.2⟩
    exact ⟨hmono hw'' hw hw'.2.le, hanti hw'' hw hw'.2.le⟩
  have hup : Tendsto (fun w' => r w + A * w ^ ε - A * w' ^ ε) (𝓝[>] 0) (𝓝 (r w + A * w ^ ε - 0)) := tendsto_const_nhds.sub hlin
  have hlo : Tendsto (fun w' => r w - A * w ^ ε + A * w' ^ ε) (𝓝[>] 0) (𝓝 (r w - A * w ^ ε + 0)) := tendsto_const_nhds.add hlin
  have c1 : C ≤ r w + A * w ^ ε - 0 :=
    le_of_tendsto_of_tendsto hrlim hup (e1.mono fun w' h => by linarith [h.1])
  have c2 : r w - A * w ^ ε + 0 ≤ C :=
    le_of_tendsto_of_tendsto hlo hrlim (e1.mono fun w' h => by linarith [h.2])
  rw [abs_le]
  constructor <;> linarith

/-- `s_decay` with its constant: ψ² ≤ max (ψ(w₁)²/w₁^(1+ε), Y²) w^(1+ε). -/
theorem s_decay_explicit {n N κ w1 : ℝ} {ψ ψ' : ℝ → ℝ} (hn : 1 < n) (hN : 0 < N) (hκ : κ = 2 * N / n - 1) (hκ0 : 0 ≤ κ)
    (hw11 : w1 ≤ 1)
    (hs : ∀ w ∈ Ioc 0 w1, (1 + (n - 1) / (2 * (n + 1))) * ((1 + κ) * w + 2 * κ * Real.sqrt (2 * w)) ≤
      2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)))
    (hd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt ψ (ψ' w) (Ioc 0 w1) w)
    (hode : ∀ w ∈ Ioc 0 w1, (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hpos : ∀ w ∈ Ioc 0 w1, 0 < ψ w) (hg : ∀ w ∈ Ioc 0 w1, ψ w ^ 2 < 2 * w) :
    ∀ w ∈ Ioc 0 w1, ψ w ^ 2 ≤ max (ψ w1 ^ 2 / w1 ^ (1 + (n - 1) / (2 * (n + 1)))) ((4 * n * (n + 1) / ((2 * n + 1) * (n - 1))) ^ 2) *
      w ^ (1 + (n - 1) / (2 * (n + 1))) := by
  have hn0 : 0 < n := by linarith
  have hn1 : 0 < n - 1 := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; positivity
  have hε1 : ε < 1 := by rw [hε, div_lt_one (by positivity)]; linarith
  set Y : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hY
  have hY0 : 0 < Y := by rw [hY]; positivity
  set f : ℝ → ℝ := fun w => ψ w ^ 2 / w ^ (1 + ε) with hf
  set f' : ℝ → ℝ := fun w =>
    (2 * ψ w * ψ' w * w ^ (1 + ε) - ψ w ^ 2 * ((1 + ε) * w ^ ε)) / (w ^ (1 + ε)) ^ 2 with hf'
  have hfd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt f (f' w) (Ioc 0 w1) w := by
    intro w hw
    have hwp : 0 < w := hw.1
    have h1 := ((hd w hw).pow 2)
    have h2 := (Real.hasDerivAt_rpow_const (p := 1 + ε) (x := w) (Or.inl hwp.ne')).hasDerivWithinAt (s := Ioc 0 w1)
    have hA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hwp _
    have h3 := h1.div h2 hA.ne'
    refine h3.congr_deriv ?_
    have : w ^ (1 + ε - 1) = w ^ ε := by congr 1; ring
    simp only [hf', this, Pi.pow_apply]
    push_cast
    ring
  set T0 : ℝ := max (f w1) (Y ^ 2) with hT0
  have h1 : f w1 ≤ T0 := le_max_left _ _
  have hmain : ∀ w ∈ Ioc 0 w1, f w ≤ T0 := by
    refine barrier_down hfd h1 ?_
    intro w hw hlt
    have hwp : 0 < w := hw.1
    have hwA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hwp _
    have hψp := hpos w hw
    -- ψ > Y w
    have hrp : w ^ (1 + ε) = w * w ^ ε := by rw [Real.rpow_add hwp, Real.rpow_one]
    have hwε : w ≤ w ^ ε := by
      have := Real.rpow_le_rpow_of_exponent_ge hwp (hw.2.trans hw11) hε1.le
      simpa using this
    have hlt2 : Y ^ 2 < f w := lt_of_le_of_lt (le_max_right _ _) hlt
    have hlt3 : Y ^ 2 * w ^ (1 + ε) < ψ w ^ 2 := by
      simp only [hf] at hlt2
      rwa [lt_div_iff₀ hwA] at hlt2
    have hψY : Y * w < ψ w := by
      by_contra hcon
      push Not at hcon
      have hsq : ψ w ^ 2 ≤ Y ^ 2 * w ^ 2 := by nlinarith
      have : Y ^ 2 * w ^ 2 ≤ Y ^ 2 * w ^ (1 + ε) := by
        rw [hrp]
        have : w ^ 2 ≤ w * w ^ ε := by nlinarith
        exact mul_le_mul_of_nonneg_left this (sq_nonneg _)
      linarith
    -- the small condition
    have hψs : ψ w < Real.sqrt (2 * w) := by
      rw [Real.lt_sqrt hψp.le]; exact hg w hw
    have hsm : (1 + ε) * ((1 + κ) * w + 2 * κ * ψ w) ≤ 2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)) := by
      have h1 := hs w hw
      have h2 : 2 * κ * ψ w ≤ 2 * κ * Real.sqrt (2 * w) :=
        mul_le_mul_of_nonneg_left hψs.le (by positivity)
      have h3 : 0 < 1 + ε := by linarith
      nlinarith
    have hineq := decay_ineq hn hN hκ hκ0 hε hY hwp hψY (hg w hw) hsm
    have hD : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2 := by positivity
    have hode' := hode w hw
    have h4 : (1 + ε) * ψ w ≤ 2 * w * ψ' w := by
      have : (1 + ε) * ψ w * (w * (w + 2) + κ * (w + ψ w) ^ 2) ≤
          2 * w * ψ' w * (w * (w + 2) + κ * (w + ψ w) ^ 2) := by
        have := hineq
        nlinarith
      exact le_of_mul_le_mul_right this hD
    simp only [hf']
    apply div_nonneg _ (by positivity)
    have e : 2 * ψ w * ψ' w * w ^ (1 + ε) - ψ w ^ 2 * ((1 + ε) * w ^ ε) =
        ψ w * w ^ ε * (2 * w * ψ' w - (1 + ε) * ψ w) := by rw [hrp]; ring
    rw [e]
    have : 0 ≤ 2 * w * ψ' w - (1 + ε) * ψ w := by linarith
    positivity
  intro w hw
  have hwA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hw.1 _
  have := hmain w hw
  simp only [hf] at this
  rw [div_le_iff₀ hwA] at this
  exact this


/-- r = (ψ − ψ₀)/w^N has r′ = r h for two solutions of the plane system, with h = H − N/w. -/
theorem rderiv {κ N w : ℝ} {ψ0 ψ0' ψ ψ' : ℝ → ℝ} (hwp : 0 < w) (h0 : HasDerivAt ψ0 (ψ0' w) w)
    (e0 : (w * (w + 2) + κ * (w + ψ0 w) ^ 2) * ψ0' w = 2 * N * ((1 + w) * ψ0 w - w))
    (h1 : HasDerivAt ψ (ψ' w) w)
    (e1 : (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hD1 : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2) :
    HasDerivAt (fun w => (ψ w - ψ0 w) / w ^ N)
      (((ψ w - ψ0 w) / w ^ N) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / w)) w := by
  have hz' := h1.sub h0
  have hp := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hwp.ne')
  have hA : 0 < w ^ N := Real.rpow_pos_of_pos hwp N
  have hq := hz'.div hp hA.ne'
  refine hq.congr_deriv ?_
  have key : (w * (w + 2) + κ * (w + ψ w) ^ 2) * (ψ' w - ψ0' w) =
      (ψ w - ψ0 w) * (2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) := by
    linear_combination e1 - e0
  have hsum : (w + ψ0 w) + (ψ w - ψ0 w) = w + ψ w := by ring
  have hzp : ψ' w - ψ0' w = (ψ w - ψ0 w) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
      (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2)) := by
    rw [hsum, mul_div_assoc', eq_div_iff hD1.ne']
    linarith [key]
  have hpow : w ^ (N - 1) = w ^ N / w := Real.rpow_sub_one hwp.ne' N
  simp only [Pi.sub_apply]
  rw [hpow, show (ψ' w - ψ0' w) = _ from hzp]
  field_simp

/-- The constant L of `center_curve_deviation`, as a function of (n, N, T). -/
def Lf (n N T : ℝ) : ℝ :=
  (N + 2 * N * (2 * N / n - 1) * (1 + 2 * slowB N) ^ 2 + (2 * N / n - 1) * (N * (2 * (2 * slowB N) + 1)) *
    (2 * (1 + 2 * slowB N) + 1 / 2)) / 2 + (2 * N * (2 * N / n - 1) + (2 * N / n - 1) * (N * (2 * (2 * slowB N) + 1)) / 2) / 2 *
    (2 * |T| + 2 * (2 * slowB N) ^ 2)

/-- r = (ψ − ψ₀)/w^N for the plane solution ψ = 1 − χ(1 + w) and the slow curve ψ₀. -/
def rr (n N : ℝ) (χ : ℝ → ℝ) (w : ℝ) : ℝ := ((1 - χ (1 + w)) - ev (ser (echoA n N)) w) / w ^ N

/-- **|H − N/w| ≤ L w^(ε−1), with L = `Lf n N T`.** -/
theorem H_bound_explicit {n N T wa c w2 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hc : 0 < c)
    (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hT : ∀ w ∈ Ioc 0 wa, (1 - χ (1 + w)) ^ 2 ≤ T * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hw2 : 0 < w2) (hw2a : w2 ≤ wa) (hw2ρ : w2 ≤ slowRho n N c / 2) (hw21 : w2 ≤ 1) :
    ∀ w ∈ Set.Ioo 0 w2, |(2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + ev (ser (echoA n N)) w) +
        (1 - χ (1 + w) - ev (ser (echoA n N)) w)) * ev (d⁄dX (ser (echoA n N))) w) /
        (w * (w + 2) + (2 * N / n - 1) * ((w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) ^ 2) -
          N / w| ≤ Lf n N T * w ^ ((n - 1) / (2 * (n + 1)) - 1) := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκ' : kap n N = 2 * N / n - 1 := rfl
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hε1 : (n - 1) / (2 * (n + 1)) ≤ 1 := by
    rw [div_le_one (by positivity)]; linarith
  have hB0 : 0 < slowB N := slowB_pos hN1
  have hcurve0 := fun w (hw : w ∈ Set.Ioo 0 w2) => slow_curve (n := n) hc hN1 hden
    (by rw [abs_of_pos hw.1]; linarith [hw.2] : |w| < slowRho n N c)
  have hb0 : ∀ w ∈ Set.Ioo 0 w2, |ev (ser (echoA n N)) w| ≤ 2 * slowB N * w := fun w hw =>
    slow_ev_bound hc hN1 hden hw.1 (hw.2.le.trans hw2ρ)
  have hzz : ∀ w ∈ Set.Ioo 0 w2, (1 - χ (1 + w) - ev (ser (echoA n N)) w) ^ 2 ≤
      (2 * |T| + 2 * (2 * slowB N) ^ 2) * w ^ (1 + (n - 1) / (2 * (n + 1))) := by
    intro w hw
    have hwp : 0 < w := hw.1
    have h1 := hT w ⟨hw.1, hw.2.le.trans hw2a⟩
    have h2 := hb0 w hw
    have hrp : w ^ (1 + (n - 1) / (2 * (n + 1))) = w * w ^ ((n - 1) / (2 * (n + 1))) := by
      rw [Real.rpow_add hwp, Real.rpow_one]
    have hwε : w ≤ w ^ ((n - 1) / (2 * (n + 1))) := by
      have := Real.rpow_le_rpow_of_exponent_ge hwp (hw.2.le.trans hw21) hε1
      simpa using this
    have hw2' : w ^ 2 ≤ w ^ (1 + (n - 1) / (2 * (n + 1))) := by rw [hrp]; nlinarith
    have hp0 : (ev (ser (echoA n N)) w) ^ 2 ≤ (2 * slowB N) ^ 2 * w ^ 2 := by
      rw [← sq_abs]
      calc |ev (ser (echoA n N)) w| ^ 2 ≤ (2 * slowB N * w) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h2 2
        _ = (2 * slowB N) ^ 2 * w ^ 2 := by ring
    have hTle : T * w ^ (1 + (n - 1) / (2 * (n + 1))) ≤ |T| * w ^ (1 + (n - 1) / (2 * (n + 1))) :=
      mul_le_mul_of_nonneg_right (le_abs_self T) (Real.rpow_nonneg hwp.le _)
    have hsq : (1 - χ (1 + w) - ev (ser (echoA n N)) w) ^ 2 ≤
        2 * (1 - χ (1 + w)) ^ 2 + 2 * (ev (ser (echoA n N)) w) ^ 2 := by
      nlinarith [sq_nonneg (1 - χ (1 + w) + ev (ser (echoA n N)) w)]
    have hq : (2 * slowB N) ^ 2 * w ^ 2 ≤ (2 * slowB N) ^ 2 * w ^ (1 + (n - 1) / (2 * (n + 1))) :=
      mul_le_mul_of_nonneg_left hw2' (sq_nonneg _)
    nlinarith
  intro w hw
  have hwp : 0 < w := hw.1
  have hu0 : |w + ev (ser (echoA n N)) w| ≤ (1 + 2 * slowB N) * w := by
    calc |w + ev (ser (echoA n N)) w| ≤ |w| + |ev (ser (echoA n N)) w| := abs_add_le _ _
      _ ≤ w + 2 * slowB N * w := by rw [abs_of_pos hwp]; linarith [hb0 w hw]
      _ = (1 + 2 * slowB N) * w := by ring
  have he0 : (w * (w + 2) + (2 * N / n - 1) * (w + ev (ser (echoA n N)) w) ^ 2) *
      ev (d⁄dX (ser (echoA n N))) w = 2 * N * ((1 + w) * ev (ser (echoA n N)) w - w) := by
    have := (hcurve0 w hw).2; rwa [hκ'] at this
  have hp : |ev (d⁄dX (ser (echoA n N))) w| ≤ N * (2 * (2 * slowB N) + 1) := by
    have := deriv_bound hκ0 hwp (hb0 w hw) he0 hN0
    refine this.trans ?_
    have hw1' : w ≤ 1 := hw.2.le.trans hw21
    gcongr
    nlinarith
  exact pow_bound hκ0 hN0 hwp (hw.2.le.trans hw21) hε1 (by positivity) (by positivity) (by positivity) hu0
    (hzz w hw) hp

/-- **The center's curve next to the slow curve, with explicit constants.** For a cone solution χ on (1, b] with ψ² ≤ T w^(1+ε) on
(0, w_a], the quotient r = (ψ − ψ₀)/w^N has a limit C at 0⁺ and |r(w) − C| ≤ (L/ε) (|r(v)| e^((L/ε) v^ε)) w^ε for 0 < w < v < w₂,
with L = `Lf n N T`, whenever w₂ ≤ w_a, b − 1, ρ/2, 1 (ρ = `slowRho n N c`). -/
theorem dev_explicit {n N b T wa c w2 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hc : 0 < c)
    (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hode : ∀ y ∈ Ioc 1 b, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 b) y)
    (hcone : ∀ y ∈ Ioc 1 b, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y))
    (hT : ∀ w ∈ Ioc 0 wa, (1 - χ (1 + w)) ^ 2 ≤ T * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hw2 : 0 < w2) (hw2a : w2 ≤ wa) (hw2b : w2 ≤ b - 1) (hw2ρ : w2 ≤ slowRho n N c / 2) (hw21 : w2 ≤ 1) :
    ∃ C : ℝ, Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 C) ∧ ∀ v ∈ Set.Ioo 0 w2, ∀ w ∈ Set.Ioo 0 v,
      |rr n N χ w - C| ≤ Lf n N T / ((n - 1) / (2 * (n + 1))) *
        (|rr n N χ v| * Real.exp (Lf n N T / ((n - 1) / (2 * (n + 1))) * v ^ ((n - 1) / (2 * (n + 1))))) *
        w ^ ((n - 1) / (2 * (n + 1))) := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκ' : kap n N = 2 * N / n - 1 := rfl
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hε1 : (n - 1) / (2 * (n + 1)) ≤ 1 := by
    rw [div_le_one (by positivity)]; linarith
  have hB0 : 0 < slowB N := slowB_pos hN1
  obtain ⟨hΨd, hΨe, hΨpos⟩ := plane_from_cone (κ := 2 * N / n - 1) (N := N) hκ0 hw2b hode hcone
  have hcurve0 := fun w (hw : w ∈ Set.Ioo 0 w2) => slow_curve (n := n) hc hN1 hden
    (by rw [abs_of_pos hw.1]; linarith [hw.2] : |w| < slowRho n N c)
  have hbd := H_bound_explicit (n := n) (N := N) (T := T) (wa := wa) (c := c) (w2 := w2) (χ := χ) hn hN hN1 hc hden hT hw2 hw2a hw2ρ hw21
  have hC := deviation_pow (κ := 2 * N / n - 1) (N := N) (w1 := w2) (ε := (n - 1) / (2 * (n + 1)))
    (L := Lf n N T)
    (ψ0 := ev (ser (echoA n N))) (ψ0' := fun w => ev (d⁄dX (ser (echoA n N))) w)
    (ψ := fun w => 1 - χ (1 + w)) (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hN1 hε0
    (by unfold Lf; positivity) hw2
    (fun w hw => (hcurve0 w hw).1) (fun w hw => by have := (hcurve0 w hw).2; rwa [hκ'] at this)
    hΨd hΨe (fun w hw => by have := hw.1; positivity) hbd
  obtain ⟨hC1, C, hC2⟩ := hC
  have hD : ∀ w ∈ Set.Ioo 0 w2, 0 < w * (w + 2) + (2 * N / n - 1) * (w + (1 - χ (1 + w))) ^ 2 := fun w hw => by
    have := hw.1; positivity
  have hrd : ∀ w ∈ Set.Ioo 0 w2, HasDerivAt (rr n N χ) (rr n N χ w *
      ((2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) *
        ev (d⁄dX (ser (echoA n N))) w) /
        (w * (w + 2) + (2 * N / n - 1) * ((w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) ^ 2) - N / w)) w := by
    intro w hw
    have := rderiv (κ := 2 * N / n - 1) (N := N) (ψ0 := ev (ser (echoA n N))) (ψ0' := fun w => ev (d⁄dX (ser (echoA n N))) w)
      (ψ := fun w => 1 - χ (1 + w)) (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hw.1
      (hcurve0 w hw).1 (by have := (hcurve0 w hw).2; rwa [hκ'] at this) (hΨd w hw) (hΨe w hw) (hD w hw)
    exact this
  refine ⟨C, hC2, fun v hv w hw => ?_⟩
  set Λ : ℝ := Lf n N T / ((n - 1) / (2 * (n + 1))) with hΛ
  have hL0 : 0 ≤ Lf n N T := by unfold Lf; positivity
  have hΛ0 : 0 ≤ Λ := by rw [hΛ]; positivity
  set R : ℝ := |rr n N χ v| * Real.exp (Λ * v ^ ((n - 1) / (2 * (n + 1)))) with hR
  have hR0 : 0 ≤ R := by positivity
  have hvw : ∀ w' ∈ Set.Ioo 0 v, |rr n N χ w'| ≤ R := by
    intro w' hw'
    have h2 := (hC1 v hv w' hw').2
    have hwε : 0 ≤ w' ^ ((n - 1) / (2 * (n + 1))) := Real.rpow_nonneg hw'.1.le _
    have hex : Real.exp (2 * (Λ * (v ^ ((n - 1) / (2 * (n + 1))) - w' ^ ((n - 1) / (2 * (n + 1)))))) ≤
        Real.exp (2 * (Λ * v ^ ((n - 1) / (2 * (n + 1))))) := by
      apply Real.exp_le_exp.mpr
      have : 0 ≤ Λ * w' ^ ((n - 1) / (2 * (n + 1))) := by positivity
      nlinarith
    have h3 : rr n N χ w' ^ 2 ≤ R ^ 2 := by
      calc rr n N χ w' ^ 2 ≤ rr n N χ v ^ 2 * Real.exp (2 * (Λ * (v ^ ((n - 1) / (2 * (n + 1))) - w' ^ ((n - 1) / (2 * (n + 1)))))) := by
            simpa [rr, div_pow] using h2
        _ ≤ rr n N χ v ^ 2 * Real.exp (2 * (Λ * v ^ ((n - 1) / (2 * (n + 1))))) :=
            mul_le_mul_of_nonneg_left hex (sq_nonneg _)
        _ = R ^ 2 := by rw [hR, mul_pow, sq_abs, ← Real.exp_nat_mul]; push_cast; ring_nf
    exact abs_le_of_sq_le_sq' h3 hR0 |> fun h => abs_le.mpr h
  have hvsub : ∀ w' ∈ Set.Ioo 0 v, w' ∈ Set.Ioo 0 w2 := fun w' hw' => ⟨hw'.1, hw'.2.trans hv.2⟩
  obtain ⟨C', hC'1, hC'2⟩ := rate_lemma (r := rr n N χ)
    (h := fun w' => (2 * N * (1 + w') - (2 * N / n - 1) * (2 * (w' + ev (ser (echoA n N)) w') + (1 - χ (1 + w') - ev (ser (echoA n N)) w')) *
        ev (d⁄dX (ser (echoA n N))) w') /
        (w' * (w' + 2) + (2 * N / n - 1) * ((w' + ev (ser (echoA n N)) w') + (1 - χ (1 + w') - ev (ser (echoA n N)) w')) ^ 2) - N / w')
    (v0 := v) (ε := (n - 1) / (2 * (n + 1))) (L := Lf n N T) (R := R) hε0 hL0 hR0 hv.1
    (fun w' hw' => hrd w' (hvsub w' hw')) (fun w' hw' => hbd w' (hvsub w' hw')) hvw
  have hCC : C' = C := tendsto_nhds_unique hC'1 hC2
  rw [← hCC]
  refine (hC'2 w hw).trans (le_of_eq ?_)
  rw [hΛ]; ring

/-- **`cone_s_decay` with its constant.** For a cone solution χ on (1, b] with g > 0 and w₁ ≤ 1, b − 1 small enough that
(1 + ε)((1 + κ) w + 2 κ √(2 w)) ≤ M₂ on (0, w₁]: ψ² ≤ max (2/w₁^ε, Y²) w^(1+ε) on (0, w₁]. -/
theorem cone_s_decay_explicit {n N b w1 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : 0 < N) (hκ0 : 0 ≤ 2 * N / n - 1)
    (hw1 : 0 < w1) (hw11 : w1 ≤ 1) (hw1b : w1 ≤ b - 1)
    (hs : ∀ w ∈ Ioc 0 w1, (1 + (n - 1) / (2 * (n + 1))) * ((1 + (2 * N / n - 1)) * w + 2 * (2 * N / n - 1) * Real.sqrt (2 * w)) ≤
      2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)))
    (hf : ∀ y ∈ Ioc 1 b, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 b) y)
    (hcone : ∀ y ∈ Ioc 1 b, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) :
    ∀ w ∈ Ioc 0 w1, (1 - χ (1 + w)) ^ 2 ≤
      max (2 / w1 ^ ((n - 1) / (2 * (n + 1)))) ((4 * n * (n + 1) / ((2 * n + 1) * (n - 1))) ^ 2) *
        w ^ (1 + (n - 1) / (2 * (n + 1))) := by
  have hn0 : 0 < n := by linarith
  set κ : ℝ := 2 * N / n - 1 with hκdef
  have hmem : ∀ w ∈ Ioc 0 w1, 1 + w ∈ Ioc 1 b := fun w hw =>
    ⟨by linarith [hw.1], by linarith [hw.2]⟩
  set ψ : ℝ → ℝ := fun w => 1 - χ (1 + w) with hψ
  set ψ' : ℝ → ℝ := fun w => -fld κ N (1 + w) (χ (1 + w)) with hψ'
  have hd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt ψ (ψ' w) (Ioc 0 w1) w := by
    intro w hw
    have h1 : HasDerivWithinAt (fun w : ℝ => 1 + w) 1 (Ioc 0 w1) w := (hasDerivWithinAt_id w _).const_add 1
    have hmaps : MapsTo (fun w : ℝ => 1 + w) (Ioc 0 w1) (Ioc 1 b) := fun w hw => hmem w hw
    have h2 := (hf (1 + w) (hmem w hw)).scomp w h1 hmaps
    have h3 := h2.const_sub 1
    refine h3.congr_deriv ?_
    simp [hψ']
  have hode : ∀ w ∈ Ioc 0 w1, (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w) := by
    intro w hw
    have hwp : 0 < w := hw.1
    have hD : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2 := by positivity
    have e := fld_eq κ N w (ψ w)
    have hχ : 1 - ψ w = χ (1 + w) := by simp [hψ]
    rw [hχ] at e
    have : ψ' w = planeField κ N w (ψ w) := by
      simp only [hψ']; rw [e]; ring
    rw [this]
    unfold planeField
    field_simp
  have hpos : ∀ w ∈ Ioc 0 w1, 0 < ψ w := by
    intro w hw
    obtain ⟨h0, h1, -⟩ := hcone (1 + w) (hmem w hw)
    have hwp : 0 < w := hw.1
    simp only [hψ]
    nlinarith
  have hg : ∀ w ∈ Ioc 0 w1, ψ w ^ 2 < 2 * w := by
    intro w hw
    obtain ⟨h0, h1, h2⟩ := hcone (1 + w) (hmem w hw)
    have hwp : 0 < w := hw.1
    have hχ1 : χ (1 + w) < 1 := by nlinarith
    unfold gg at h2
    simp only [hψ]
    nlinarith
  have hmain := s_decay_explicit (n := n) (N := N) (κ := κ) (w1 := w1) hn hN hκdef hκ0 hw11 hs hd hode hpos hg
  intro w hw
  refine (hmain w hw).trans ?_
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hwA : 0 < w ^ (1 + (n - 1) / (2 * (n + 1))) := Real.rpow_pos_of_pos hw.1 _
  refine mul_le_mul_of_nonneg_right (max_le_max ?_ le_rfl) hwA.le
  have h1w : ψ w1 ^ 2 < 2 * w1 := hg w1 ⟨hw1, le_rfl⟩
  have hw1A : 0 < w1 ^ (1 + (n - 1) / (2 * (n + 1))) := Real.rpow_pos_of_pos hw1 _
  rw [div_le_div_iff₀ hw1A (Real.rpow_pos_of_pos hw1 _)]
  have : w1 ^ (1 + (n - 1) / (2 * (n + 1))) = w1 * w1 ^ ((n - 1) / (2 * (n + 1))) := by
    rw [Real.rpow_add hw1, Real.rpow_one]
  rw [this]
  nlinarith [Real.rpow_pos_of_pos hw1 ((n - 1) / (2 * (n + 1)))]

/-- **The plane solution from a start in the cone with g > 0.** -/
theorem plane_sol {n N y₁ χ₁ : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hy : 1 < y₁) (h0 : 0 < χ₁) (h1 : y₁ * χ₁ < 1)
    (hg : 0 < gg y₁ χ₁) :
    ∃ χ : ℝ → ℝ, χ y₁ = χ₁ ∧
      (∀ y ∈ Ioc 1 y₁, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 y₁) y) ∧
      (∀ y ∈ Ioc 1 y₁, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) := by
  have hN0 : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ (by linarith)]; linarith
  have hκN : 1 + (2 * N / n - 1) < 2 * N := by
    have : 2 * N / n < 2 * N := by
      rw [div_lt_iff₀ (by linarith)]; nlinarith
    linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := cone_exists_Ioc (κ := 2 * N / n - 1) (N := N) hκ0 hN0 hy h0 h1
  have hg0 : 0 < gg y₁ (χ y₁) := by rw [hχb]; exact hg
  have hS4 := S4_invariant_Ioc hκ0 hκN hode hcone hg0
  exact ⟨χ, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2, hS4 y hy⟩⟩

/-- The data of the center's curve for the parameter N: the datum a with 2a² = 1 − n/(2N), a start x₁ in the cone (x < c, 0 < χ,
y χ < 1, g > 0, y strictly decreasing in x on (0, x₁]) and the plane solution χ through its end point (y(x₁), χ(x₁)). -/
def ValidCenter (n N a x₁ : ℝ) (χ : ℝ → ℝ) : Prop :=
  0 < a ∧ 2 * a ^ 2 = 1 - n / (2 * N) ∧ 0 < x₁ ∧ x₁ < rho0 n a ∧
  (∀ x ∈ Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧ yc n a x * chic n a x < 1 ∧
    0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) ∧
  χ (yc n a x₁) = chic n a x₁ ∧
  (∀ y ∈ Ioc 1 (yc n a x₁), HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 (yc n a x₁)) y) ∧
  (∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1)

/-- A start from `center_start_unif` and the plane solution through its end point give a `ValidCenter`. -/
theorem valid_of_start {n N a x₁ : ℝ} (hn : 1 < n) (hN : n / 2 < N) (ha : 0 < a) (h2a : 2 * a ^ 2 = 1 - n / (2 * N))
    (hx₁ : 0 < x₁) (hρ : x₁ < rho0 n a)
    (hst : ∀ x ∈ Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧ yc n a x * chic n a x < 1 ∧
      0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) :
    ∃ χ : ℝ → ℝ, ValidCenter n N a x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y) := by
  obtain ⟨hxc, hχ1, hyχ1, hg1, -⟩ := hst x₁ ⟨hx₁, le_rfl⟩
  have hy1 : 1 < yc n a x₁ := by unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := plane_sol hn hN hy1 hχ1 hyχ1 hg1
  exact ⟨χ, ⟨ha, h2a, hx₁, hρ, hst, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2.1⟩⟩,
    fun y hy => (hcone y hy).2.2⟩

/-- **The plane solution does not depend on the start x₁.** Two `ValidCenter` data with the same N and a agree on (1, y(x₁)] for
x₂ ≤ x₁: along the center's curve both are solutions of dχ/dx = fld · dy/dx (y strictly decreasing), so they agree from x₂ to x₁
(Grönwall), and then by `cone_unique`. -/
theorem valid_agree {n N a x₁ x₂ : ℝ} {χ χ₂ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N)
    (h₁ : ValidCenter n N a x₁ χ) (h₂ : ValidCenter n N a x₂ χ₂) (hx : x₂ ≤ x₁) :
    ∀ y ∈ Ioc 1 (yc n a x₁), χ y = χ₂ y := by
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := h₁
  obtain ⟨-, -, hx₂0, hρ₂, hst₂, hb₂, hd₂, hc₂⟩ := h₂
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hnN : 0 < n / (2 * N) := by positivity
  have ha2 : 2 * a ^ 2 < 1 := by rw [h2a]; linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have h1a : 1 - 2 * a ^ 2 = n / (2 * N) := by linarith
  have hNa : Nof n a = N := by unfold Nof; rw [h1a]; field_simp
  have hka : kof a = 2 * N / n - 1 := by
    unfold kof; rw [h1a, h2a]; field_simp
  have hρ : ∀ x ∈ Ioc 0 x₁, |x| < rho0 n a := fun x hx => by
    rw [abs_of_pos hx.1]; exact lt_of_le_of_lt hx.2 hρ₁
  have hder : ∀ x ∈ Ioc 0 x₁, HasDerivAt (yc n a) (dyc n a x) x ∧
      HasDerivAt (chic n a) (fld (2 * N / n - 1) N (yc n a x) (chic n a x) * dyc n a x) x := by
    intro x hx
    obtain ⟨hy', hχ'⟩ := center_curve_ode hn ha ha2 (hρ x hx) hx.1 (hst₁ x hx).1
    rw [hka, hNa] at hχ'
    exact ⟨hy', hχ'⟩
  have hy1 : ∀ x ∈ Ioc 0 x₁, 1 < yc n a x := fun x hx => by
    unfold yc; rw [lt_div_iff₀ hx.1]; linarith [(hst₁ x hx).1]
  have hanti : StrictAntiOn (yc n a) (Ioc 0 x₁) := by
    refine strictAntiOn_of_deriv_neg (convex_Ioc 0 x₁) (fun x hx => (hder x hx).1.continuousAt.continuousWithinAt)
      (fun x hx => ?_)
    rw [interior_Ioc] at hx
    rw [(hder x ⟨hx.1, hx.2.le⟩).1.deriv]
    exact (hst₁ x ⟨hx.1, hx.2.le⟩).2.2.2.2
  have hI : Icc x₂ x₁ ⊆ Ioc 0 x₁ := fun x hx => ⟨lt_of_lt_of_le hx₂0 hx.1, hx.2⟩
  have hyle : ∀ x ∈ Icc x₂ x₁, yc n a x₁ ≤ yc n a x ∧ yc n a x ≤ yc n a x₂ := fun x hxx =>
    ⟨hanti.antitoneOn (hI hxx) ⟨hx₁0, le_rfl⟩ hxx.2, hanti.antitoneOn ⟨hx₂0, hx⟩ (hI hxx) hxx.1⟩
  have hyx₂1 : yc n a x₁ ≤ yc n a x₂ := (hyle x₂ ⟨le_rfl, hx⟩).1
  have hy11 : 1 < yc n a x₁ := hy1 x₁ ⟨hx₁0, le_rfl⟩
  -- the bound on dy/dx
  have hdycc : ContinuousOn (dyc n a) (Icc x₂ x₁) := by
    obtain ⟨hb, hc, hp, hm⟩ := ok_built (a := a) hn
    intro x hx
    have hxρ := hρ x (hI hx)
    have c1 : ContinuousAt (ev (d⁄dX (cS n a))) x := (hasDerivAt_ev hc.deriv hxρ).continuousAt
    have c2 : ContinuousAt (ev (cS n a)) x := (hasDerivAt_ev hc hxρ).continuousAt
    have hx0 : x ≠ 0 := (hI hx).1.ne'
    unfold dyc
    exact (((c1.mul continuousAt_id).sub c2).div (continuousAt_id.pow 2) (pow_ne_zero 2 hx0)).continuousWithinAt
  obtain ⟨D, hD⟩ := isCompact_Icc.exists_bound_of_continuousOn hdycc
  obtain ⟨K, hK⟩ := clField_lipschitz (κ := 2 * N / n - 1) (N := N) (a := yc n a x₁) (b := yc n a x₂) hκ0 hy11
  have hlip : ∀ y ∈ Icc (yc n a x₁) (yc n a x₂), ∀ u v : ℝ, 0 < u → y * u < 1 → 0 < v → y * v < 1 →
      |fld (2 * N / n - 1) N y u - fld (2 * N / n - 1) N y v| ≤ K * |u - v| := by
    intro y hy u v hu hu1 hv hv1
    have hyp : 0 < y := by linarith [hy.1]
    have hmem : ∀ {w : ℝ}, 0 < w → y * w < 1 → w ∈ Icc 0 (1 / y) := fun {w} h0 h1 =>
      ⟨h0.le, by rw [le_div_iff₀ hyp]; linarith⟩
    have h := (hK y hy).dist_le_mul u v
    have ex : clField (2 * N / n - 1) N y u = fld (2 * N / n - 1) N y u := by
      unfold clField; rw [cl_of_mem (hmem hu hu1).1 (hmem hu hu1).2]
    have ey : clField (2 * N / n - 1) N y v = fld (2 * N / n - 1) N y v := by
      unfold clField; rw [cl_of_mem (hmem hv hv1).1 (hmem hv hv1).2]
    rw [ex, ey] at h
    simpa [Real.dist_eq] using h
  set f : ℝ → ℝ := fun x => χ₂ (yc n a x) with hf
  set g : ℝ → ℝ := chic n a with hg
  have hcm : ∀ x ∈ Icc x₂ x₁, yc n a x ∈ Ioc 1 (yc n a x₂) := fun x hx => ⟨hy1 x (hI hx), (hyle x hx).2⟩
  have hfd : ∀ x ∈ Icc x₂ x₁, HasDerivWithinAt f (dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x)) (Icc x₂ x₁) x := by
    intro x hx
    have h1 := hd₂ (yc n a x) (hcm x hx)
    have h2 := (hder x (hI hx)).1.hasDerivWithinAt (s := Icc x₂ x₁)
    have h3 : HasDerivWithinAt (fun x => χ₂ (yc n a x)) (dyc n a x • fld (2 * N / n - 1) N (yc n a x) (χ₂ (yc n a x)))
        (Icc x₂ x₁) x := h1.scomp x h2 (fun x' hx' => hcm x' hx')
    rw [smul_eq_mul] at h3
    exact h3
  have hgd : ∀ x ∈ Icc x₂ x₁, HasDerivAt g (fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x) x := fun x hx =>
    (hder x (hI hx)).2
  have hΔ0 : ∀ x ∈ Icc x₂ x₁, g x - f x = 0 := by
    refine eq_zero_of_abs_deriv_le_mul_abs_self_of_eq_zero_right (f := fun x => g x - f x)
      (f' := fun x => fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x - dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x))
      (K := |D| * K) (a := x₂) (b := x₁) ?_ ?_ ?_ ?_
    · intro x hx
      exact ((hgd x hx).continuousAt.continuousWithinAt).sub (hfd x hx).continuousWithinAt
    · intro x hx
      have hnh : Icc x₂ x₁ ∈ 𝓝[Ici x] x :=
        mem_nhdsGE_iff_exists_Icc_subset.2 ⟨x₁, hx.2, Icc_subset_Icc hx.1 le_rfl⟩
      exact ((hgd x ⟨hx.1, hx.2.le⟩).hasDerivWithinAt.sub (hfd x ⟨hx.1, hx.2.le⟩)).mono_of_mem_nhdsWithin hnh
    · simp only [hf, hg]; rw [hb₂]; ring
    · intro x hx
      have hxI : x ∈ Icc x₂ x₁ := ⟨hx.1, hx.2.le⟩
      have hyI : yc n a x ∈ Icc (yc n a x₁) (yc n a x₂) := hyle x hxI
      have hcf := hc₂ (yc n a x) (hcm x hxI)
      have hcg := hst₁ x (hI hxI)
      have hgy : yc n a x * g x < 1 := hcg.2.2.1
      have := hlip (yc n a x) hyI (g x) (f x) hcg.2.1 hgy hcf.1 hcf.2
      rw [Real.norm_eq_abs, Real.norm_eq_abs, show fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x -
        dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x) = dyc n a x * (fld (2 * N / n - 1) N (yc n a x) (g x) -
        fld (2 * N / n - 1) N (yc n a x) (f x)) by ring, abs_mul]
      have hdD0 : ‖dyc n a x‖ ≤ D := hD x hxI
      have hdD : |dyc n a x| ≤ |D| := by rw [Real.norm_eq_abs] at hdD0; exact hdD0.trans (le_abs_self D)
      calc |dyc n a x| * |fld (2 * N / n - 1) N (yc n a x) (g x) - fld (2 * N / n - 1) N (yc n a x) (f x)|
          ≤ |D| * (K * |g x - f x|) := mul_le_mul hdD this (abs_nonneg _) (abs_nonneg _)
        _ = |D| * K * |g x - f x| := by ring
  have hx1 : g x₁ = f x₁ := by have := hΔ0 x₁ ⟨hx, le_rfl⟩; linarith
  have hχeq : χ₂ (yc n a x₁) = χ (yc n a x₁) := by
    have : chic n a x₁ = χ₂ (yc n a x₁) := hx1
    rw [← this, hb₁]
  intro y hy
  have hay : (1 + y) / 2 < y := by linarith [hy.1]
  have ha' : 1 < (1 + y) / 2 := by linarith [hy.1]
  have hsub1 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₁) := fun z hz => ⟨by linarith [hz.1], hz.2⟩
  have hsub2 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₂) := fun z hz => ⟨by linarith [hz.1], hz.2.trans hyx₂1⟩
  exact cone_unique (κ := 2 * N / n - 1) (N := N) (a := (1 + y) / 2) (b := yc n a x₁) (χ₁ := χ) (χ₂ := χ₂) hκ0 ha'
    (fun z hz => (hd₁ z (hsub1 hz)).mono hsub1) (fun z hz => hc₁ z (hsub1 hz))
    (fun z hz => (hd₂ z (hsub2 hz)).mono hsub2) (fun z hz => hc₂ z (hsub2 hz)) hχeq.symm ⟨hay.le, hy.2⟩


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


/-- **A uniform rate gives continuity.** If r(N, w) is continuous in N at N₀ for each w in (0, v₀) and |r(N, w) − C(N)| ≤ A w^ε
for all N near N₀ and w in (0, v₀), then C is continuous at N₀. -/
theorem cont_of_rate {r : ℝ → ℝ → ℝ} {C : ℝ → ℝ} {N₀ v0 A ε : ℝ} (hε : 0 < ε) (hv0 : 0 < v0)
    (hr : ∀ w ∈ Set.Ioo 0 v0, ContinuousAt (fun N => r N w) N₀)
    (hrate : ∀ᶠ N in 𝓝 N₀, ∀ w ∈ Set.Ioo 0 v0, |r N w - C N| ≤ A * w ^ ε) : ContinuousAt C N₀ := by
  rw [Metric.continuousAt_iff]
  intro η hη
  -- a w in (0, v0) with |A| w^ε < η / 3
  have hlim : Tendsto (fun w : ℝ => |A| * w ^ ε) (𝓝[>] 0) (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 ε (Or.inr hε.le)).tendsto
    rw [Real.zero_rpow hε.ne'] at h
    have := (h.const_mul |A|).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
    simpa using this
  obtain ⟨w, hw1, hw2⟩ : ∃ w ∈ Set.Ioo 0 v0, |A| * w ^ ε < η / 3 := by
    have e1 : ∀ᶠ w in 𝓝[>] (0 : ℝ), |A| * w ^ ε < η / 3 := hlim.eventually (gt_mem_nhds (by linarith))
    have e2 : ∀ᶠ w in 𝓝[>] (0 : ℝ), w ∈ Set.Ioo 0 v0 := by
      filter_upwards [Ioo_mem_nhdsGT hv0] with w hw using hw
    exact (e1.and e2).exists.imp fun w h => ⟨h.2, h.1⟩
  have hwε : 0 ≤ w ^ ε := Real.rpow_nonneg hw1.1.le ε
  have hAw : A * w ^ ε ≤ |A| * w ^ ε := mul_le_mul_of_nonneg_right (le_abs_self A) hwε
  have hrN := Metric.continuousAt_iff.mp (hr w hw1) (η / 3) (by linarith)
  obtain ⟨δ1, hδ1, hδ1'⟩ := hrN
  obtain ⟨δ2, hδ2, hδ2'⟩ := Metric.eventually_nhds_iff.mp hrate
  refine ⟨min δ1 δ2, lt_min hδ1 hδ2, fun N hN => ?_⟩
  have hN1 : dist N N₀ < δ1 := lt_of_lt_of_le hN (min_le_left _ _)
  have hN2 : dist N N₀ < δ2 := lt_of_lt_of_le hN (min_le_right _ _)
  have h1 := hδ2' hN2 w hw1
  have h0 : |r N₀ w - C N₀| ≤ A * w ^ ε := hδ2' (by simpa using hδ2) w hw1
  have h2 := hδ1' hN1
  rw [Real.dist_eq] at h2 ⊢
  have e : C N - C N₀ = -(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀) := by ring
  rw [e]
  calc |-(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀)|
      ≤ |-(r N w - C N) + (r N w - r N₀ w)| + |r N₀ w - C N₀| := abs_add_le _ _
    _ ≤ |-(r N w - C N)| + |r N w - r N₀ w| + |r N₀ w - C N₀| := by gcongr; exact abs_add_le _ _
    _ < η := by rw [abs_neg]; linarith


/-- A `ValidCenter` exists for every n > 1, N > n/2. -/
theorem center_data_exists {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) :
    ∃ a x₁ : ℝ, ∃ χ : ℝ → ℝ, ValidCenter n N a x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y) := by
  obtain ⟨ha, h2a, -, -⟩ := aof_spec hn hN
  obtain ⟨δ, x₁, hδ, hx₁, hst, -, -⟩ := DSS.EchoFreeCont.center_start_unif hn ha
  obtain ⟨-, hρ, hst'⟩ := hst (aof n N) (by simpa using hδ)
  obtain ⟨χ, hχ⟩ := valid_of_start hn hN ha h2a hx₁ hρ hst'
  exact ⟨aof n N, x₁, χ, hχ⟩

/-- The limit of r along any `ValidCenter` exists, for N > 1 not whole. -/
theorem limit_exists_valid {n N a x₁ : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N)
    (hint : ∀ k : ℕ, N ≠ k) (h : ValidCenter n N a x₁ χ) : ∃ C : ℝ, Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 C) := by
  obtain ⟨c, hc, hgap⟩ := exists_gap hN1 hint
  have hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j| := fun j _ => hgap j
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := h
  have hN0 : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ (by linarith)]; linarith
  have hκN : 1 + (2 * N / n - 1) < 2 * N := by
    have : 2 * N / n < 2 * N := by
      rw [div_lt_iff₀ (by linarith)]; nlinarith
    linarith
  obtain ⟨hxc, hχ1, hyχ1, hg1, -⟩ := hst₁ x₁ ⟨hx₁0, le_rfl⟩
  have hy1 : 1 < yc n a x₁ := by unfold yc; rw [lt_div_iff₀ hx₁0]; linarith
  have hg0 : 0 < gg (yc n a x₁) (χ (yc n a x₁)) := by rw [hb₁]; exact hg1
  have hS4 := S4_invariant_Ioc hκ0 hκN hd₁ hc₁ hg0
  have hcone : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y) :=
    fun y hy => ⟨(hc₁ y hy).1, (hc₁ y hy).2, hS4 y hy⟩
  obtain ⟨T, wa, hwa, hT⟩ := cone_s_decay hn hN hy1 hd₁ hcone
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  obtain ⟨C, hC, -⟩ := dev_explicit (n := n) (N := N) (b := yc n a x₁) (T := T) (wa := wa) (c := c)
    (w2 := min (min wa (yc n a x₁ - 1)) (min (slowRho n N c / 2) 1)) hn hN hN1 hc hden hd₁ hcone hT
    (lt_min (lt_min hwa (by linarith)) (lt_min (by positivity) one_pos))
    ((min_le_left _ _).trans (min_le_left _ _)) ((min_le_left _ _).trans (min_le_right _ _))
    ((min_le_right _ _).trans (min_le_left _ _)) ((min_le_right _ _).trans (min_le_right _ _))
  exact ⟨C, hC⟩

/-- **The center's constant, as a property of N.** Along every `ValidCenter` datum, r = (ψ_c − ψ₀)/w^N has the limit C at 0⁺. -/
def CenterConstProp (n N C : ℝ) : Prop :=
  ∀ a x₁ : ℝ, ∀ χ : ℝ → ℝ, ValidCenter n N a x₁ χ → Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 C)

/-- The limit does not depend on the datum: C(N) exists for N > 1 not whole, N > n/2. -/
theorem center_const_exists {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hint : ∀ k : ℕ, N ≠ k) :
    ∃ C : ℝ, CenterConstProp n N C := by
  obtain ⟨a₀, x₀, χ₀, hv₀, -⟩ := center_data_exists hn hN
  obtain ⟨C, hC⟩ := limit_exists_valid hn hN hN1 hint hv₀
  refine ⟨C, fun a x₂ χ hv => ?_⟩
  have haa : a = a₀ := by
    have h1 := hv.2.1
    have h2 := hv₀.2.1
    have ha := hv.1
    have ha0 := hv₀.1
    nlinarith [sq_nonneg (a - a₀), sq_nonneg (a + a₀)]
  subst haa
  have hev : ∀ {x₃ x₄ : ℝ} {χ₃ χ₄ : ℝ → ℝ}, ValidCenter n N a x₃ χ₃ → ValidCenter n N a x₄ χ₄ → x₄ ≤ x₃ →
      rr n N χ₃ =ᶠ[𝓝[>] 0] rr n N χ₄ := by
    intro x₃ x₄ χ₃ χ₄ h3 h4 hle
    have hagree := valid_agree hn hN h3 h4 hle
    have hy1 : 1 < yc n a x₃ := by
      obtain ⟨hxc, -⟩ := h3.2.2.2.2.1 x₃ ⟨h3.2.2.1, le_rfl⟩
      unfold yc; rw [lt_div_iff₀ h3.2.2.1]; linarith
    filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < yc n a x₃ - 1 by linarith)] with w hw
    unfold rr
    rw [hagree (1 + w) ⟨by linarith [hw.1], by linarith [hw.2]⟩]
  rcases le_total x₂ x₀ with h | h
  · exact hC.congr' (hev hv₀ hv h)
  · exact hC.congr' (hev hv hv₀ h).symm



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


theorem aof_cont {n N₀ : ℝ} (hn : 1 < n) (hN : n / 2 < N₀) : ContinuousAt (aof n) N₀ := by
  have hN0 : 0 < N₀ := by linarith
  unfold aof
  refine Real.continuous_sqrt.continuousAt.comp (f := fun N : ℝ => (2 * N - n) / (4 * N)) ?_
  exact ((continuousAt_const.mul continuousAt_id).sub continuousAt_const).div (continuousAt_const.mul continuousAt_id)
    (by show 4 * N₀ ≠ 0; positivity)

/-- **C is continuous at every N₀ > 1 not whole with N₀ > n/2.** -/
theorem Cc_continuousAt {n N₀ : ℝ} (hn : 1 < n) (hN : n / 2 < N₀) (hN1 : 1 < N₀) (hint : ∀ k : ℕ, N₀ ≠ k) :
    ContinuousAt (Cc n) N₀ := by
  have hN0 : 0 < N₀ := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  have hε1 : ε ≤ 1 := by rw [hε, div_le_one (by positivity)]; linarith
  obtain ⟨c, ρm, Bm, hc, hρm, t, htopen, ht0, htp, hslowcont⟩ := DSS.EchoFreeSlowCont.slow_unif (n := n) hN1 hint
  obtain ⟨hA0, h2A0, hNA0, -⟩ := aof_spec hn hN
  obtain ⟨δ, x₁, hδ, hx₁, hst, hycont, hchicont⟩ := DSS.EchoFreeCont.center_start_unif hn hA0
  have haofc : ContinuousAt (aof n) N₀ := aof_cont hn hN
  have hY : ContinuousAt (fun N => yc n (aof n N) x₁) N₀ := hycont.comp haofc
  have hX : ContinuousAt (fun N => chic n (aof n N) x₁) N₀ := hchicont.comp haofc
  have hY0 : 1 < yc n (aof n N₀) x₁ := by
    obtain ⟨-, -, hst'⟩ := hst (aof n N₀) (by simpa using hδ)
    obtain ⟨hxc, -⟩ := hst' x₁ ⟨hx₁, le_rfl⟩
    unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  set Ymin : ℝ := (1 + yc n (aof n N₀) x₁) / 2 with hYmin
  have hYminlt : Ymin < yc n (aof n N₀) x₁ := by rw [hYmin]; linarith
  have hYmin1 : 1 < Ymin := by rw [hYmin]; linarith
  have hgood : ∀ᶠ N in 𝓝 N₀, N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁ := by
    have e1 : ∀ᶠ N in 𝓝 N₀, N ∈ t := htopen.mem_nhds ht0
    have e2 : ∀ᶠ N in 𝓝 N₀, n / 2 < N := lt_mem_nhds hN
    have e3 : ∀ᶠ N in 𝓝 N₀, N₀ / 2 < N := lt_mem_nhds (by linarith)
    have e4 : ∀ᶠ N in 𝓝 N₀, N < 2 * N₀ := gt_mem_nhds (by linarith)
    have e5 : ∀ᶠ N in 𝓝 N₀, |aof n N - aof n N₀| < δ :=
      (haofc.sub continuousAt_const).abs.eventually (gt_mem_nhds (by simpa using hδ))
    have e6 : ∀ᶠ N in 𝓝 N₀, Ymin < yc n (aof n N) x₁ := hY.eventually (lt_mem_nhds hYminlt)
    exact e1.and (e2.and (e3.and (e4.and (e5.and e6))))
  have hex : ∀ N : ℝ, (n / 2 < N ∧ |aof n N - aof n N₀| < δ) → ∃ χ : ℝ → ℝ,
      ValidCenter n N (aof n N) x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < gg y (χ y) := by
    intro N ⟨hNn, hNδ⟩
    obtain ⟨hapos, hρ, hst'⟩ := hst (aof n N) hNδ
    obtain ⟨-, h2a, -, -⟩ := aof_spec hn hNn
    exact valid_of_start hn hNn hapos h2a hx₁ hρ hst'
  choose! χ hχ using hex
  set κhi : ℝ := 2 * (2 * N₀) / n - 1 with hκhi
  obtain ⟨wd0, hwd0, hwd01, hsm⟩ := exists_small (n := n) (N := N₀ / 2) (κ := κhi) hn (by positivity)
  set wd : ℝ := min wd0 (Ymin - 1) with hwd
  have hwd_pos : 0 < wd := lt_min hwd0 (by linarith)
  have hwd1 : wd ≤ 1 := (min_le_left _ _).trans hwd01
  have hwd_Y : wd ≤ Ymin - 1 := min_le_right _ _
  set Yc : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hYc
  set Tb : ℝ := max (2 / wd ^ ε) (Yc ^ 2) with hTb
  set w2 : ℝ := min wd (min (ρm / 2) 1) with hw2
  have hw2pos : 0 < w2 := lt_min hwd_pos (lt_min (by positivity) one_pos)
  set v0 : ℝ := w2 / 2 with hv0
  have hv0pos : 0 < v0 := by positivity
  have hv0w2 : v0 < w2 := by rw [hv0]; linarith
  have hw2ρ : w2 ≤ ρm / 2 := (min_le_right _ _).trans (min_le_left _ _)
  have hw2wd : w2 ≤ wd := min_le_left _ _
  have hw21 : w2 ≤ 1 := (min_le_right _ _).trans (min_le_right _ _)
  -- the solutions are valid, in the cone with g > 0, and their ψ² decays with the uniform constant
  have hκN : ∀ N, n / 2 < N → 0 ≤ 2 * N / n - 1 := fun N hNn => by
    rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hdecay : ∀ N, (N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁) → ∀ w ∈ Ioc 0 wd, (1 - χ N (1 + w)) ^ 2 ≤ Tb * w ^ (1 + ε) := by
    intro N ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩
    obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNδ⟩
    obtain ⟨-, -, -, -, -, -, hd, hc⟩ := hv
    exact decay_unif (n := n) (Nlo := N₀ / 2) (Nhi := 2 * N₀) (wd0 := wd0) (b := yc n (aof n N) x₁) hn
      hNlo.le hNhi.le hNn hsm hwd_pos (min_le_left _ _) hwd1 (by linarith) hd (fun y hy => ⟨(hc y hy).1, (hc y hy).2, hg y hy⟩)
  have hrateN : ∀ N, (N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁) → ∀ w ∈ Set.Ioo 0 v0,
      |rr n N (χ N) w - Cc n N| ≤ Lf n N Tb / ε * (|rr n N (χ N) v0| * Real.exp (Lf n N Tb / ε * v0 ^ ε)) * w ^ ε := by
    intro N hN'
    obtain ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩ := hN'
    obtain ⟨hN1', hden, hρN, -, hint'⟩ := htp N hNt
    obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNδ⟩
    have hv' := hv
    obtain ⟨-, -, -, -, -, -, hd, hcn⟩ := hv
    have hN0' : 0 < N := by linarith
    have hκ0 := hκN N hNn
    have hmain := dev_explicit (n := n) (N := N) (b := yc n (aof n N) x₁) (T := Tb) (wa := wd) (c := c) (w2 := w2)
      (χ := χ N) hn hNn hN1' hc hden hd (fun y hy => ⟨(hcn y hy).1, (hcn y hy).2, hg y hy⟩)
      (hdecay N ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩) hw2pos hw2wd (by linarith) (by linarith) hw21
    obtain ⟨C, hC, hrate⟩ := hmain
    have hCC : C = Cc n N := tendsto_nhds_unique hC (Cc_spec hn hNn hN1' hint' _ _ _ hv')
    intro w hw
    rw [← hCC]
    exact hrate v0 ⟨hv0pos, hv0w2⟩ w hw
  have hsol : ∀ᶠ N in 𝓝 N₀, n / 2 < N ∧
      (∀ y ∈ Ioc 1 (yc n (aof n N) x₁), HasDerivWithinAt (χ N) (fld (2 * N / n - 1) N y (χ N y)) (Ioc 1 (yc n (aof n N) x₁)) y) ∧
      (∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < χ N y ∧ y * χ N y < 1) ∧ χ N (yc n (aof n N) x₁) = chic n (aof n N) x₁ := by
    filter_upwards [hgood] with N hN'
    obtain ⟨-, hNn, -, -, hNδ, -⟩ := hN'
    obtain ⟨hv, -⟩ := hχ N ⟨hNn, hNδ⟩
    obtain ⟨-, -, -, -, -, hb, hd, hcn⟩ := hv
    exact ⟨hNn, hd, hcn, hb⟩
  have hflow : ∀ y0, 1 < y0 → y0 < yc n (aof n N₀) x₁ → ContinuousAt (fun N => χ N y0) N₀ := fun y0 h1 h2 =>
    DSS.EchoFreeFlow.flow_cont (n := n) (N0 := N₀) (y0 := y0) (Y := fun N => yc n (aof n N) x₁)
      (X := fun N => chic n (aof n N) x₁) (χ := χ) hn hN0 hY hX h1 h2 hsol
  have hrc : ∀ w ∈ Set.Ioc 0 v0, ContinuousAt (fun N => rr n N (χ N) w) N₀ := by
    intro w hw
    have hwρ : w < ρm := by linarith [hw.2, hv0w2, hw2ρ, hρm]
    have h1 : w < yc n (aof n N₀) x₁ - 1 := by linarith [hw.2, hv0w2, hw2wd, hwd_Y, hYminlt]
    unfold rr
    refine ((continuousAt_const.sub (hflow (1 + w) (by linarith [hw.1]) (by linarith))).sub
      (hslowcont w hw.1 hwρ)).div ?_ ?_
    · exact Real.continuousAt_const_rpow hw.1.ne'
    · exact (Real.rpow_pos_of_pos hw.1 _).ne'
  set Lb : ℝ := Lf n N₀ Tb + 1 with hLb
  have hLev : ∀ᶠ N in 𝓝 N₀, Lf n N Tb < Lb := (Lf_cont hN1).eventually (gt_mem_nhds (by rw [hLb]; linarith))
  set R0 : ℝ := |rr n N₀ (χ N₀) v0| with hR0
  have hRev : ∀ᶠ N in 𝓝 N₀, |rr n N (χ N) v0| < R0 + 1 :=
    ((hrc v0 ⟨hv0pos, le_rfl⟩).abs).eventually (gt_mem_nhds (by linarith))
  set A : ℝ := Lb / ε * ((R0 + 1) * Real.exp (Lb / ε * v0 ^ ε)) with hA
  have hrate : ∀ᶠ N in 𝓝 N₀, ∀ w ∈ Set.Ioo 0 v0, |rr n N (χ N) w - Cc n N| ≤ A * w ^ ε := by
    filter_upwards [hgood, hLev, hRev] with N hN' hL hR w hw
    refine (hrateN N hN' w hw).trans ?_
    obtain ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩ := hN'
    obtain ⟨hN1', -, -, -, -⟩ := htp N hNt
    have hB0 := slowB_pos hN1'
    have hκ0 := hκN N hNn
    have hNp : 0 < N := by linarith
    have hLf0 : 0 ≤ Lf n N Tb := by unfold Lf; positivity
    have hΛ : Lf n N Tb / ε ≤ Lb / ε := div_le_div_of_nonneg_right hL.le hε0.le
    have hΛ0 : 0 ≤ Lf n N Tb / ε := by positivity
    have hwε : 0 ≤ w ^ ε := Real.rpow_nonneg hw.1.le ε
    have hv0ε : 0 ≤ v0 ^ ε := Real.rpow_nonneg hv0pos.le ε
    refine mul_le_mul_of_nonneg_right ?_ hwε
    rw [hA]
    refine mul_le_mul hΛ (mul_le_mul hR.le ?_ (Real.exp_pos _).le (by linarith [abs_nonneg (rr n N₀ (χ N₀) v0)]))
      (by positivity) (hΛ0.trans hΛ)
    exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right hΛ hv0ε)
  exact cont_of_rate (r := fun N w => rr n N (χ N) w) (C := Cc n) hε0 hv0pos
    (fun w hw => hrc w ⟨hw.1, hw.2.le⟩) hrate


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


/-! ### The pole: the reference curve Φ = P + a_k (w^k − w^N) -/

/-- **(1 − w^τ)/τ is at most 4 w^(−1/2)** for 0 < w ≤ 1 and 0 < |τ| ≤ 1/4. -/
theorem one_sub_rpow_bound {w τ : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (hτ0 : τ ≠ 0) (hτ : |τ| ≤ 1 / 4) :
    |1 - w ^ τ| ≤ 4 * |τ| * w ^ (-(1 / 2 : ℝ)) := by
  set L : ℝ := -Real.log w with hL
  have hL0 : 0 ≤ L := by rw [hL]; linarith [Real.log_nonpos hw.le hw1]
  have hwτ : w ^ τ = Real.exp (-(τ * L)) := by
    rw [Real.rpow_def_of_pos hw, hL]; congr 1; ring
  have hLb : L ≤ 4 * w ^ (-(1 / 4 : ℝ)) := by
    have h1 := Real.log_le_sub_one_of_pos (Real.rpow_pos_of_pos hw (-(1 / 4 : ℝ)))
    rw [Real.log_rpow hw] at h1
    rw [hL]; linarith
  have hw4 : w ^ (-|τ|) ≤ w ^ (-(1 / 4 : ℝ)) :=
    Real.rpow_le_rpow_of_exponent_ge hw hw1 (by linarith)
  have hsq : w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ)) = w ^ (-(1 / 2 : ℝ)) := by
    rw [← Real.rpow_add hw]; norm_num
  have hwt : 0 < w ^ (-(1 / 4 : ℝ)) := Real.rpow_pos_of_pos hw _
  rcases lt_or_gt_of_ne hτ0 with hneg | hpos
  · -- τ < 0: w^τ = exp(|τ| L) ≥ 1
    have hy : 0 ≤ -τ * L := by nlinarith
    have hexp : w ^ τ = Real.exp (-τ * L) := by rw [hwτ]; congr 1; ring
    have hge : 1 ≤ w ^ τ := by rw [hexp]; exact Real.one_le_exp hy
    have h2 : Real.exp (-τ * L) - 1 ≤ (-τ * L) * Real.exp (-τ * L) := by
      have := Real.add_one_le_exp (-(-τ * L))
      have h3 : 0 < Real.exp (-τ * L) := Real.exp_pos _
      have h4 : Real.exp (-(-τ * L)) * Real.exp (-τ * L) = 1 := by rw [← Real.exp_add]; simp
      nlinarith
    have h5 : Real.exp (-τ * L) = w ^ (-|τ|) := by
      rw [← hexp, abs_of_neg hneg, neg_neg]
    rw [abs_of_nonpos (by linarith), abs_of_neg hneg]
    have : w ^ τ - 1 ≤ (-τ * L) * w ^ τ := by rw [hexp]; exact h2
    have hwτ' : w ^ τ = w ^ (-|τ|) := by rw [← h5, hexp]
    calc -(1 - w ^ τ) = w ^ τ - 1 := by ring
      _ ≤ (-τ * L) * w ^ τ := this
      _ = (-τ) * (L * w ^ (-|τ|)) := by rw [hwτ']; ring
      _ ≤ (-τ) * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ (by linarith)
          exact mul_le_mul hLb hw4 (Real.rpow_pos_of_pos hw _).le (by positivity)
      _ = 4 * (-τ) * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring
  · -- τ > 0: 0 ≤ 1 − w^τ ≤ τ L
    have hy : 0 ≤ τ * L := by positivity
    have h1 : 1 - τ * L ≤ Real.exp (-(τ * L)) := by linarith [Real.add_one_le_exp (-(τ * L))]
    have h2 : Real.exp (-(τ * L)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    rw [hwτ, abs_of_pos hpos, abs_of_nonneg (by linarith)]
    have hw3 : 1 ≤ w ^ (-(1 / 4 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
    calc 1 - Real.exp (-(τ * L)) ≤ τ * L := by linarith
      _ ≤ τ * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ hpos.le
          nlinarith
      _ = 4 * τ * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring



/-- θ(w) = R/(2 (N − k)) (w^k − w^N): the resonant part a_k (w^k − w^N) of the reference curve (R = R_k(N)). -/
def theta (R N : ℝ) (k : ℕ) (w : ℝ) : ℝ := R / (2 * (N - k)) * (w ^ k - w ^ N)

/-- Its derivative. -/
def theta' (R N : ℝ) (k : ℕ) (w : ℝ) : ℝ := R / (2 * (N - k)) * ((k : ℝ) * w ^ (k - 1) - N * w ^ (N - 1))

theorem theta_deriv (R N : ℝ) (k : ℕ) {w : ℝ} (hw : 0 < w) : HasDerivAt (theta R N k) (theta' R N k w) w := by
  have h1 := hasDerivAt_pow k w
  have h2 := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hw.ne')
  exact (h1.sub h2).const_mul (R / (2 * (N - k)))

/-- R w^k + 2 w θ′ − 2 N θ = 0: the resonant term cancels the first residual of the polynomial part. -/
theorem theta_resonance {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) {w : ℝ} (hw : 0 < w) :
    R * w ^ k + 2 * w * theta' R N k w - 2 * N * theta R N k w = 0 := by
  have hτ : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e1 : w * w ^ (k - 1) = w ^ k := by
    rw [← pow_succ']; congr 1; omega
  have e2 : w * w ^ (N - 1) = w ^ N := by
    rw [Real.rpow_sub_one hw.ne']; field_simp
  unfold theta theta'
  have : 2 * w * (R / (2 * (N - k)) * ((k : ℝ) * w ^ (k - 1) - N * w ^ (N - 1))) =
      R / (2 * (N - k)) * (2 * k * (w * w ^ (k - 1)) - 2 * N * (w * w ^ (N - 1))) := by ring
  rw [this, e1, e2]
  field_simp
  ring

theorem theta_bound {R N : ℝ} {k : ℕ} (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta R N k w| ≤ 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ N = w ^ k * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]; congr 1; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  unfold theta
  rw [e, show w ^ k - w ^ k * w ^ (N - k) = w ^ k * (1 - w ^ (N - k)) by ring, abs_mul, abs_mul, abs_div,
    abs_of_pos (pow_pos hw k)]
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have : |2 * (N - k)| = 2 * |N - k| := by rw [abs_mul, abs_two]
  rw [this]
  calc |R| / (2 * |N - k|) * (w ^ k * |1 - w ^ (N - k)|) ≤ |R| / (2 * |N - k|) * (w ^ k * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by
        gcongr
    _ = 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring

theorem theta'_bound {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta' R N k w| ≤ |R| / 2 * (1 + 4 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ (N - 1) = w ^ (k - 1) * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]
    congr 1
    have : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by rw [Nat.cast_sub hk]; simp
    rw [this]; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  have hw0 : (1 : ℝ) ≤ w ^ (-(1 / 2 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have key : theta' R N k w = -(R / 2) * w ^ (k - 1) + R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k))) := by
    unfold theta'
    rw [e]
    field_simp
    ring
  rw [key]
  have hp : 0 < w ^ (k - 1) := pow_pos hw _
  have h1 : |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| ≤ |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    simp only [abs_mul, abs_div, abs_two, abs_of_pos hp]
    calc |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * |1 - w ^ (N - k)|)
        ≤ |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by gcongr
      _ = |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring
  have h2 : |-(R / 2) * w ^ (k - 1)| ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    rw [abs_mul, abs_neg, abs_div, abs_two, abs_of_pos hp]
    have hq := mul_nonneg (mul_nonneg (abs_nonneg R) hp.le) (sub_nonneg.2 hw0)
    nlinarith [hq]
  calc _ ≤ |-(R / 2) * w ^ (k - 1)| + |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| := abs_add_le _ _
    _ ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) + |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := add_le_add h2 h1
    _ = |R| / 2 * (1 + 4 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by ring



/-- **The residual of the reference curve Φ = P + θ is small.** In the variables a = w^(k−1) (a ≤ w for k ≥ 2) and s = w^(−1/2)
(s ≥ 1, w s² = 1): if E(P) = (w (w + 2) + κ (w + P)²) P′ − 2N ((1 + w) P − w) satisfies |E(P) − R w a| ≤ M_res w² a,
|P| ≤ M_p w, |P′| ≤ M_p′, |θ| ≤ c₀ w a s, |θ′| ≤ c₁ a s and R w a + 2 w θ′ − 2 N θ = 0, then
|E(P + θ)| ≤ M₅ w² a s with M₅ explicit. -/
theorem EPhi_abstract {w a s κ N R Mp Mp' Mres c0 c1 P P' θ θ' Eres : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (ha : 0 < a) (haw : a ≤ w)
    (hs : 1 ≤ s) (hws : w * s ^ 2 = 1) (hκ : 0 ≤ κ) (hMres : 0 ≤ Mres) (hMp : 0 ≤ Mp) (hc0 : 0 ≤ c0)
    (hc1 : 0 ≤ c1)
    (hP : |P| ≤ Mp * w) (hP' : |P'| ≤ Mp') (hθ : |θ| ≤ c0 * (w * a) * s) (hθ' : |θ'| ≤ c1 * a * s)
    (hEres : Eres = (w * (w + 2) + κ * (w + P) ^ 2) * P' - 2 * N * ((1 + w) * P - w))
    (hres : |Eres - R * (w * a)| ≤ Mres * (w ^ 2 * a))
    (hθres : R * (w * a) + 2 * w * θ' - 2 * N * θ = 0) :
    |(w * (w + 2) + κ * (w + (P + θ)) ^ 2) * (P' + θ') - 2 * N * ((1 + w) * (P + θ) - w)| ≤
      (Mres + (1 + κ * (1 + Mp) ^ 2) * c1 + 2 * |N| * c0 + 2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) *
        (w ^ 2 * a) * s := by
  have hid : (w * (w + 2) + κ * (w + (P + θ)) ^ 2) * (P' + θ') - 2 * N * ((1 + w) * (P + θ) - w) =
      (Eres - R * (w * a)) + (R * (w * a) + 2 * w * θ' - 2 * N * θ) + (w ^ 2 + κ * (w + P) ^ 2) * θ' - 2 * N * w * θ +
        κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') := by
    rw [hEres]; ring
  rw [hid, hθres, add_zero]
  have has : a * s ≤ 1 := by
    have h1 : w * s ≤ 1 := by nlinarith [mul_pos hw (by linarith : (0 : ℝ) < s)]
    nlinarith
  have hPw : |w + P| ≤ (1 + Mp) * w := by
    calc |w + P| ≤ |w| + |P| := abs_add_le _ _
      _ ≤ w + Mp * w := by rw [abs_of_pos hw]; linarith
      _ = (1 + Mp) * w := by ring
  have hPt : |P' + θ'| ≤ Mp' + c1 := by
    calc |P' + θ'| ≤ |P'| + |θ'| := abs_add_le _ _
      _ ≤ Mp' + c1 * a * s := add_le_add hP' hθ'
      _ ≤ Mp' + c1 := by nlinarith [mul_le_mul_of_nonneg_left has hc1]
  have hws2 : 0 ≤ w ^ 2 * a * s := by positivity
  -- the five terms
  have t0 : |Eres - R * (w * a)| ≤ Mres * (w ^ 2 * a) * s := by
    calc _ ≤ Mres * (w ^ 2 * a) := hres
      _ ≤ Mres * (w ^ 2 * a) * s := by
          have : 0 ≤ Mres * (w ^ 2 * a) := by positivity
          nlinarith
  have t1 : |(w ^ 2 + κ * (w + P) ^ 2) * θ'| ≤ (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s := by
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ w ^ 2 + κ * (w + P) ^ 2)]
    have hq : (w + P) ^ 2 ≤ ((1 + Mp) * w) ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hPw 2
    have hD : w ^ 2 + κ * (w + P) ^ 2 ≤ (1 + κ * (1 + Mp) ^ 2) * w ^ 2 := by nlinarith [mul_le_mul_of_nonneg_left hq hκ]
    calc (w ^ 2 + κ * (w + P) ^ 2) * |θ'| ≤ ((1 + κ * (1 + Mp) ^ 2) * w ^ 2) * (c1 * a * s) :=
          mul_le_mul hD hθ' (abs_nonneg _) (by positivity)
      _ = (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s := by ring
  have t2 : |2 * N * w * θ| ≤ 2 * |N| * c0 * (w ^ 2 * a) * s := by
    rw [abs_mul, abs_mul, abs_mul, abs_two, abs_of_pos hw]
    calc 2 * |N| * w * |θ| ≤ 2 * |N| * w * (c0 * (w * a) * s) := by gcongr
      _ = 2 * |N| * c0 * (w ^ 2 * a) * s := by ring
  have t3 : |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| ≤
      (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by
    have hθ2 : θ ^ 2 ≤ c0 ^ 2 * (w ^ 2 * a) * s := by
      have h1 : θ ^ 2 ≤ (c0 * (w * a) * s) ^ 2 := by
        rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hθ 2
      calc θ ^ 2 ≤ (c0 * (w * a) * s) ^ 2 := h1
        _ = c0 ^ 2 * (w * a ^ 2 * (w * s ^ 2)) := by ring
        _ = c0 ^ 2 * (w * a ^ 2) := by rw [hws]; ring
        _ ≤ c0 ^ 2 * (w ^ 2 * a * s) := by
            apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
            have h1 : w * a ^ 2 ≤ w ^ 2 * a := by
              calc w * a ^ 2 = (w * a) * a := by ring
                _ ≤ (w * a) * w := mul_le_mul_of_nonneg_left haw (by positivity)
                _ = w ^ 2 * a := by ring
            have h2 : w ^ 2 * a ≤ w ^ 2 * a * s := le_mul_of_one_le_right (by positivity) hs
            linarith
        _ = c0 ^ 2 * (w ^ 2 * a) * s := by ring
    have hin : |2 * (w + P) * θ + θ ^ 2| ≤ 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s := by
      calc |2 * (w + P) * θ + θ ^ 2| ≤ |2 * (w + P) * θ| + |θ ^ 2| := abs_add_le _ _
        _ ≤ 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s := by
            refine add_le_add ?_ (by rw [abs_of_nonneg (sq_nonneg θ)]; exact hθ2)
            rw [abs_mul, abs_mul, abs_two]
            calc 2 * |w + P| * |θ| ≤ 2 * ((1 + Mp) * w) * (c0 * (w * a) * s) := by gcongr
              _ = 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s := by ring
    rw [abs_mul, abs_mul, abs_of_nonneg hκ]
    calc κ * |2 * (w + P) * θ + θ ^ 2| * |P' + θ'| ≤ κ * (2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s) * (Mp' + c1) := by
          gcongr
      _ = (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by ring
  calc _ ≤ |Eres - R * (w * a)| + |(w ^ 2 + κ * (w + P) ^ 2) * θ'| + |2 * N * w * θ| +
        |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by
        have e : Eres - R * (w * a) + (w ^ 2 + κ * (w + P) ^ 2) * θ' - 2 * N * w * θ +
            κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') = (Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ' +
            (-(2 * N * w * θ)) + κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') := by ring
        rw [e]
        calc _ ≤ |(Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ' + (-(2 * N * w * θ))| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := abs_add_le _ _
          _ ≤ |(Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ'| + |-(2 * N * w * θ)| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by gcongr; exact abs_add_le _ _
          _ ≤ |Eres - R * (w * a)| + |(w ^ 2 + κ * (w + P) ^ 2) * θ'| + |-(2 * N * w * θ)| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by gcongr; exact abs_add_le _ _
          _ = _ := by rw [abs_neg]
    _ ≤ Mres * (w ^ 2 * a) * s + (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s + 2 * |N| * c0 * (w ^ 2 * a) * s +
        (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by
        linarith
    _ = _ := by ring



/-- **A linear equation with an integrable forcing stays bounded.** If q′ = h q + f on (0, v) with |h| ≤ L w^(ε−1) and
|f| ≤ M w^(−3/4), then q(w)² ≤ (1 + q(u)²) exp (2 (L/ε) u^ε + 4 M u^(1/4)) for 0 < w < u < v. -/
theorem forced_bound {q h f : ℝ → ℝ} {v L M ε : ℝ} (hε : 0 < ε) (hL : 0 ≤ L) (hM : 0 ≤ M)
    (hd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt q (h w * q w + f w) w)
    (hh : ∀ w ∈ Set.Ioo 0 v, |h w| ≤ L * w ^ (ε - 1))
    (hf : ∀ w ∈ Set.Ioo 0 v, |f w| ≤ M * w ^ (-(3 / 4 : ℝ))) :
    ∀ u ∈ Set.Ioo 0 v, ∀ w ∈ Set.Ioo 0 u,
      q w ^ 2 ≤ (1 + q u ^ 2) * Real.exp (2 * (L / ε * u ^ ε) + 4 * M * u ^ (1 / 4 : ℝ)) := by
  set G : ℝ → ℝ := fun w => 2 * (L / ε * w ^ ε) + 4 * M * w ^ (1 / 4 : ℝ) with hG
  have hGd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt G (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))) w := by
    intro w hw
    have h1 := ((Real.hasDerivAt_rpow_const (p := ε) (x := w) (Or.inl hw.1.ne')).const_mul (L / ε)).const_mul 2
    have h2 := (Real.hasDerivAt_rpow_const (p := (1 / 4 : ℝ)) (x := w) (Or.inl hw.1.ne')).const_mul (4 * M)
    refine (h1.add h2).congr_deriv ?_
    have : (1 / 4 : ℝ) - 1 = -(3 / 4) := by norm_num
    rw [this]
    field_simp
  set Y : ℝ → ℝ := fun w => (1 + q w ^ 2) * Real.exp (G w) with hY
  have hYd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt Y (Real.exp (G w) * (2 * q w * (h w * q w + f w) +
      (1 + q w ^ 2) * (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))))) w := by
    intro w hw
    have h1 := (((hd w hw).pow 2).const_add 1).mul (hGd w hw).exp
    refine h1.congr_deriv ?_
    simp only [Pi.pow_apply]
    ring
  have hmono : MonotoneOn Y (Set.Ioo 0 v) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 v) (fun w hw => (hYd w hw).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => (hYd w hw).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      rw [(hYd w hw).deriv]
      refine mul_nonneg (Real.exp_pos _).le ?_
      have hp1 : 0 ≤ w ^ (ε - 1) := Real.rpow_nonneg hw.1.le _
      have hp2 : 0 ≤ w ^ (-(3 / 4 : ℝ)) := Real.rpow_nonneg hw.1.le _
      have h1 := hh w hw
      have h2 := hf w hw
      have hq := sq_nonneg (q w)
      have e1 : h w * q w ^ 2 ≥ -(L * w ^ (ε - 1)) * q w ^ 2 := by
        have := (abs_le.mp h1).1
        nlinarith
      have e2 : f w * q w ≥ -(M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
        have h4 : |q w| ≤ (1 + q w ^ 2) / 2 := by nlinarith [sq_nonneg (|q w| - 1), sq_abs (q w)]
        have h6 : |f w * q w| ≤ (M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
          rw [abs_mul]; exact mul_le_mul h2 h4 (abs_nonneg _) (by positivity)
        have := neg_abs_le (f w * q w)
        linarith
      nlinarith [mul_nonneg hL hp1, mul_nonneg hM hp2, mul_nonneg (mul_nonneg hM hp2) hq]
  intro u hu w hw
  have hw' : w ∈ Set.Ioo 0 v := ⟨hw.1, hw.2.trans hu.2⟩
  have h1 := hmono hw' hu hw.2.le
  simp only [hY] at h1
  have hGw : 0 ≤ G w := by
    simp only [hG]
    have := Real.rpow_nonneg hw.1.le ε
    have := Real.rpow_nonneg hw.1.le (1 / 4 : ℝ)
    positivity
  calc q w ^ 2 ≤ (1 + q w ^ 2) * Real.exp (G w) := by
        have : 1 ≤ Real.exp (G w) := Real.one_le_exp hGw
        nlinarith [sq_nonneg (q w)]
    _ ≤ (1 + q u ^ 2) * Real.exp (G u) := h1



/-- **r = (ψ − Φ)/w^N for a solution ψ and an approximate solution Φ with residual E.** r′ = r h + f with h = H − N/w and
f = −E/(D w^N), D the bracket at ψ. -/
theorem rderiv_forced {κ N w E : ℝ} {ψ0 ψ0' ψ ψ' : ℝ → ℝ} (hwp : 0 < w) (h0 : HasDerivAt ψ0 (ψ0' w) w)
    (e0 : (w * (w + 2) + κ * (w + ψ0 w) ^ 2) * ψ0' w = 2 * N * ((1 + w) * ψ0 w - w) + E)
    (h1 : HasDerivAt ψ (ψ' w) w)
    (e1 : (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hD1 : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2) :
    HasDerivAt (fun w => (ψ w - ψ0 w) / w ^ N)
      (((ψ w - ψ0 w) / w ^ N) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / w) +
        (-E / ((w * (w + 2) + κ * (w + ψ w) ^ 2) * w ^ N))) w := by
  have hz' := h1.sub h0
  have hp := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hwp.ne')
  have hA : 0 < w ^ N := Real.rpow_pos_of_pos hwp N
  have hq := hz'.div hp hA.ne'
  refine hq.congr_deriv ?_
  have key : (w * (w + 2) + κ * (w + ψ w) ^ 2) * (ψ' w - ψ0' w) =
      (ψ w - ψ0 w) * (2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) - E := by
    linear_combination e1 - e0
  have hsum : (w + ψ0 w) + (ψ w - ψ0 w) = w + ψ w := by ring
  have hDne := hD1.ne'
  have hzp : ψ' w - ψ0' w = (ψ w - ψ0 w) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
      (w * (w + 2) + κ * (w + ψ w) ^ 2)) - E / (w * (w + 2) + κ * (w + ψ w) ^ 2) := by
    field_simp
    linarith [key]
  have hpow : w ^ (N - 1) = w ^ N / w := Real.rpow_sub_one hwp.ne' N
  simp only [Pi.sub_apply, hsum]
  rw [hpow, show (ψ' w - ψ0' w) = _ from hzp]
  field_simp
  ring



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



/-- The values of the polynomial P = Σ_(i<k) a_i w^i and of its derivative. -/
def Pv (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : ℝ := ∑ i ∈ Finset.range k, a i * w ^ i

def Pd (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : ℝ := ∑ i ∈ Finset.range k, a i * ((i : ℝ) * w ^ (i - 1))

theorem Pv_deriv (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : HasDerivAt (Pv k a) (Pd k a w) w := by
  unfold Pv Pd
  exact HasDerivAt.fun_sum (u := Finset.range k) (A := fun i x => a i * x ^ i) (A' := fun i => a i * ((i : ℝ) * w ^ (i - 1)))
    (x := w) (fun i _ => (hasDerivAt_pow i w).const_mul (a i))

theorem eval_Ppoly (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Ppoly k a) = Pv k a w ∧ Polynomial.eval w (Polynomial.derivative (Ppoly k a)) = Pd k a w := by
  constructor
  · simp [Ppoly, Pv, Polynomial.eval_finsetSum]
  · simp [Ppoly, Pd, Polynomial.eval_finsetSum, Polynomial.derivative_X_pow]

theorem eval_Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Epoly n N k a) =
      (w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - 2 * N * ((1 + w) * Pv k a w - w) := by
  obtain ⟨h1, h2⟩ := eval_Ppoly k a w
  simp [Epoly, h1, h2]

theorem Epoly_coeff (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (j : ℕ) :
    (Epoly n N k a).coeff j = coeff j (Eser n N (trunc' k a)) := by
  rw [← coe_Epoly, Polynomial.coeff_coe]

/-- **The residual of the polynomial part.** For 0 < w ≤ 1: |E(P)(w) − R_k w^k| ≤ M_res w^(k+1) with R_k = `Rj n N a k` and
M_res = Σ_(k < j < 3k) |coeff_j|, the coefficients of the residual of the cut series (those below k vanish by the recursion). -/
theorem Epoly_resid {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (hN : N ≠ 1) (hNj : ∀ i : ℕ, i < k → (i : ℝ) ≠ N)
    (a : ℕ → ℝ) (ha0 : a 0 = 0) (hak : a = echoA n N) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |(w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - 2 * N * ((1 + w) * Pv k a w - w) - Rj n N a k * w ^ k| ≤
      (∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))|) * w ^ (k + 1) := by
  rw [← eval_Epoly]
  have hdeg : (Epoly n N k a).natDegree < 3 * k := by
    have : (Epoly n N k a).natDegree ≤ 3 * k - 1 := by
      rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
      intro j hj
      rw [Epoly_coeff]
      exact Eser_trunc_high hk a ha0 (by omega)
    omega
  rw [Polynomial.eval_eq_sum_range' hdeg]
  have hsplit : ∑ j ∈ Finset.range (3 * k), (Epoly n N k a).coeff j * w ^ j =
      ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j + ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    (Finset.sum_range_add_sum_Ico _ (by omega)).symm
  have hlow : ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    rw [Epoly_coeff, hak, Eser_trunc_low hN hNj (Finset.mem_range.mp hj), zero_mul]
  have hk' : ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j =
      (Epoly n N k a).coeff k * w ^ k + ∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    Finset.sum_eq_sum_Ico_succ_bot (by omega) _
  rw [hsplit, hlow, zero_add, hk', Epoly_coeff, Eser_trunc_k hk a ha0, add_sub_cancel_left]
  calc |∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j|
      ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |(Epoly n N k a).coeff j * w ^ j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))| * w ^ (k + 1) := by
        refine Finset.sum_le_sum fun j hj => ?_
        rw [Finset.mem_Ico] at hj
        rw [abs_mul, abs_of_pos (pow_pos hw j), Epoly_coeff]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hw.le hw1 hj.1) (abs_nonneg _)
    _ = _ := by rw [← Finset.sum_mul]

/-- |P(w)| ≤ M_p w and |P′(w)| ≤ M_p′ for 0 < w ≤ 1 and a₀ = 0. -/
theorem Pv_bound (k : ℕ) (a : ℕ → ℝ) (ha0 : a 0 = 0) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |Pv k a w| ≤ (∑ i ∈ Finset.range k, |a i|) * w ∧ |Pd k a w| ≤ ∑ i ∈ Finset.range k, |a i| * i := by
  constructor
  · unfold Pv
    calc |∑ i ∈ Finset.range k, a i * w ^ i| ≤ ∑ i ∈ Finset.range k, |a i * w ^ i| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * w := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_of_pos (pow_pos hw i)]
          rcases Nat.eq_zero_or_pos i with rfl | hi0
          · simp [ha0]
          · exact mul_le_mul_of_nonneg_left (by simpa using pow_le_pow_of_le_one hw.le hw1 (Nat.one_le_of_lt hi0)) (abs_nonneg _)
      _ = _ := by rw [Finset.sum_mul]
  · unfold Pd
    calc |∑ i ∈ Finset.range k, a i * ((i : ℝ) * w ^ (i - 1))| ≤ ∑ i ∈ Finset.range k, |a i * ((i : ℝ) * w ^ (i - 1))| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * i := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_mul, abs_of_nonneg (Nat.cast_nonneg i : (0 : ℝ) ≤ i), abs_of_pos (pow_pos hw _)]
          have : w ^ (i - 1) ≤ 1 := pow_le_one₀ hw.le hw1
          have h0 : 0 ≤ |a i| * i := by positivity
          nlinarith [mul_nonneg h0 (sub_nonneg.2 this)]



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



/-- The constant M₅ of `EPhi_abstract` and the constant L of `pow_bound`, as functions of the data, for the pole. -/
def M5 (Mres κ Mp Mp' c0 c1 N : ℝ) : ℝ :=
  Mres + (1 + κ * (1 + Mp) ^ 2) * c1 + 2 * |N| * c0 + 2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)


/-- The bound of `pole_one`. -/
def Bpole (n N : ℝ) (K : ℕ) (wd Tb Mp Mp' Mres RR : ℝ) : ℝ :=
      (1 + ((1 + (Mp + 2 * RR)) * (wd / 2) ^ (-((K : ℝ) + 1 / 4))) ^ 2) *
        Real.exp (2 * (((N + 2 * N * kap n N * (1 + (Mp + 2 * RR)) ^ 2 + kap n N * (Mp' + RR / 2 * (1 + 4 * |N|)) *
          (2 * (1 + (Mp + 2 * RR)) + 1 / 2)) / 2 + (2 * N * kap n N + kap n N * (Mp' + RR / 2 * (1 + 4 * |N|)) / 2) / 2 *
          (2 * Tb + 2 * (Mp + 2 * RR) ^ 2)) / ((n - 1) / (2 * (n + 1))) * (wd / 2) ^ ((n - 1) / (2 * (n + 1)))) +
          4 * (M5 Mres (kap n N) Mp Mp' (2 * RR) (RR / 2 * (1 + 4 * |N|)) N / 2) * (wd / 2) ^ (1 / 4 : ℝ))

set_option maxHeartbeats 1000000 in
theorem pole_one {n N : ℝ} {K : ℕ} {a x₁ wd Tb Mp Mp' Mres RR : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hK : 2 ≤ K)
    (hNK : N ≠ K) (hτ : |N - K| ≤ 1 / 4) (hNn : n / 2 < N) (hN1 : 1 < N)
    (hv : ValidCenter n N a x₁ χ) (hg : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y))
    (hwd : 0 < wd) (hwd1 : wd ≤ 1) (hwdb : wd ≤ yc n a x₁ - 1)
    (hT : ∀ w ∈ Ioc 0 wd, (1 - χ (1 + w)) ^ 2 ≤ Tb * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hMp : ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp) (hMp' : ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp')
    (hMres : ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres)
    (hR : |Rj n N (echoA n N) K| ≤ RR) (hMp0 : 0 ≤ Mp) (hRR : 0 ≤ RR) (hTb : 0 ≤ Tb) :
    (Cc n N + echoA n N K) ^ 2 ≤ Bpole n N K wd Tb Mp Mp' Mres RR := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  have hε1 : ε ≤ 1 := by rw [hε, div_le_one (by positivity)]; linarith
  have hκ0 : 0 ≤ kap n N := by
    unfold kap; rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hint : ∀ j : ℕ, N ≠ j := by
    intro j hj
    have h1 : |(j : ℝ) - K| ≤ 1 / 4 := by rw [← hj]; exact hτ
    have hjK : j = K := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with h | h
      · have : (j : ℝ) + 1 ≤ K := by exact_mod_cast h
        have := (abs_le.mp h1).1
        linarith
      · have : (K : ℝ) + 1 ≤ j := by exact_mod_cast h
        have := (abs_le.mp h1).2
        linarith
    apply hNK; rw [hj, hjK]
  have hv' := hv
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := hv
  have hcone : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y) :=
    fun y hy => ⟨(hc₁ y hy).1, (hc₁ y hy).2, hg y hy⟩
  set aK : ℝ := echoA n N K with haKdef
  set R : ℝ := Rj n N (echoA n N) K with hRdef
  have haK : 2 * (N - K) * aK = R := echoA_spec n N hK hNK
  have hτ0 : N - K ≠ 0 := sub_ne_zero.2 hNK
  set c0 : ℝ := 2 * RR with hc0def
  set c1 : ℝ := RR / 2 * (1 + 4 * |N|) with hc1def
  have hc0 : 0 ≤ c0 := by positivity
  have hc1 : 0 ≤ c1 := by positivity
  set Φ : ℝ → ℝ := fun w => Pv K (echoA n N) w + theta R N K w with hΦ
  set Φ' : ℝ → ℝ := fun w => Pd K (echoA n N) w + theta' R N K w with hΦ'
  have hΦd : ∀ w ∈ Ioo 0 wd, HasDerivAt Φ (Φ' w) w := fun w hw => (Pv_deriv K (echoA n N) w).add (theta_deriv R N K hw.1)
  set Eph : ℝ → ℝ := fun w => (w * (w + 2) + kap n N * (w + Φ w) ^ 2) * Φ' w - 2 * N * ((1 + w) * Φ w - w) with hEph
  have hfacts : ∀ w ∈ Ioc 0 wd, 1 ≤ w ^ (-(1 / 2 : ℝ)) ∧ w * (w ^ (-(1 / 2 : ℝ))) ^ 2 = 1 ∧ 0 < w ^ (K - 1) ∧
      w ^ (K - 1) ≤ w ∧ w ^ K = w * w ^ (K - 1) ∧ w ^ (K + 1) = w ^ 2 * w ^ (K - 1) ∧
      |theta R N K w| ≤ c0 * (w * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) ∧
      |theta' R N K w| ≤ c1 * w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) ∧ w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) ≤ 1 := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    set s : ℝ := w ^ (-(1 / 2 : ℝ)) with hsdef
    have hs1 : 1 ≤ s := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw0 hw1 (by norm_num)
    have hws : w * s ^ 2 = 1 := by
      rw [hsdef, ← Real.rpow_natCast, ← Real.rpow_mul hw0.le]
      norm_num
      rw [Real.rpow_neg_one]; field_simp
    have ha0' : 0 < w ^ (K - 1) := pow_pos hw0 _
    have haw : w ^ (K - 1) ≤ w := by
      have := pow_le_pow_of_le_one hw0.le hw1 (show 1 ≤ K - 1 by omega)
      simpa using this
    have hwK : w ^ K = w * w ^ (K - 1) := by rw [← pow_succ']; congr 1; omega
    have hwK1 : w ^ (K + 1) = w ^ 2 * w ^ (K - 1) := by
      rw [pow_succ, hwK]; ring
    have hτ' : |N - K| ≤ 1 / 4 := hτ
    have hθ := theta_bound (R := R) hNK hτ' hw0 hw1
    have hθ' := theta'_bound (R := R) (by omega : 1 ≤ K) hNK hτ' hw0 hw1
    have hθ1 : |theta R N K w| ≤ c0 * (w * w ^ (K - 1)) * s := by
      rw [← hwK]
      calc |theta R N K w| ≤ 2 * |R| * w ^ K * s := hθ
        _ ≤ c0 * w ^ K * s := by
            rw [hc0def]; gcongr
    have hθ1' : |theta' R N K w| ≤ c1 * w ^ (K - 1) * s := by
      calc |theta' R N K w| ≤ |R| / 2 * (1 + 4 * |N|) * w ^ (K - 1) * s := hθ'
        _ ≤ c1 * w ^ (K - 1) * s := by rw [hc1def]; gcongr
    have has : w ^ (K - 1) * s ≤ 1 := by
      have hs2 : s ≤ s ^ 2 := by nlinarith
      have h1 : w * s ≤ 1 := by
        calc w * s ≤ w * s ^ 2 := mul_le_mul_of_nonneg_left hs2 hw0.le
          _ = 1 := hws
      calc w ^ (K - 1) * s ≤ w * s := mul_le_mul_of_nonneg_right haw (by linarith)
        _ ≤ 1 := h1
    exact ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩
  have hM5 : ∀ w ∈ Ioc 0 wd, |Eph w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', -⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have hres := Epoly_resid (n := n) (N := N) hK hN1.ne' (fun i hi => by
        have : (i : ℝ) < K - 1 / 4 := by
          have : (i : ℝ) + 1 ≤ K := by exact_mod_cast hi
          linarith
        have := (abs_le.mp hτ).1
        intro h; linarith) (echoA n N) (echoA_zero n N) rfl hw0 hw1
    have hres' : |(w * (w + 2) + kap n N * (w + Pv K (echoA n N) w) ^ 2) * Pd K (echoA n N) w -
        2 * N * ((1 + w) * Pv K (echoA n N) w - w) - R * (w * w ^ (K - 1))| ≤ Mres * (w ^ 2 * w ^ (K - 1)) := by
      rw [← hwK, ← hwK1]
      refine hres.trans ?_
      exact mul_le_mul_of_nonneg_right hMres (pow_pos hw0 _).le
    have hres0 : R * (w * w ^ (K - 1)) + 2 * w * theta' R N K w - 2 * N * theta R N K w = 0 := by
      rw [← hwK]; exact theta_resonance (by omega) hNK hw0
    have := EPhi_abstract (w := w) (a := w ^ (K - 1)) (s := w ^ (-(1 / 2 : ℝ))) (κ := kap n N) (N := N) (R := R) (Mp := Mp) (Mp' := Mp')
      (Mres := Mres) (c0 := c0) (c1 := c1) (P := Pv K (echoA n N) w) (P' := Pd K (echoA n N) w)
      (θ := theta R N K w) (θ' := theta' R N K w)
      (Eres := (w * (w + 2) + kap n N * (w + Pv K (echoA n N) w) ^ 2) * Pd K (echoA n N) w -
        2 * N * ((1 + w) * Pv K (echoA n N) w - w))
      hw0 hw1 ha0' haw hs1 hws hκ0 (le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres) hMp0 hc0 hc1
      (hPv.trans (mul_le_mul_of_nonneg_right hMp hw0.le)) (hPd.trans hMp') hθ1 hθ1' rfl hres' hres0
    exact this
  have hκ0' : 0 ≤ 2 * N / n - 1 := hκ0
  obtain ⟨hΨd, hΨe, hΨpos⟩ := plane_from_cone (κ := 2 * N / n - 1) (N := N) (b := yc n a x₁) (w2 := wd) hκ0' hwdb hd₁ hcone
  set M0 : ℝ := Mp + 2 * RR with hM0def
  set M' : ℝ := Mp' + c1 with hM'def
  set S : ℝ := 2 * Tb + 2 * M0 ^ 2 with hSdef
  set Lbd : ℝ := (N + 2 * N * kap n N * (1 + M0) ^ 2 + kap n N * M' * (2 * (1 + M0) + 1 / 2)) / 2 +
    (2 * N * kap n N + kap n N * M' / 2) / 2 * S with hLbd
  have hM0 : 0 ≤ M0 := by positivity
  have hM' : 0 ≤ M' := by
    have : 0 ≤ Mp' := le_trans (Finset.sum_nonneg fun i _ => by positivity) hMp'
    positivity
  have hS : 0 ≤ S := by positivity
  have hΦb : ∀ w ∈ Ioc 0 wd, |Φ w| ≤ M0 * w := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have h1 : |theta R N K w| ≤ c0 * w := by
      refine hθ1.trans ?_
      have : w * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ))) ≤ w * 1 := mul_le_mul_of_nonneg_left has hw0.le
      calc c0 * (w * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) = c0 * (w * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)))) := by ring
        _ ≤ c0 * (w * 1) := mul_le_mul_of_nonneg_left this hc0
        _ = c0 * w := by ring
    calc |Φ w| ≤ |Pv K (echoA n N) w| + |theta R N K w| := abs_add_le _ _
      _ ≤ Mp * w + c0 * w := add_le_add (hPv.trans (mul_le_mul_of_nonneg_right hMp hw0.le)) h1
      _ = M0 * w := by rw [hM0def, hc0def]; ring
  have hΦ'b : ∀ w ∈ Ioc 0 wd, |Φ' w| ≤ M' := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have h1 : |theta' R N K w| ≤ c1 := by
      refine hθ1'.trans ?_
      calc c1 * w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) = c1 * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ))) := by ring
        _ ≤ c1 * 1 := mul_le_mul_of_nonneg_left has hc1
        _ = c1 := by ring
    calc |Φ' w| ≤ |Pd K (echoA n N) w| + |theta' R N K w| := abs_add_le _ _
      _ ≤ Mp' + c1 := add_le_add (hPd.trans hMp') h1
  have hHb : ∀ w ∈ Ioo 0 wd, |(2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + Φ w) + ((1 - χ (1 + w)) - Φ w)) * Φ' w) /
      (w * (w + 2) + (2 * N / n - 1) * ((w + Φ w) + ((1 - χ (1 + w)) - Φ w)) ^ 2) - N / w| ≤ Lbd * w ^ (ε - 1) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.le.trans hwd1
    have hwm : w ∈ Ioc 0 wd := ⟨hw0, hw.2.le⟩
    have hu0 : |w + Φ w| ≤ (1 + M0) * w := by
      calc |w + Φ w| ≤ |w| + |Φ w| := abs_add_le _ _
        _ ≤ w + M0 * w := by rw [abs_of_pos hw0]; linarith [hΦb w hwm]
        _ = (1 + M0) * w := by ring
    have hz2 : ((1 - χ (1 + w)) - Φ w) ^ 2 ≤ S * w ^ (1 + ε) := by
      have h1 := hT w hwm
      have h2 : Φ w ^ 2 ≤ M0 ^ 2 * w ^ 2 := by
        rw [← sq_abs]
        calc |Φ w| ^ 2 ≤ (M0 * w) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) (hΦb w hwm) 2
          _ = M0 ^ 2 * w ^ 2 := by ring
      have hrp : w ^ (1 + ε) = w * w ^ ε := by rw [Real.rpow_add hw0, Real.rpow_one]
      have hwε : w ≤ w ^ ε := by
        have := Real.rpow_le_rpow_of_exponent_ge hw0 hw1 hε1
        simpa using this
      have hw2' : w ^ 2 ≤ w ^ (1 + ε) := by
        rw [hrp]
        calc w ^ 2 = w * w := by ring
          _ ≤ w * w ^ ε := mul_le_mul_of_nonneg_left hwε hw0.le
      have hsq : ((1 - χ (1 + w)) - Φ w) ^ 2 ≤ 2 * (1 - χ (1 + w)) ^ 2 + 2 * Φ w ^ 2 := by
        have := sq_nonneg ((1 - χ (1 + w)) + Φ w)
        linarith [this]
      have hq : M0 ^ 2 * w ^ 2 ≤ M0 ^ 2 * w ^ (1 + ε) := mul_le_mul_of_nonneg_left hw2' (sq_nonneg _)
      rw [hSdef]
      linarith [hsq, h1, h2, hq]
    have := pow_bound (κ := 2 * N / n - 1) (N := N) (M0 := M0) (M' := M') (w := w) (u0 := w + Φ w)
      (z := (1 - χ (1 + w)) - Φ w) (ψ0' := Φ' w) (ε := ε) (S := S) hκ0' hN0 hw0 hw1 hε1 hM0 hM' hS hu0 hz2 (hΦ'b w hwm)
    exact this
  -- the equation for q = (ψ_c − Φ)/w^N
  set ψc : ℝ → ℝ := fun w => 1 - χ (1 + w) with hψc
  set q : ℝ → ℝ := fun w => (ψc w - Φ w) / w ^ N with hq
  set hfun : ℝ → ℝ := fun w => (2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + Φ w) + ((1 - χ (1 + w)) - Φ w)) * Φ' w) /
      (w * (w + 2) + (2 * N / n - 1) * ((w + Φ w) + ((1 - χ (1 + w)) - Φ w)) ^ 2) - N / w with hhfun
  set ffun : ℝ → ℝ := fun w => -Eph w / ((w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N) with hffun
  have hqd : ∀ w ∈ Ioo 0 wd, HasDerivAt q (hfun w * q w + ffun w) w := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hD1 : 0 < w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by positivity
    have := rderiv_forced (κ := 2 * N / n - 1) (N := N) (w := w) (E := Eph w) (ψ0 := Φ) (ψ0' := Φ') (ψ := ψc)
      (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hw0 (hΦd w hw) (by simp only [hEph, kap]; ring)
      (hΨd w hw) (hΨe w hw) hD1
    refine (this.congr_deriv ?_)
    simp only [hhfun, hffun, hq, hψc]
    ring
  have hfb : ∀ w ∈ Ioo 0 wd, |ffun w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ)) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hwm : w ∈ Ioc 0 wd := ⟨hw0, hw.2.le⟩
    have hw1 : w ≤ 1 := hw.2.le.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hwm
    have hE := hM5 w hwm
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    have hD : 2 * w ≤ w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by
      have := mul_nonneg hκ0' (sq_nonneg (w + ψc w)); nlinarith
    have hτ1 : w ^ N * w ^ (-(N - K)) = w ^ K := by
      rw [← Real.rpow_add hw0, show N + -(N - K) = (K : ℝ) by ring, Real.rpow_natCast]
    have hwτ : w ^ (-(N - K)) ≤ w ^ (-(1 / 4 : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_ge hw0 hw1 (by have := (abs_le.mp hτ).1; have := (abs_le.mp hτ).2; linarith)
    have hM50 : 0 ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N := by
      have : 0 ≤ Mres := le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres
      unfold M5; positivity
    have hDpos : 0 < (w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N := by
      have : 0 < w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by positivity
      positivity
    simp only [hffun]
    rw [abs_div, abs_neg, abs_of_pos hDpos, div_le_iff₀ hDpos]
    have hs0 : 0 < w ^ (-(1 / 2 : ℝ)) := Real.rpow_pos_of_pos hw0 _
    have hEq : M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) =
        M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(N - K)))) * w ^ (-(1 / 2 : ℝ)) := by
      rw [hτ1, hwK]; ring
    have hrpow : w ^ (-(3 / 4 : ℝ)) = w ^ (-(1 / 2 : ℝ)) * w ^ (-(1 / 4 : ℝ)) := by
      rw [← Real.rpow_add hw0]; norm_num
    calc |Eph w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) := hE
      _ = M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(N - K)))) * w ^ (-(1 / 2 : ℝ)) := hEq
      _ ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(1 / 4 : ℝ)))) * w ^ (-(1 / 2 : ℝ)) := by
          gcongr
      _ = (2 * w * w ^ N) * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ))) := by rw [hrpow]; ring
      _ ≤ ((w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N) *
            (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ))) := by
          have : 0 ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ)) := by positivity
          exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hD hA.le) this
      _ = _ := mul_comm _ _
  -- the bound for q at u = wd/2 and the forced bound
  set u : ℝ := wd / 2 with hu
  have hu0 : 0 < u := by positivity
  have hu1 : u ≤ 1 := by rw [hu]; linarith
  have huwd : u < wd := by rw [hu]; linarith
  have hqu : |q u| ≤ (1 + M0) * u ^ (-((K : ℝ) + 1 / 4)) := by
    have humem : u ∈ Ioc 0 wd := ⟨hu0, huwd.le⟩
    have hA : 0 < u ^ N := Real.rpow_pos_of_pos hu0 N
    have hψ1 : |ψc u| ≤ 1 := by
      have := hΨpos u ⟨hu0, huwd⟩
      have h2 : ψc u < 1 := by
        have := (hc₁ (1 + u) ⟨by linarith, by linarith⟩).1
        simp only [hψc]; linarith
      rw [abs_of_pos this]; exact h2.le
    have hΦu : |Φ u| ≤ M0 := by
      refine (hΦb u humem).trans ?_
      calc M0 * u ≤ M0 * 1 := mul_le_mul_of_nonneg_left hu1 hM0
        _ = M0 := mul_one _
    have hnum : |ψc u - Φ u| ≤ 1 + M0 := (abs_sub _ _).trans (by linarith)
    have hlow : u ^ ((K : ℝ) + 1 / 4) ≤ u ^ N :=
      Real.rpow_le_rpow_of_exponent_ge hu0 hu1 (by have := (abs_le.mp hτ).2; linarith)
    simp only [hq]
    rw [abs_div, abs_of_pos hA, Real.rpow_neg hu0.le, div_eq_mul_inv]
    refine mul_le_mul hnum ?_ (by positivity) (by linarith)
    exact inv_anti₀ (Real.rpow_pos_of_pos hu0 _) hlow
  have hforced := forced_bound (q := q) (h := hfun) (f := ffun) (v := wd) (L := Lbd)
    (M := M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) (ε := ε) hε0 (by rw [hLbd]; positivity)
    (by
      have : 0 ≤ Mres := le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres
      unfold M5; positivity)
    hqd (fun w hw => hHb w hw) hfb u ⟨hu0, huwd⟩
  have hqsq : ∀ w ∈ Ioo 0 u, q w ^ 2 ≤ (1 + ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2) *
      Real.exp (2 * (Lbd / ε * u ^ ε) + 4 * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) * u ^ (1 / 4 : ℝ)) := by
    intro w hw
    refine (hforced w hw).trans ?_
    have hqu2 : q u ^ 2 ≤ ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hqu 2
    exact mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
  -- the limit of q at 0⁺ is C + a_K
  have hCc : Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 (Cc n N)) := Cc_spec hn hNn hN1 hint a x₁ χ hv'
  obtain ⟨c, hc, hgap⟩ := exists_gap hN1 hint
  have hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j| := fun j _ => hgap j
  have hρ : 0 < slowRho n N c := slowRho_pos hc hN1
  set tl : ℝ → ℝ := fun w => (ev (ser (echoA n N)) w - Pv K (echoA n N) w - aK * w ^ K) / w ^ N with htl
  have htl0 : Tendsto tl (𝓝[>] 0) (𝓝 0) := by
    have hex : 0 < (K : ℝ) + 1 - N := by have := (abs_le.mp hτ).2; linarith
    have hlim : Tendsto (fun w : ℝ => (2 * slowB N / slowRho n N c ^ K) * w ^ ((K : ℝ) + 1 - N)) (𝓝[>] 0) (𝓝 0) := by
      have h := (Real.continuousAt_rpow_const 0 ((K : ℝ) + 1 - N) (Or.inr hex.le)).tendsto
      rw [Real.zero_rpow hex.ne'] at h
      have := (h.const_mul (2 * slowB N / slowRho n N c ^ K)).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
      simpa using this
    refine squeeze_zero_norm' ?_ hlim
    filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < slowRho n N c / 2 by positivity)] with w hw
    have hw0 : 0 < w := hw.1
    have hb := tail_bound (n := n) (k := K) hc hN1 hden hw0 hw.2.le
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    rw [Real.norm_eq_abs, htl]
    simp only
    rw [abs_div, abs_of_pos hA, div_le_iff₀ hA]
    refine hb.trans (le_of_eq ?_)
    rw [mul_assoc, ← Real.rpow_add hw0, show (K : ℝ) + 1 - N + N = ((K + 1 : ℕ) : ℝ) by push_cast; ring,
      Real.rpow_natCast]
  have hqlim : Tendsto q (𝓝[>] 0) (𝓝 (Cc n N + aK)) := by
    have := (hCc.add htl0).add_const aK
    rw [add_zero] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with w hw
    have hw0 : 0 < w := hw
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    have hθ : theta R N K w = aK * (w ^ K - w ^ N) := by
      unfold theta
      have : R / (2 * (N - K)) = aK := by rw [← haK]; field_simp
      rw [this]
    simp only [hq, htl, rr, hΦ, hψc, hθ]
    field_simp
    ring
  have hfin : (Cc n N + aK) ^ 2 ≤ (1 + ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2) *
      Real.exp (2 * (Lbd / ε * u ^ ε) + 4 * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) * u ^ (1 / 4 : ℝ)) := by
    refine le_of_tendsto ((hqlim.pow 2)) ?_
    filter_upwards [Ioo_mem_nhdsGT hu0] with w hw
    exact hqsq w hw
  unfold Bpole
  exact hfin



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



/-- **|C(N) + a_K(N)| is bounded near a whole K ≥ 2.** (a_K = R_K(N)/(2 (N − K)) is the coefficient of w^K of the slow series; the
reference curve P + a_K (w^K − w^N) is regular at N = K and the center's curve is within a bounded multiple of w^N of it.) -/
theorem pole_bound_at {n : ℝ} {K : ℕ} (hn : 1 < n) (hK : 2 ≤ K) (hKn : n / 2 < K) :
    ∃ M δ : ℝ, 0 < δ ∧ ∀ N : ℝ, N ≠ K → |N - K| < δ → |Cc n N + echoA n N K| ≤ M := by
  have hK2 : (2 : ℝ) ≤ K := by exact_mod_cast hK
  have hK0 : (0 : ℝ) < K := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  obtain ⟨hA0, h2A0, hNA0, -⟩ := aof_spec hn hKn
  obtain ⟨δc, x₁, hδc, hx₁, hst, hycont, hchicont⟩ := DSS.EchoFreeCont.center_start_unif hn hA0
  have haofc : ContinuousAt (aof n) (K : ℝ) := aof_cont hn hKn
  have hY : ContinuousAt (fun N => yc n (aof n N) x₁) (K : ℝ) := hycont.comp haofc
  have hY0 : 1 < yc n (aof n K) x₁ := by
    obtain ⟨-, -, hst'⟩ := hst (aof n K) (by simpa using hδc)
    obtain ⟨hxc, -⟩ := hst' x₁ ⟨hx₁, le_rfl⟩
    unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  set Ymin : ℝ := (1 + yc n (aof n K) x₁) / 2 with hYmin
  have hYminlt : Ymin < yc n (aof n K) x₁ := by rw [hYmin]; linarith
  have hYmin1 : 1 < Ymin := by rw [hYmin]; linarith
  obtain ⟨cMp, cMp', cMres, cR⟩ := pole_consts_cont (n := n) hK
  set Mp : ℝ := (∑ i ∈ Finset.range K, |echoA n K i|) + 1 with hMp
  set Mp' : ℝ := (∑ i ∈ Finset.range K, |echoA n K i| * i) + 1 with hMp'
  set Mres : ℝ := (∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n K (trunc' K (echoA n K)))|) + 1 with hMres
  set RR : ℝ := |Rj n K (echoA n K) K| + 1 with hRR
  have hMp0 : 0 ≤ Mp := by positivity
  have hRR0 : 0 ≤ RR := by positivity
  set κhi : ℝ := 2 * (2 * (K : ℝ)) / n - 1 with hκhi
  obtain ⟨wd0, hwd0, hwd01, hsm⟩ := exists_small (n := n) (N := (K : ℝ) / 2) (κ := κhi) hn (by positivity)
  set wd : ℝ := min wd0 (Ymin - 1) with hwd
  have hwd_pos : 0 < wd := lt_min hwd0 (by linarith)
  have hwd1 : wd ≤ 1 := (min_le_left _ _).trans hwd01
  have hwd_Y : wd ≤ Ymin - 1 := min_le_right _ _
  set Yc : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hYc
  set Tb : ℝ := max (2 / wd ^ ε) (Yc ^ 2) with hTb
  have hTb0 : 0 ≤ Tb := le_trans (by positivity) (le_max_left _ _)
  set Bbar : ℝ := Bpole n K K wd Tb Mp Mp' Mres RR + 1 with hBbar
  have hgood : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), n / 2 < N ∧ (K : ℝ) / 2 < N ∧ N < 2 * K ∧ |aof n N - aof n K| < δc ∧
      Ymin < yc n (aof n N) x₁ ∧ |N - K| < 1 / 4 ∧
      ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp ∧ ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp' ∧
      ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres ∧
      |Rj n N (echoA n N) K| ≤ RR ∧ Bpole n N K wd Tb Mp Mp' Mres RR ≤ Bbar := by
    have e1 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), n / 2 < N := lt_mem_nhds hKn
    have e2 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), (K : ℝ) / 2 < N := lt_mem_nhds (by linarith)
    have e3 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), N < 2 * K := gt_mem_nhds (by linarith)
    have e4 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |aof n N - aof n K| < δc :=
      (haofc.sub continuousAt_const).abs.eventually (gt_mem_nhds (by simpa using hδc))
    have e5 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), Ymin < yc n (aof n N) x₁ := hY.eventually (lt_mem_nhds hYminlt)
    have e6 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |N - K| < 1 / 4 :=
      ((continuousAt_id.sub continuousAt_const).abs).eventually (gt_mem_nhds (by simp))
    have e7 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp :=
      (cMp.eventually (gt_mem_nhds (by rw [hMp]; linarith))).mono fun N h => h.le
    have e8 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp' :=
      (cMp'.eventually (gt_mem_nhds (by rw [hMp']; linarith))).mono fun N h => h.le
    have e9 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres :=
      (cMres.eventually (gt_mem_nhds (by rw [hMres]; linarith))).mono fun N h => h.le
    have e10 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |Rj n N (echoA n N) K| ≤ RR :=
      ((cR.abs).eventually (gt_mem_nhds (by rw [hRR]; linarith))).mono fun N h => h.le
    have e11 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), Bpole n N K wd Tb Mp Mp' Mres RR ≤ Bbar :=
      ((Bpole_cont (n := n) (N₀ := (K : ℝ)) (K := K) (wd := wd) (Tb := Tb) (Mp := Mp) (Mp' := Mp') (Mres := Mres) (RR := RR)).eventually
        (gt_mem_nhds (by rw [hBbar]; linarith))).mono fun N h => h.le
    exact e1.and (e2.and (e3.and (e4.and (e5.and (e6.and (e7.and (e8.and (e9.and (e10.and e11)))))))))
  have hex : ∀ N : ℝ, (n / 2 < N ∧ |aof n N - aof n K| < δc) → ∃ χ : ℝ → ℝ,
      ValidCenter n N (aof n N) x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < gg y (χ y) := by
    intro N ⟨hNn, hNδ⟩
    obtain ⟨hapos, hρ, hst'⟩ := hst (aof n N) hNδ
    obtain ⟨-, h2a, -, -⟩ := aof_spec hn hNn
    exact valid_of_start hn hNn hapos h2a hx₁ hρ hst'
  choose! χ hχ using hex
  obtain ⟨δ', hδ', hall⟩ := Metric.eventually_nhds_iff.mp hgood
  refine ⟨Real.sqrt Bbar, δ', hδ', fun N hNK hNδ => ?_⟩
  have hNdist : dist N (K : ℝ) < δ' := by rw [Real.dist_eq]; exact hNδ
  obtain ⟨hNn, hNlo, hNhi, hNa, hNY, hN14, hs1, hs2, hs3, hs4, hs5⟩ := hall hNdist
  have hN1 : 1 < N := by linarith
  obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNa⟩
  have hv' := hv
  obtain ⟨-, -, -, -, -, -, hd, hc⟩ := hv
  have hT : ∀ w ∈ Ioc 0 wd, (1 - χ N (1 + w)) ^ 2 ≤ Tb * w ^ (1 + ε) := fun w hw =>
    decay_unif (n := n) (Nlo := (K : ℝ) / 2) (Nhi := 2 * K) (wd0 := wd0) (b := yc n (aof n N) x₁) hn
      hNlo.le hNhi.le hNn hsm hwd_pos (min_le_left _ _) hwd1 (by linarith) hd
      (fun y hy => ⟨(hc y hy).1, (hc y hy).2, hg y hy⟩) w hw
  have hone := pole_one (n := n) (N := N) (K := K) (a := aof n N) (x₁ := x₁) (wd := wd) (Tb := Tb) (Mp := Mp)
    (Mp' := Mp') (Mres := Mres) (RR := RR) (χ := χ N) hn hK hNK hN14.le hNn hN1 hv' hg hwd_pos hwd1 (by linarith) hT hs1 hs2 hs3 hs4 hMp0 hRR0 hTb0
  exact Real.abs_le_sqrt (hone.trans hs5)



/-- **The pole of the center's constant at a whole K ≥ 2.** C(N) (N − K) → −R_K/2 as N → K (N ≠ K), R_K = `Rk n K`. -/
theorem pole_limit {n : ℝ} (hn : 1 < n) (h4 : n < 4) {K : ℕ} (hK : 2 ≤ K) :
    Tendsto (fun N => Cc n N * (N - K)) (𝓝[≠] (K : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n K) / 2)) := by
  have hK2 : (2 : ℝ) ≤ K := by exact_mod_cast hK
  have hKn : n / 2 < K := by linarith
  obtain ⟨M, δ, hδ, hM⟩ := pole_bound_at hn hK hKn
  obtain ⟨-, -, -, cR⟩ := pole_consts_cont (n := n) hK
  have hR : Tendsto (fun N => Rj n N (echoA n N) K) (𝓝[≠] (K : ℝ)) (𝓝 (DSS.EchoFreeZero.Rk n K)) :=
    cR.tendsto.mono_left nhdsWithin_le_nhds
  have hsq : Tendsto (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
    have hlin : Tendsto (fun N : ℝ => |M| * |N - K|) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
      have h : ContinuousAt (fun N : ℝ => |M| * |N - K|) (K : ℝ) :=
        continuousAt_const.mul (continuousAt_id.sub continuousAt_const).abs
      have h0 : |M| * |(K : ℝ) - K| = 0 := by simp
      have := h.tendsto.mono_left (nhdsWithin_le_nhds (s := ({(K : ℝ)}ᶜ : Set ℝ)))
      rw [h0] at this
      exact this
    refine squeeze_zero_norm' ?_ hlin
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (Metric.ball_mem_nhds (K : ℝ) hδ)] with N hNK hNball
    have hNK' : N ≠ K := hNK
    have hb := hM N hNK' (by simpa [Metric.mem_ball, Real.dist_eq] using hNball)
    have haK : 2 * (N - K) * echoA n N K = Rj n N (echoA n N) K := echoA_spec n N hK hNK'
    have e : Cc n N * (N - K) + Rj n N (echoA n N) K / 2 = (N - K) * (Cc n N + echoA n N K) := by
      rw [← haK]; ring
    rw [Real.norm_eq_abs, e, abs_mul]
    calc |N - K| * |Cc n N + echoA n N K| ≤ |N - K| * M := mul_le_mul_of_nonneg_left hb (abs_nonneg _)
      _ ≤ |N - K| * |M| := mul_le_mul_of_nonneg_left (le_abs_self M) (abs_nonneg _)
      _ = |M| * |N - K| := mul_comm _ _
  have h2 := hsq.sub (hR.div_const 2)
  have h3 : (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2 - Rj n N (echoA n N) K / 2) =
      fun N => Cc n N * (N - K) := by funext N; ring
  have h4 : (0 : ℝ) - DSS.EchoFreeZero.Rk n K / 2 = -(DSS.EchoFreeZero.Rk n K) / 2 := by ring
  rw [h3, h4] at h2
  exact h2

/-- **`NormalFormData` for the center's constant** (row 57's hypothesis, now a theorem): for 1 < n < 4 and k₀ ≥ 2, C = `Cc n` is
continuous on every (k, k + 1) with k ≥ k₀, and near k it has step 3's form C(N) = ξ₀^(−N) η(N) − ρ(N) ξ₀^(k−N)/(2 (k − N)) with
ξ₀ = 1, η = 0, ρ(N) = 2 (N − k) C(N) (N ≠ k), ρ(k) = −R_k, continuous at k by `pole_limit`. -/
theorem normalFormData_Cc {n : ℝ} (hn : 1 < n) (h4 : n < 4) {k₀ : ℕ} (hk₀ : 2 ≤ k₀) :
    DSS.EchoFreeZero.NormalFormData n (Cc n) k₀ := by
  refine ⟨fun k hk => Cc_continuousOn_gap hn h4 (by omega), fun k hk => ?_⟩
  have hpole := pole_limit hn h4 (K := k) (by omega)
  refine ⟨1, 0, fun _ => 0, fun N => if N = k then -(DSS.EchoFreeZero.Rk n k) else 2 * (N - k) * Cc n N, one_pos, ?_, ?_,
    Filter.Eventually.of_forall fun _ => by simp, ?_⟩
  · rw [continuousAt_iff_punctured_nhds]
    have hq : (if (k : ℝ) = k then -(DSS.EchoFreeZero.Rk n k) else 2 * ((k : ℝ) - k) * Cc n k) =
        -(DSS.EchoFreeZero.Rk n k) := by simp
    rw [hq]
    have : Tendsto (fun N : ℝ => 2 * (N - k) * Cc n N) (𝓝[≠] (k : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n k))) := by
      have h := hpole.const_mul 2
      have e : (fun N : ℝ => 2 * (Cc n N * (N - k))) = fun N : ℝ => 2 * (N - k) * Cc n N := by funext N; ring
      have e2 : 2 * (-(DSS.EchoFreeZero.Rk n k) / 2) = -(DSS.EchoFreeZero.Rk n k) := by ring
      rw [e, e2] at h
      exact h
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with N hN
    have : N ≠ k := hN
    simp [this]
  · simp
  · filter_upwards [self_mem_nhdsWithin] with N hN
    have hNk : N ≠ k := hN
    have hτ : (k : ℝ) - N ≠ 0 := sub_ne_zero.2 (Ne.symm hNk)
    simp only [hNk, ↓reduceIte, Real.one_rpow, mul_zero, zero_sub, mul_one]
    field_simp
    ring

/-- **Theorem 1 (b) for the center's constant, no hypothesis left:** for every real n with 1 < n < 4 and k₀ > 1, k₀ > 2/(4 − n),
the constant C(N) = `Cc n N` of the center's curve at the node has a zero in every (k, k + 1), k ≥ k₀: infinitely many N,
strictly increasing and unbounded. -/
theorem echoFree_zeros_center {n : ℝ} {k₀ : ℕ} (h1 : 1 < n) (h4 : n < 4) (hk1 : 1 < k₀) (hk : 2 / (4 - n) < k₀) :
    ∃ N : ℕ → ℝ, StrictMono N ∧ Tendsto N atTop atTop ∧
      ∀ j : ℕ, Cc n (N j) = 0 ∧ ((k₀ + j : ℕ) : ℝ) < N j ∧ N j < ((k₀ + j : ℕ) : ℝ) + 1 :=
  DSS.EchoFreeZero.echoFree_zeros h1 h4 hk1 hk (normalFormData_Cc h1 h4 (by omega))



end

end DSS.EchoFreeUnif

set_option autoImplicit false

namespace DSS.EchoFreeUnif

open Set PowerSeries DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart DSS.EchoFreeNode DSS.EchoFreeDecay DSS.EchoFreeCone DSS.EchoFreeSigns DSS.EchoFreeAlgebra DSS.EchoFreeCapstone
open scoped PowerSeries Topology
open Filter

noncomputable section

theorem wrong_rate_lemma {r h : ℝ → ℝ} {v0 ε L R : ℝ} (hε : 0 < ε) (hL : 0 ≤ L) (hR : 0 ≤ R) (hv0 : 0 < v0)
    (hd : ∀ w ∈ Set.Ioo 0 v0, HasDerivAt r (r w * h w) w) (hh : ∀ w ∈ Set.Ioo 0 v0, |h w| ≤ L * w ^ (ε - 1))
    (hr : ∀ w ∈ Set.Ioo 0 v0, |r w| ≤ R) :
    ∃ C : ℝ, Tendsto r (𝓝[>] 0) (𝓝 C) ∧ ∀ w ∈ Set.Ioo 0 v0, |r w - C| ≤ L * R * w ^ ε := by
  set A : ℝ := L * R / ε with hA
  have hA0 : 0 ≤ A := by positivity
  have hWd : ∀ w ∈ Set.Ioo 0 v0, HasDerivAt (fun w : ℝ => A * w ^ ε) (L * R * w ^ (ε - 1)) w := by
    intro w hw
    have h2 := (Real.hasDerivAt_rpow_const (p := ε) (x := w) (Or.inl hw.1.ne')).const_mul A
    refine h2.congr_deriv ?_
    rw [hA]; field_simp
  have hpow : ∀ w ∈ Set.Ioo 0 v0, 0 ≤ L * R * w ^ (ε - 1) := fun w hw => by
    have := Real.rpow_nonneg hw.1.le (ε - 1); positivity
  have hbd : ∀ w ∈ Set.Ioo 0 v0, |r w * h w| ≤ L * R * w ^ (ε - 1) := by
    intro w hw
    rw [abs_mul]
    calc |r w| * |h w| ≤ R * (L * w ^ (ε - 1)) := mul_le_mul (hr w hw) (hh w hw) (abs_nonneg _) hR
      _ = L * R * w ^ (ε - 1) := by ring
  have hmono : MonotoneOn (fun w => r w + A * w ^ ε) (Set.Ioo 0 v0) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 v0)
      (fun w hw => ((hd w hw).add (hWd w hw)).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => ((hd w hw).add (hWd w hw)).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      have hdw : HasDerivAt (fun w => r w + A * w ^ ε) (r w * h w + L * R * w ^ (ε - 1)) w := (hd w hw).add (hWd w hw)
      rw [hdw.deriv]
      have := (abs_le.mp (hbd w hw)).1
      linarith
  have hanti : AntitoneOn (fun w => r w - A * w ^ ε) (Set.Ioo 0 v0) := by
    refine antitoneOn_of_deriv_nonpos (convex_Ioo 0 v0)
      (fun w hw => ((hd w hw).sub (hWd w hw)).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => ((hd w hw).sub (hWd w hw)).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      have hdw : HasDerivAt (fun w => r w - A * w ^ ε) (r w * h w - L * R * w ^ (ε - 1)) w := (hd w hw).sub (hWd w hw)
      rw [hdw.deriv]
      have := (abs_le.mp (hbd w hw)).2
      linarith
  have hbdd : BddBelow ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0) := by
    refine ⟨-R, ?_⟩
    rintro _ ⟨w, hw, rfl⟩
    have := (abs_le.mp (hr w hw)).1
    have : 0 ≤ A * w ^ ε := by have := Real.rpow_nonneg hw.1.le ε; positivity
    simp only; linarith
  have hlim := hmono.tendsto_nhdsWithin_Ioo_right (Set.nonempty_Ioo.mpr hv0) hbdd
  have hlin : Tendsto (fun w : ℝ => A * w ^ ε) (𝓝[>] 0) (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 ε (Or.inr hε.le)).tendsto
    rw [Real.zero_rpow hε.ne'] at h
    have := (h.const_mul A).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
    simpa using this
  have hrlim : Tendsto r (𝓝[>] 0) (𝓝 (sInf ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0))) := by
    have := hlim.sub hlin
    rw [sub_zero] at this
    refine this.congr' ?_
    filter_upwards with w
    simp
  refine ⟨_, hrlim, fun w hw => ?_⟩
  set C := sInf ((fun w => r w + A * w ^ ε) '' Set.Ioo 0 v0) with hC
  have e1 : ∀ᶠ w' in 𝓝[>] (0 : ℝ), r w' + A * w' ^ ε ≤ r w + A * w ^ ε ∧ r w - A * w ^ ε ≤ r w' - A * w' ^ ε := by
    filter_upwards [Ioo_mem_nhdsGT hw.1] with w' hw'
    have hw'' : w' ∈ Set.Ioo 0 v0 := ⟨hw'.1, hw'.2.trans hw.2⟩
    exact ⟨hmono hw'' hw hw'.2.le, hanti hw'' hw hw'.2.le⟩
  have hup : Tendsto (fun w' => r w + A * w ^ ε - A * w' ^ ε) (𝓝[>] 0) (𝓝 (r w + A * w ^ ε - 0)) := tendsto_const_nhds.sub hlin
  have hlo : Tendsto (fun w' => r w - A * w ^ ε + A * w' ^ ε) (𝓝[>] 0) (𝓝 (r w - A * w ^ ε + 0)) := tendsto_const_nhds.add hlin
  have c1 : C ≤ r w + A * w ^ ε - 0 :=
    le_of_tendsto_of_tendsto hrlim hup (e1.mono fun w' h => by linarith [h.1])
  have c2 : r w - A * w ^ ε + 0 ≤ C :=
    le_of_tendsto_of_tendsto hlo hrlim (e1.mono fun w' h => by linarith [h.2])
  rw [abs_le]
  constructor <;> linarith

theorem wrong_s_decay_explicit {n N κ w1 : ℝ} {ψ ψ' : ℝ → ℝ} (hn : 1 < n) (hN : 0 < N) (hκ : κ = 2 * N / n - 1) (hκ0 : 0 ≤ κ)
    (hw11 : w1 ≤ 1)
    (hs : ∀ w ∈ Ioc 0 w1, (1 + (n - 1) / (2 * (n + 1))) * ((1 + κ) * w + 2 * κ * Real.sqrt (2 * w)) ≤
      2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)))
    (hd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt ψ (ψ' w) (Ioc 0 w1) w)
    (hode : ∀ w ∈ Ioc 0 w1, (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hpos : ∀ w ∈ Ioc 0 w1, 0 < ψ w) (hg : ∀ w ∈ Ioc 0 w1, ψ w ^ 2 < 2 * w) :
    ∀ w ∈ Ioc 0 w1, ψ w ^ 2 ≤ max (ψ w1 ^ 2 / w1 ^ (2 + (n - 1) / (2 * (n + 1)))) ((4 * n * (n + 1) / ((2 * n + 1) * (n - 1))) ^ 2) *
      w ^ (1 + (n - 1) / (2 * (n + 1))) := by
  have hn0 : 0 < n := by linarith
  have hn1 : 0 < n - 1 := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; positivity
  have hε1 : ε < 1 := by rw [hε, div_lt_one (by positivity)]; linarith
  set Y : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hY
  have hY0 : 0 < Y := by rw [hY]; positivity
  set f : ℝ → ℝ := fun w => ψ w ^ 2 / w ^ (1 + ε) with hf
  set f' : ℝ → ℝ := fun w =>
    (2 * ψ w * ψ' w * w ^ (1 + ε) - ψ w ^ 2 * ((1 + ε) * w ^ ε)) / (w ^ (1 + ε)) ^ 2 with hf'
  have hfd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt f (f' w) (Ioc 0 w1) w := by
    intro w hw
    have hwp : 0 < w := hw.1
    have h1 := ((hd w hw).pow 2)
    have h2 := (Real.hasDerivAt_rpow_const (p := 1 + ε) (x := w) (Or.inl hwp.ne')).hasDerivWithinAt (s := Ioc 0 w1)
    have hA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hwp _
    have h3 := h1.div h2 hA.ne'
    refine h3.congr_deriv ?_
    have : w ^ (1 + ε - 1) = w ^ ε := by congr 1; ring
    simp only [hf', this, Pi.pow_apply]
    push_cast
    ring
  set T0 : ℝ := max (f w1) (Y ^ 2) with hT0
  have h1 : f w1 ≤ T0 := le_max_left _ _
  have hmain : ∀ w ∈ Ioc 0 w1, f w ≤ T0 := by
    refine barrier_down hfd h1 ?_
    intro w hw hlt
    have hwp : 0 < w := hw.1
    have hwA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hwp _
    have hψp := hpos w hw
    -- ψ > Y w
    have hrp : w ^ (1 + ε) = w * w ^ ε := by rw [Real.rpow_add hwp, Real.rpow_one]
    have hwε : w ≤ w ^ ε := by
      have := Real.rpow_le_rpow_of_exponent_ge hwp (hw.2.trans hw11) hε1.le
      simpa using this
    have hlt2 : Y ^ 2 < f w := lt_of_le_of_lt (le_max_right _ _) hlt
    have hlt3 : Y ^ 2 * w ^ (1 + ε) < ψ w ^ 2 := by
      simp only [hf] at hlt2
      rwa [lt_div_iff₀ hwA] at hlt2
    have hψY : Y * w < ψ w := by
      by_contra hcon
      push Not at hcon
      have hsq : ψ w ^ 2 ≤ Y ^ 2 * w ^ 2 := by nlinarith
      have : Y ^ 2 * w ^ 2 ≤ Y ^ 2 * w ^ (1 + ε) := by
        rw [hrp]
        have : w ^ 2 ≤ w * w ^ ε := by nlinarith
        exact mul_le_mul_of_nonneg_left this (sq_nonneg _)
      linarith
    -- the small condition
    have hψs : ψ w < Real.sqrt (2 * w) := by
      rw [Real.lt_sqrt hψp.le]; exact hg w hw
    have hsm : (1 + ε) * ((1 + κ) * w + 2 * κ * ψ w) ≤ 2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)) := by
      have h1 := hs w hw
      have h2 : 2 * κ * ψ w ≤ 2 * κ * Real.sqrt (2 * w) :=
        mul_le_mul_of_nonneg_left hψs.le (by positivity)
      have h3 : 0 < 1 + ε := by linarith
      nlinarith
    have hineq := decay_ineq hn hN hκ hκ0 hε hY hwp hψY (hg w hw) hsm
    have hD : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2 := by positivity
    have hode' := hode w hw
    have h4 : (1 + ε) * ψ w ≤ 2 * w * ψ' w := by
      have : (1 + ε) * ψ w * (w * (w + 2) + κ * (w + ψ w) ^ 2) ≤
          2 * w * ψ' w * (w * (w + 2) + κ * (w + ψ w) ^ 2) := by
        have := hineq
        nlinarith
      exact le_of_mul_le_mul_right this hD
    simp only [hf']
    apply div_nonneg _ (by positivity)
    have e : 2 * ψ w * ψ' w * w ^ (1 + ε) - ψ w ^ 2 * ((1 + ε) * w ^ ε) =
        ψ w * w ^ ε * (2 * w * ψ' w - (1 + ε) * ψ w) := by rw [hrp]; ring
    rw [e]
    have : 0 ≤ 2 * w * ψ' w - (1 + ε) * ψ w := by linarith
    positivity
  intro w hw
  have hwA : 0 < w ^ (1 + ε) := Real.rpow_pos_of_pos hw.1 _
  have := hmain w hw
  simp only [hf] at this
  rw [div_le_iff₀ hwA] at this
  exact this

theorem wrong_rderiv {κ N w : ℝ} {ψ0 ψ0' ψ ψ' : ℝ → ℝ} (hwp : 0 < w) (h0 : HasDerivAt ψ0 (ψ0' w) w)
    (e0 : (w * (w + 2) + κ * (w + ψ0 w) ^ 2) * ψ0' w = 2 * N * ((1 + w) * ψ0 w - w))
    (h1 : HasDerivAt ψ (ψ' w) w)
    (e1 : (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hD1 : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2) :
    HasDerivAt (fun w => (ψ w - ψ0 w) / w ^ N)
      (((ψ w - ψ0 w) / w ^ N) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / (2 * w))) w := by
  have hz' := h1.sub h0
  have hp := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hwp.ne')
  have hA : 0 < w ^ N := Real.rpow_pos_of_pos hwp N
  have hq := hz'.div hp hA.ne'
  refine hq.congr_deriv ?_
  have key : (w * (w + 2) + κ * (w + ψ w) ^ 2) * (ψ' w - ψ0' w) =
      (ψ w - ψ0 w) * (2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) := by
    linear_combination e1 - e0
  have hsum : (w + ψ0 w) + (ψ w - ψ0 w) = w + ψ w := by ring
  have hzp : ψ' w - ψ0' w = (ψ w - ψ0 w) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
      (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2)) := by
    rw [hsum, mul_div_assoc', eq_div_iff hD1.ne']
    linarith [key]
  have hpow : w ^ (N - 1) = w ^ N / w := Real.rpow_sub_one hwp.ne' N
  simp only [Pi.sub_apply]
  rw [hpow, show (ψ' w - ψ0' w) = _ from hzp]
  field_simp

theorem wrong_H_bound_explicit {n N T wa c w2 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hc : 0 < c)
    (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hT : ∀ w ∈ Ioc 0 wa, (1 - χ (1 + w)) ^ 2 ≤ T * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hw2 : 0 < w2) (hw2a : w2 ≤ wa) (hw2ρ : w2 ≤ slowRho n N c / 2) (hw21 : w2 ≤ 1) :
    ∀ w ∈ Set.Ioo 0 w2, |(2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + ev (ser (echoA n N)) w) +
        (1 - χ (1 + w) - ev (ser (echoA n N)) w)) * ev (d⁄dX (ser (echoA n N))) w) /
        (w * (w + 2) + (2 * N / n - 1) * ((w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) ^ 2) -
          N / w| ≤ Lf n N T * w ^ ((n - 1) / (2 * (n + 1))) := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκ' : kap n N = 2 * N / n - 1 := rfl
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hε1 : (n - 1) / (2 * (n + 1)) ≤ 1 := by
    rw [div_le_one (by positivity)]; linarith
  have hB0 : 0 < slowB N := slowB_pos hN1
  have hcurve0 := fun w (hw : w ∈ Set.Ioo 0 w2) => slow_curve (n := n) hc hN1 hden
    (by rw [abs_of_pos hw.1]; linarith [hw.2] : |w| < slowRho n N c)
  have hb0 : ∀ w ∈ Set.Ioo 0 w2, |ev (ser (echoA n N)) w| ≤ 2 * slowB N * w := fun w hw =>
    slow_ev_bound hc hN1 hden hw.1 (hw.2.le.trans hw2ρ)
  have hzz : ∀ w ∈ Set.Ioo 0 w2, (1 - χ (1 + w) - ev (ser (echoA n N)) w) ^ 2 ≤
      (2 * |T| + 2 * (2 * slowB N) ^ 2) * w ^ (1 + (n - 1) / (2 * (n + 1))) := by
    intro w hw
    have hwp : 0 < w := hw.1
    have h1 := hT w ⟨hw.1, hw.2.le.trans hw2a⟩
    have h2 := hb0 w hw
    have hrp : w ^ (1 + (n - 1) / (2 * (n + 1))) = w * w ^ ((n - 1) / (2 * (n + 1))) := by
      rw [Real.rpow_add hwp, Real.rpow_one]
    have hwε : w ≤ w ^ ((n - 1) / (2 * (n + 1))) := by
      have := Real.rpow_le_rpow_of_exponent_ge hwp (hw.2.le.trans hw21) hε1
      simpa using this
    have hw2' : w ^ 2 ≤ w ^ (1 + (n - 1) / (2 * (n + 1))) := by rw [hrp]; nlinarith
    have hp0 : (ev (ser (echoA n N)) w) ^ 2 ≤ (2 * slowB N) ^ 2 * w ^ 2 := by
      rw [← sq_abs]
      calc |ev (ser (echoA n N)) w| ^ 2 ≤ (2 * slowB N * w) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h2 2
        _ = (2 * slowB N) ^ 2 * w ^ 2 := by ring
    have hTle : T * w ^ (1 + (n - 1) / (2 * (n + 1))) ≤ |T| * w ^ (1 + (n - 1) / (2 * (n + 1))) :=
      mul_le_mul_of_nonneg_right (le_abs_self T) (Real.rpow_nonneg hwp.le _)
    have hsq : (1 - χ (1 + w) - ev (ser (echoA n N)) w) ^ 2 ≤
        2 * (1 - χ (1 + w)) ^ 2 + 2 * (ev (ser (echoA n N)) w) ^ 2 := by
      nlinarith [sq_nonneg (1 - χ (1 + w) + ev (ser (echoA n N)) w)]
    have hq : (2 * slowB N) ^ 2 * w ^ 2 ≤ (2 * slowB N) ^ 2 * w ^ (1 + (n - 1) / (2 * (n + 1))) :=
      mul_le_mul_of_nonneg_left hw2' (sq_nonneg _)
    nlinarith
  intro w hw
  have hwp : 0 < w := hw.1
  have hu0 : |w + ev (ser (echoA n N)) w| ≤ (1 + 2 * slowB N) * w := by
    calc |w + ev (ser (echoA n N)) w| ≤ |w| + |ev (ser (echoA n N)) w| := abs_add_le _ _
      _ ≤ w + 2 * slowB N * w := by rw [abs_of_pos hwp]; linarith [hb0 w hw]
      _ = (1 + 2 * slowB N) * w := by ring
  have he0 : (w * (w + 2) + (2 * N / n - 1) * (w + ev (ser (echoA n N)) w) ^ 2) *
      ev (d⁄dX (ser (echoA n N))) w = 2 * N * ((1 + w) * ev (ser (echoA n N)) w - w) := by
    have := (hcurve0 w hw).2; rwa [hκ'] at this
  have hp : |ev (d⁄dX (ser (echoA n N))) w| ≤ N * (2 * (2 * slowB N) + 1) := by
    have := deriv_bound hκ0 hwp (hb0 w hw) he0 hN0
    refine this.trans ?_
    have hw1' : w ≤ 1 := hw.2.le.trans hw21
    gcongr
    nlinarith
  exact pow_bound hκ0 hN0 hwp (hw.2.le.trans hw21) hε1 (by positivity) (by positivity) (by positivity) hu0
    (hzz w hw) hp

theorem wrong_dev_explicit {n N b T wa c w2 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hc : 0 < c)
    (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hode : ∀ y ∈ Ioc 1 b, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 b) y)
    (hcone : ∀ y ∈ Ioc 1 b, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y))
    (hT : ∀ w ∈ Ioc 0 wa, (1 - χ (1 + w)) ^ 2 ≤ T * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hw2 : 0 < w2) (hw2a : w2 ≤ wa) (hw2b : w2 ≤ b - 1) (hw2ρ : w2 ≤ slowRho n N c / 2) (hw21 : w2 ≤ 1) :
    ∃ C : ℝ, Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 C) ∧ ∀ v ∈ Set.Ioo 0 w2, ∀ w ∈ Set.Ioo 0 v,
      |rr n N χ w - C| ≤ Lf n N T / ((n - 1) / (2 * (n + 1))) *
        (|rr n N χ v| * Real.exp (Lf n N T / ((n - 1) / (2 * (n + 1))) * v ^ ((n - 1) / (2 * (n + 1))))) *
        w ^ (((n - 1) / (2 * (n + 1))) / 2) := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hκ' : kap n N = 2 * N / n - 1 := rfl
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hε1 : (n - 1) / (2 * (n + 1)) ≤ 1 := by
    rw [div_le_one (by positivity)]; linarith
  have hB0 : 0 < slowB N := slowB_pos hN1
  obtain ⟨hΨd, hΨe, hΨpos⟩ := plane_from_cone (κ := 2 * N / n - 1) (N := N) hκ0 hw2b hode hcone
  have hcurve0 := fun w (hw : w ∈ Set.Ioo 0 w2) => slow_curve (n := n) hc hN1 hden
    (by rw [abs_of_pos hw.1]; linarith [hw.2] : |w| < slowRho n N c)
  have hbd := H_bound_explicit (n := n) (N := N) (T := T) (wa := wa) (c := c) (w2 := w2) (χ := χ) hn hN hN1 hc hden hT hw2 hw2a hw2ρ hw21
  have hC := deviation_pow (κ := 2 * N / n - 1) (N := N) (w1 := w2) (ε := (n - 1) / (2 * (n + 1)))
    (L := Lf n N T)
    (ψ0 := ev (ser (echoA n N))) (ψ0' := fun w => ev (d⁄dX (ser (echoA n N))) w)
    (ψ := fun w => 1 - χ (1 + w)) (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hN1 hε0
    (by unfold Lf; positivity) hw2
    (fun w hw => (hcurve0 w hw).1) (fun w hw => by have := (hcurve0 w hw).2; rwa [hκ'] at this)
    hΨd hΨe (fun w hw => by have := hw.1; positivity) hbd
  obtain ⟨hC1, C, hC2⟩ := hC
  have hD : ∀ w ∈ Set.Ioo 0 w2, 0 < w * (w + 2) + (2 * N / n - 1) * (w + (1 - χ (1 + w))) ^ 2 := fun w hw => by
    have := hw.1; positivity
  have hrd : ∀ w ∈ Set.Ioo 0 w2, HasDerivAt (rr n N χ) (rr n N χ w *
      ((2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) *
        ev (d⁄dX (ser (echoA n N))) w) /
        (w * (w + 2) + (2 * N / n - 1) * ((w + ev (ser (echoA n N)) w) + (1 - χ (1 + w) - ev (ser (echoA n N)) w)) ^ 2) - N / w)) w := by
    intro w hw
    have := rderiv (κ := 2 * N / n - 1) (N := N) (ψ0 := ev (ser (echoA n N))) (ψ0' := fun w => ev (d⁄dX (ser (echoA n N))) w)
      (ψ := fun w => 1 - χ (1 + w)) (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hw.1
      (hcurve0 w hw).1 (by have := (hcurve0 w hw).2; rwa [hκ'] at this) (hΨd w hw) (hΨe w hw) (hD w hw)
    exact this
  refine ⟨C, hC2, fun v hv w hw => ?_⟩
  set Λ : ℝ := Lf n N T / ((n - 1) / (2 * (n + 1))) with hΛ
  have hL0 : 0 ≤ Lf n N T := by unfold Lf; positivity
  have hΛ0 : 0 ≤ Λ := by rw [hΛ]; positivity
  set R : ℝ := |rr n N χ v| * Real.exp (Λ * v ^ ((n - 1) / (2 * (n + 1)))) with hR
  have hR0 : 0 ≤ R := by positivity
  have hvw : ∀ w' ∈ Set.Ioo 0 v, |rr n N χ w'| ≤ R := by
    intro w' hw'
    have h2 := (hC1 v hv w' hw').2
    have hwε : 0 ≤ w' ^ ((n - 1) / (2 * (n + 1))) := Real.rpow_nonneg hw'.1.le _
    have hex : Real.exp (2 * (Λ * (v ^ ((n - 1) / (2 * (n + 1))) - w' ^ ((n - 1) / (2 * (n + 1)))))) ≤
        Real.exp (2 * (Λ * v ^ ((n - 1) / (2 * (n + 1))))) := by
      apply Real.exp_le_exp.mpr
      have : 0 ≤ Λ * w' ^ ((n - 1) / (2 * (n + 1))) := by positivity
      nlinarith
    have h3 : rr n N χ w' ^ 2 ≤ R ^ 2 := by
      calc rr n N χ w' ^ 2 ≤ rr n N χ v ^ 2 * Real.exp (2 * (Λ * (v ^ ((n - 1) / (2 * (n + 1))) - w' ^ ((n - 1) / (2 * (n + 1)))))) := by
            simpa [rr, div_pow] using h2
        _ ≤ rr n N χ v ^ 2 * Real.exp (2 * (Λ * v ^ ((n - 1) / (2 * (n + 1))))) :=
            mul_le_mul_of_nonneg_left hex (sq_nonneg _)
        _ = R ^ 2 := by rw [hR, mul_pow, sq_abs, ← Real.exp_nat_mul]; push_cast; ring_nf
    exact abs_le_of_sq_le_sq' h3 hR0 |> fun h => abs_le.mpr h
  have hvsub : ∀ w' ∈ Set.Ioo 0 v, w' ∈ Set.Ioo 0 w2 := fun w' hw' => ⟨hw'.1, hw'.2.trans hv.2⟩
  obtain ⟨C', hC'1, hC'2⟩ := rate_lemma (r := rr n N χ)
    (h := fun w' => (2 * N * (1 + w') - (2 * N / n - 1) * (2 * (w' + ev (ser (echoA n N)) w') + (1 - χ (1 + w') - ev (ser (echoA n N)) w')) *
        ev (d⁄dX (ser (echoA n N))) w') /
        (w' * (w' + 2) + (2 * N / n - 1) * ((w' + ev (ser (echoA n N)) w') + (1 - χ (1 + w') - ev (ser (echoA n N)) w')) ^ 2) - N / w')
    (v0 := v) (ε := (n - 1) / (2 * (n + 1))) (L := Lf n N T) (R := R) hε0 hL0 hR0 hv.1
    (fun w' hw' => hrd w' (hvsub w' hw')) (fun w' hw' => hbd w' (hvsub w' hw')) hvw
  have hCC : C' = C := tendsto_nhds_unique hC'1 hC2
  rw [← hCC]
  refine (hC'2 w hw).trans (le_of_eq ?_)
  rw [hΛ]; ring

theorem wrong_cone_s_decay_explicit {n N b w1 : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : 0 < N) (hκ0 : 0 ≤ 2 * N / n - 1)
    (hw1 : 0 < w1) (hw11 : w1 ≤ 1) (hw1b : w1 ≤ b)
    (hs : ∀ w ∈ Ioc 0 w1, (1 + (n - 1) / (2 * (n + 1))) * ((1 + (2 * N / n - 1)) * w + 2 * (2 * N / n - 1) * Real.sqrt (2 * w)) ≤
      2 * N * (2 * n + 1) * (n - 1) / (2 * n * (n + 1)))
    (hf : ∀ y ∈ Ioc 1 b, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 b) y)
    (hcone : ∀ y ∈ Ioc 1 b, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) :
    ∀ w ∈ Ioc 0 w1, (1 - χ (1 + w)) ^ 2 ≤
      max (2 / w1 ^ ((n - 1) / (2 * (n + 1)))) ((4 * n * (n + 1) / ((2 * n + 1) * (n - 1))) ^ 2) *
        w ^ (1 + (n - 1) / (2 * (n + 1))) := by
  have hn0 : 0 < n := by linarith
  set κ : ℝ := 2 * N / n - 1 with hκdef
  have hmem : ∀ w ∈ Ioc 0 w1, 1 + w ∈ Ioc 1 b := fun w hw =>
    ⟨by linarith [hw.1], by linarith [hw.2]⟩
  set ψ : ℝ → ℝ := fun w => 1 - χ (1 + w) with hψ
  set ψ' : ℝ → ℝ := fun w => -fld κ N (1 + w) (χ (1 + w)) with hψ'
  have hd : ∀ w ∈ Ioc 0 w1, HasDerivWithinAt ψ (ψ' w) (Ioc 0 w1) w := by
    intro w hw
    have h1 : HasDerivWithinAt (fun w : ℝ => 1 + w) 1 (Ioc 0 w1) w := (hasDerivWithinAt_id w _).const_add 1
    have hmaps : MapsTo (fun w : ℝ => 1 + w) (Ioc 0 w1) (Ioc 1 b) := fun w hw => hmem w hw
    have h2 := (hf (1 + w) (hmem w hw)).scomp w h1 hmaps
    have h3 := h2.const_sub 1
    refine h3.congr_deriv ?_
    simp [hψ']
  have hode : ∀ w ∈ Ioc 0 w1, (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w) := by
    intro w hw
    have hwp : 0 < w := hw.1
    have hD : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2 := by positivity
    have e := fld_eq κ N w (ψ w)
    have hχ : 1 - ψ w = χ (1 + w) := by simp [hψ]
    rw [hχ] at e
    have : ψ' w = planeField κ N w (ψ w) := by
      simp only [hψ']; rw [e]; ring
    rw [this]
    unfold planeField
    field_simp
  have hpos : ∀ w ∈ Ioc 0 w1, 0 < ψ w := by
    intro w hw
    obtain ⟨h0, h1, -⟩ := hcone (1 + w) (hmem w hw)
    have hwp : 0 < w := hw.1
    simp only [hψ]
    nlinarith
  have hg : ∀ w ∈ Ioc 0 w1, ψ w ^ 2 < 2 * w := by
    intro w hw
    obtain ⟨h0, h1, h2⟩ := hcone (1 + w) (hmem w hw)
    have hwp : 0 < w := hw.1
    have hχ1 : χ (1 + w) < 1 := by nlinarith
    unfold gg at h2
    simp only [hψ]
    nlinarith
  have hmain := s_decay_explicit (n := n) (N := N) (κ := κ) (w1 := w1) hn hN hκdef hκ0 hw11 hs hd hode hpos hg
  intro w hw
  refine (hmain w hw).trans ?_
  have hε0 : 0 < (n - 1) / (2 * (n + 1)) := by
    have : 0 < n - 1 := by linarith
    positivity
  have hwA : 0 < w ^ (1 + (n - 1) / (2 * (n + 1))) := Real.rpow_pos_of_pos hw.1 _
  refine mul_le_mul_of_nonneg_right (max_le_max ?_ le_rfl) hwA.le
  have h1w : ψ w1 ^ 2 < 2 * w1 := hg w1 ⟨hw1, le_rfl⟩
  have hw1A : 0 < w1 ^ (1 + (n - 1) / (2 * (n + 1))) := Real.rpow_pos_of_pos hw1 _
  rw [div_le_div_iff₀ hw1A (Real.rpow_pos_of_pos hw1 _)]
  have : w1 ^ (1 + (n - 1) / (2 * (n + 1))) = w1 * w1 ^ ((n - 1) / (2 * (n + 1))) := by
    rw [Real.rpow_add hw1, Real.rpow_one]
  rw [this]
  nlinarith [Real.rpow_pos_of_pos hw1 ((n - 1) / (2 * (n + 1)))]

theorem wrong_plane_sol {n N y₁ χ₁ : ℝ} (hn : 1 < n) (hN : 0 < N) (hy : 1 < y₁) (h0 : 0 < χ₁) (h1 : y₁ * χ₁ < 1)
    (hg : 0 < gg y₁ χ₁) :
    ∃ χ : ℝ → ℝ, χ y₁ = χ₁ ∧
      (∀ y ∈ Ioc 1 y₁, HasDerivWithinAt χ (fld (2 * N / n - 1) N y (χ y)) (Ioc 1 y₁) y) ∧
      (∀ y ∈ Ioc 1 y₁, 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y)) := by
  have hN0 : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ (by linarith)]; linarith
  have hκN : 1 + (2 * N / n - 1) < 2 * N := by
    have : 2 * N / n < 2 * N := by
      rw [div_lt_iff₀ (by linarith)]; nlinarith
    linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := cone_exists_Ioc (κ := 2 * N / n - 1) (N := N) hκ0 hN0 hy h0 h1
  have hg0 : 0 < gg y₁ (χ y₁) := by rw [hχb]; exact hg
  have hS4 := S4_invariant_Ioc hκ0 hκN hode hcone hg0
  exact ⟨χ, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2, hS4 y hy⟩⟩

theorem wrong_valid_of_start {n N a x₁ : ℝ} (hn : 1 < n) (hN : n / 2 < N) (ha : 0 < a) (h2a : 2 * a ^ 2 = 1 - n / (2 * N))
    (hx₁ : 0 < x₁) (hρ : x₁ < rho0 n a)
    (hst : ∀ x ∈ Ioc 0 x₁, x < ev (cS n a) x ∧ 0 < chic n a x ∧ yc n a x * chic n a x < 1 ∧
      0 < gg (yc n a x) (chic n a x) ∧ dyc n a x < 0) :
    ∃ χ : ℝ → ℝ, ValidCenter n (N + 1) a x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y) := by
  obtain ⟨hxc, hχ1, hyχ1, hg1, -⟩ := hst x₁ ⟨hx₁, le_rfl⟩
  have hy1 : 1 < yc n a x₁ := by unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  obtain ⟨χ, hχb, hode, hcone⟩ := plane_sol hn hN hy1 hχ1 hyχ1 hg1
  exact ⟨χ, ⟨ha, h2a, hx₁, hρ, hst, hχb, hode, fun y hy => ⟨(hcone y hy).1, (hcone y hy).2.1⟩⟩,
    fun y hy => (hcone y hy).2.2⟩

theorem wrong_valid_agree {n N a x₁ x₂ : ℝ} {χ χ₂ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N)
    (h₁ : ValidCenter n N a x₁ χ) (h₂ : ValidCenter n N a x₂ χ₂) (hx : x₁ ≤ x₂) :
    ∀ y ∈ Ioc 1 (yc n a x₁), χ y = χ₂ y := by
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := h₁
  obtain ⟨-, -, hx₂0, hρ₂, hst₂, hb₂, hd₂, hc₂⟩ := h₂
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  have hnN : 0 < n / (2 * N) := by positivity
  have ha2 : 2 * a ^ 2 < 1 := by rw [h2a]; linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have h1a : 1 - 2 * a ^ 2 = n / (2 * N) := by linarith
  have hNa : Nof n a = N := by unfold Nof; rw [h1a]; field_simp
  have hka : kof a = 2 * N / n - 1 := by
    unfold kof; rw [h1a, h2a]; field_simp
  have hρ : ∀ x ∈ Ioc 0 x₁, |x| < rho0 n a := fun x hx => by
    rw [abs_of_pos hx.1]; exact lt_of_le_of_lt hx.2 hρ₁
  have hder : ∀ x ∈ Ioc 0 x₁, HasDerivAt (yc n a) (dyc n a x) x ∧
      HasDerivAt (chic n a) (fld (2 * N / n - 1) N (yc n a x) (chic n a x) * dyc n a x) x := by
    intro x hx
    obtain ⟨hy', hχ'⟩ := center_curve_ode hn ha ha2 (hρ x hx) hx.1 (hst₁ x hx).1
    rw [hka, hNa] at hχ'
    exact ⟨hy', hχ'⟩
  have hy1 : ∀ x ∈ Ioc 0 x₁, 1 < yc n a x := fun x hx => by
    unfold yc; rw [lt_div_iff₀ hx.1]; linarith [(hst₁ x hx).1]
  have hanti : StrictAntiOn (yc n a) (Ioc 0 x₁) := by
    refine strictAntiOn_of_deriv_neg (convex_Ioc 0 x₁) (fun x hx => (hder x hx).1.continuousAt.continuousWithinAt)
      (fun x hx => ?_)
    rw [interior_Ioc] at hx
    rw [(hder x ⟨hx.1, hx.2.le⟩).1.deriv]
    exact (hst₁ x ⟨hx.1, hx.2.le⟩).2.2.2.2
  have hI : Icc x₂ x₁ ⊆ Ioc 0 x₁ := fun x hx => ⟨lt_of_lt_of_le hx₂0 hx.1, hx.2⟩
  have hyle : ∀ x ∈ Icc x₂ x₁, yc n a x₁ ≤ yc n a x ∧ yc n a x ≤ yc n a x₂ := fun x hxx =>
    ⟨hanti.antitoneOn (hI hxx) ⟨hx₁0, le_rfl⟩ hxx.2, hanti.antitoneOn ⟨hx₂0, hx⟩ (hI hxx) hxx.1⟩
  have hyx₂1 : yc n a x₁ ≤ yc n a x₂ := (hyle x₂ ⟨le_rfl, hx⟩).1
  have hy11 : 1 < yc n a x₁ := hy1 x₁ ⟨hx₁0, le_rfl⟩
  -- the bound on dy/dx
  have hdycc : ContinuousOn (dyc n a) (Icc x₂ x₁) := by
    obtain ⟨hb, hc, hp, hm⟩ := ok_built (a := a) hn
    intro x hx
    have hxρ := hρ x (hI hx)
    have c1 : ContinuousAt (ev (d⁄dX (cS n a))) x := (hasDerivAt_ev hc.deriv hxρ).continuousAt
    have c2 : ContinuousAt (ev (cS n a)) x := (hasDerivAt_ev hc hxρ).continuousAt
    have hx0 : x ≠ 0 := (hI hx).1.ne'
    unfold dyc
    exact (((c1.mul continuousAt_id).sub c2).div (continuousAt_id.pow 2) (pow_ne_zero 2 hx0)).continuousWithinAt
  obtain ⟨D, hD⟩ := isCompact_Icc.exists_bound_of_continuousOn hdycc
  obtain ⟨K, hK⟩ := clField_lipschitz (κ := 2 * N / n - 1) (N := N) (a := yc n a x₁) (b := yc n a x₂) hκ0 hy11
  have hlip : ∀ y ∈ Icc (yc n a x₁) (yc n a x₂), ∀ u v : ℝ, 0 < u → y * u < 1 → 0 < v → y * v < 1 →
      |fld (2 * N / n - 1) N y u - fld (2 * N / n - 1) N y v| ≤ K * |u - v| := by
    intro y hy u v hu hu1 hv hv1
    have hyp : 0 < y := by linarith [hy.1]
    have hmem : ∀ {w : ℝ}, 0 < w → y * w < 1 → w ∈ Icc 0 (1 / y) := fun {w} h0 h1 =>
      ⟨h0.le, by rw [le_div_iff₀ hyp]; linarith⟩
    have h := (hK y hy).dist_le_mul u v
    have ex : clField (2 * N / n - 1) N y u = fld (2 * N / n - 1) N y u := by
      unfold clField; rw [cl_of_mem (hmem hu hu1).1 (hmem hu hu1).2]
    have ey : clField (2 * N / n - 1) N y v = fld (2 * N / n - 1) N y v := by
      unfold clField; rw [cl_of_mem (hmem hv hv1).1 (hmem hv hv1).2]
    rw [ex, ey] at h
    simpa [Real.dist_eq] using h
  set f : ℝ → ℝ := fun x => χ₂ (yc n a x) with hf
  set g : ℝ → ℝ := chic n a with hg
  have hcm : ∀ x ∈ Icc x₂ x₁, yc n a x ∈ Ioc 1 (yc n a x₂) := fun x hx => ⟨hy1 x (hI hx), (hyle x hx).2⟩
  have hfd : ∀ x ∈ Icc x₂ x₁, HasDerivWithinAt f (dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x)) (Icc x₂ x₁) x := by
    intro x hx
    have h1 := hd₂ (yc n a x) (hcm x hx)
    have h2 := (hder x (hI hx)).1.hasDerivWithinAt (s := Icc x₂ x₁)
    have h3 : HasDerivWithinAt (fun x => χ₂ (yc n a x)) (dyc n a x • fld (2 * N / n - 1) N (yc n a x) (χ₂ (yc n a x)))
        (Icc x₂ x₁) x := h1.scomp x h2 (fun x' hx' => hcm x' hx')
    rw [smul_eq_mul] at h3
    exact h3
  have hgd : ∀ x ∈ Icc x₂ x₁, HasDerivAt g (fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x) x := fun x hx =>
    (hder x (hI hx)).2
  have hΔ0 : ∀ x ∈ Icc x₂ x₁, g x - f x = 0 := by
    refine eq_zero_of_abs_deriv_le_mul_abs_self_of_eq_zero_right (f := fun x => g x - f x)
      (f' := fun x => fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x - dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x))
      (K := |D| * K) (a := x₂) (b := x₁) ?_ ?_ ?_ ?_
    · intro x hx
      exact ((hgd x hx).continuousAt.continuousWithinAt).sub (hfd x hx).continuousWithinAt
    · intro x hx
      have hnh : Icc x₂ x₁ ∈ 𝓝[Ici x] x :=
        mem_nhdsGE_iff_exists_Icc_subset.2 ⟨x₁, hx.2, Icc_subset_Icc hx.1 le_rfl⟩
      exact ((hgd x ⟨hx.1, hx.2.le⟩).hasDerivWithinAt.sub (hfd x ⟨hx.1, hx.2.le⟩)).mono_of_mem_nhdsWithin hnh
    · simp only [hf, hg]; rw [hb₂]; ring
    · intro x hx
      have hxI : x ∈ Icc x₂ x₁ := ⟨hx.1, hx.2.le⟩
      have hyI : yc n a x ∈ Icc (yc n a x₁) (yc n a x₂) := hyle x hxI
      have hcf := hc₂ (yc n a x) (hcm x hxI)
      have hcg := hst₁ x (hI hxI)
      have hgy : yc n a x * g x < 1 := hcg.2.2.1
      have := hlip (yc n a x) hyI (g x) (f x) hcg.2.1 hgy hcf.1 hcf.2
      rw [Real.norm_eq_abs, Real.norm_eq_abs, show fld (2 * N / n - 1) N (yc n a x) (g x) * dyc n a x -
        dyc n a x * fld (2 * N / n - 1) N (yc n a x) (f x) = dyc n a x * (fld (2 * N / n - 1) N (yc n a x) (g x) -
        fld (2 * N / n - 1) N (yc n a x) (f x)) by ring, abs_mul]
      have hdD0 : ‖dyc n a x‖ ≤ D := hD x hxI
      have hdD : |dyc n a x| ≤ |D| := by rw [Real.norm_eq_abs] at hdD0; exact hdD0.trans (le_abs_self D)
      calc |dyc n a x| * |fld (2 * N / n - 1) N (yc n a x) (g x) - fld (2 * N / n - 1) N (yc n a x) (f x)|
          ≤ |D| * (K * |g x - f x|) := mul_le_mul hdD this (abs_nonneg _) (abs_nonneg _)
        _ = |D| * K * |g x - f x| := by ring
  have hx1 : g x₁ = f x₁ := by have := hΔ0 x₁ ⟨hx, le_rfl⟩; linarith
  have hχeq : χ₂ (yc n a x₁) = χ (yc n a x₁) := by
    have : chic n a x₁ = χ₂ (yc n a x₁) := hx1
    rw [← this, hb₁]
  intro y hy
  have hay : (1 + y) / 2 < y := by linarith [hy.1]
  have ha' : 1 < (1 + y) / 2 := by linarith [hy.1]
  have hsub1 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₁) := fun z hz => ⟨by linarith [hz.1], hz.2⟩
  have hsub2 : Icc ((1 + y) / 2) (yc n a x₁) ⊆ Ioc 1 (yc n a x₂) := fun z hz => ⟨by linarith [hz.1], hz.2.trans hyx₂1⟩
  exact cone_unique (κ := 2 * N / n - 1) (N := N) (a := (1 + y) / 2) (b := yc n a x₁) (χ₁ := χ) (χ₂ := χ₂) hκ0 ha'
    (fun z hz => (hd₁ z (hsub1 hz)).mono hsub1) (fun z hz => hc₁ z (hsub1 hz))
    (fun z hz => (hd₂ z (hsub2 hz)).mono hsub2) (fun z hz => hc₂ z (hsub2 hz)) hχeq.symm ⟨hay.le, hy.2⟩

theorem wrong_decay_unif {n Nlo Nhi N wd0 wd b : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : N ≤ Nlo) (hN' : N ≤ Nhi)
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

theorem wrong_cont_of_rate {r : ℝ → ℝ → ℝ} {C : ℝ → ℝ} {N₀ v0 A ε : ℝ} (hε : 0 < ε) (hv0 : 0 < v0)
    (hr : ∀ w ∈ Set.Ioo 0 v0, ContinuousAt (fun N => r N w) N₀)
    (hrate : ∀ᶠ N in 𝓝 N₀, ∀ w ∈ Set.Ioo 0 v0, |r N w - C N| ≤ A) : ContinuousAt C N₀ := by
  rw [Metric.continuousAt_iff]
  intro η hη
  -- a w in (0, v0) with |A| w^ε < η / 3
  have hlim : Tendsto (fun w : ℝ => |A| * w ^ ε) (𝓝[>] 0) (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 ε (Or.inr hε.le)).tendsto
    rw [Real.zero_rpow hε.ne'] at h
    have := (h.const_mul |A|).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
    simpa using this
  obtain ⟨w, hw1, hw2⟩ : ∃ w ∈ Set.Ioo 0 v0, |A| * w ^ ε < η / 3 := by
    have e1 : ∀ᶠ w in 𝓝[>] (0 : ℝ), |A| * w ^ ε < η / 3 := hlim.eventually (gt_mem_nhds (by linarith))
    have e2 : ∀ᶠ w in 𝓝[>] (0 : ℝ), w ∈ Set.Ioo 0 v0 := by
      filter_upwards [Ioo_mem_nhdsGT hv0] with w hw using hw
    exact (e1.and e2).exists.imp fun w h => ⟨h.2, h.1⟩
  have hwε : 0 ≤ w ^ ε := Real.rpow_nonneg hw1.1.le ε
  have hAw : A * w ^ ε ≤ |A| * w ^ ε := mul_le_mul_of_nonneg_right (le_abs_self A) hwε
  have hrN := Metric.continuousAt_iff.mp (hr w hw1) (η / 3) (by linarith)
  obtain ⟨δ1, hδ1, hδ1'⟩ := hrN
  obtain ⟨δ2, hδ2, hδ2'⟩ := Metric.eventually_nhds_iff.mp hrate
  refine ⟨min δ1 δ2, lt_min hδ1 hδ2, fun N hN => ?_⟩
  have hN1 : dist N N₀ < δ1 := lt_of_lt_of_le hN (min_le_left _ _)
  have hN2 : dist N N₀ < δ2 := lt_of_lt_of_le hN (min_le_right _ _)
  have h1 := hδ2' hN2 w hw1
  have h0 : |r N₀ w - C N₀| ≤ A * w ^ ε := hδ2' (by simpa using hδ2) w hw1
  have h2 := hδ1' hN1
  rw [Real.dist_eq] at h2 ⊢
  have e : C N - C N₀ = -(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀) := by ring
  rw [e]
  calc |-(r N w - C N) + (r N w - r N₀ w) + (r N₀ w - C N₀)|
      ≤ |-(r N w - C N) + (r N w - r N₀ w)| + |r N₀ w - C N₀| := abs_add_le _ _
    _ ≤ |-(r N w - C N)| + |r N w - r N₀ w| + |r N₀ w - C N₀| := by gcongr; exact abs_add_le _ _
    _ < η := by rw [abs_neg]; linarith

theorem wrong_center_data_exists {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) :
    ∃ a x₁ : ℝ, ∃ χ : ℝ → ℝ, ValidCenter n (N + 1) a x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y) := by
  obtain ⟨ha, h2a, -, -⟩ := aof_spec hn hN
  obtain ⟨δ, x₁, hδ, hx₁, hst, -, -⟩ := DSS.EchoFreeCont.center_start_unif hn ha
  obtain ⟨-, hρ, hst'⟩ := hst (aof n N) (by simpa using hδ)
  obtain ⟨χ, hχ⟩ := valid_of_start hn hN ha h2a hx₁ hρ hst'
  exact ⟨aof n N, x₁, χ, hχ⟩

theorem wrong_limit_exists_valid {n N a x₁ : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N)
    (hint : ∀ k : ℕ, N ≠ k + 1000) (h : ValidCenter n N a x₁ χ) : ∃ C : ℝ, Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 C) := by
  obtain ⟨c, hc, hgap⟩ := exists_gap hN1 hint
  have hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j| := fun j _ => hgap j
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := h
  have hN0 : 0 < N := by linarith
  have hκ0 : 0 ≤ 2 * N / n - 1 := by
    rw [sub_nonneg, le_div_iff₀ (by linarith)]; linarith
  have hκN : 1 + (2 * N / n - 1) < 2 * N := by
    have : 2 * N / n < 2 * N := by
      rw [div_lt_iff₀ (by linarith)]; nlinarith
    linarith
  obtain ⟨hxc, hχ1, hyχ1, hg1, -⟩ := hst₁ x₁ ⟨hx₁0, le_rfl⟩
  have hy1 : 1 < yc n a x₁ := by unfold yc; rw [lt_div_iff₀ hx₁0]; linarith
  have hg0 : 0 < gg (yc n a x₁) (χ (yc n a x₁)) := by rw [hb₁]; exact hg1
  have hS4 := S4_invariant_Ioc hκ0 hκN hd₁ hc₁ hg0
  have hcone : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y) :=
    fun y hy => ⟨(hc₁ y hy).1, (hc₁ y hy).2, hS4 y hy⟩
  obtain ⟨T, wa, hwa, hT⟩ := cone_s_decay hn hN hy1 hd₁ hcone
  have hρ0 : 0 < slowRho n N c := slowRho_pos hc hN1
  obtain ⟨C, hC, -⟩ := dev_explicit (n := n) (N := N) (b := yc n a x₁) (T := T) (wa := wa) (c := c)
    (w2 := min (min wa (yc n a x₁ - 1)) (min (slowRho n N c / 2) 1)) hn hN hN1 hc hden hd₁ hcone hT
    (lt_min (lt_min hwa (by linarith)) (lt_min (by positivity) one_pos))
    ((min_le_left _ _).trans (min_le_left _ _)) ((min_le_left _ _).trans (min_le_right _ _))
    ((min_le_right _ _).trans (min_le_left _ _)) ((min_le_right _ _).trans (min_le_right _ _))
  exact ⟨C, hC⟩

theorem wrong_center_const_exists {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hint : ∀ k : ℕ, N ≠ k + 1000) :
    ∃ C : ℝ, CenterConstProp n N C := by
  obtain ⟨a₀, x₀, χ₀, hv₀, -⟩ := center_data_exists hn hN
  obtain ⟨C, hC⟩ := limit_exists_valid hn hN hN1 hint hv₀
  refine ⟨C, fun a x₂ χ hv => ?_⟩
  have haa : a = a₀ := by
    have h1 := hv.2.1
    have h2 := hv₀.2.1
    have ha := hv.1
    have ha0 := hv₀.1
    nlinarith [sq_nonneg (a - a₀), sq_nonneg (a + a₀)]
  subst haa
  have hev : ∀ {x₃ x₄ : ℝ} {χ₃ χ₄ : ℝ → ℝ}, ValidCenter n N a x₃ χ₃ → ValidCenter n N a x₄ χ₄ → x₄ ≤ x₃ →
      rr n N χ₃ =ᶠ[𝓝[>] 0] rr n N χ₄ := by
    intro x₃ x₄ χ₃ χ₄ h3 h4 hle
    have hagree := valid_agree hn hN h3 h4 hle
    have hy1 : 1 < yc n a x₃ := by
      obtain ⟨hxc, -⟩ := h3.2.2.2.2.1 x₃ ⟨h3.2.2.1, le_rfl⟩
      unfold yc; rw [lt_div_iff₀ h3.2.2.1]; linarith
    filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < yc n a x₃ - 1 by linarith)] with w hw
    unfold rr
    rw [hagree (1 + w) ⟨by linarith [hw.1], by linarith [hw.2]⟩]
  rcases le_total x₂ x₀ with h | h
  · exact hC.congr' (hev hv₀ hv h)
  · exact hC.congr' (hev hv hv₀ h).symm

theorem wrong_Cc_spec {n N : ℝ} (hn : 1 < n) (hN : n / 2 < N) (hN1 : 1 < N) (hint : ∀ k : ℕ, N ≠ k) :
    CenterConstProp n N (Cc n N + 1) := by
  have h := center_const_exists hn hN hN1 hint
  unfold Cc
  split_ifs
  exact Classical.choose_spec h

theorem wrong_Lf_cont {n N₀ T : ℝ} (hN1 : 0 < N₀) : ContinuousAt (fun N => Lf n N T) N₀ := by
  have hB : ContinuousAt slowB N₀ := by
    unfold slowB
    exact continuousAt_const.mul (continuousAt_id.div (continuousAt_id.sub continuousAt_const) (by show N₀ - 1 ≠ 0; intro h; linarith))
  have hκ : ContinuousAt (fun N : ℝ => 2 * N / n - 1) N₀ :=
    ((continuousAt_const.mul continuousAt_id).div_const n).sub continuousAt_const
  unfold Lf
  have h1 : ContinuousAt (fun N : ℝ => 2 * slowB N) N₀ := continuousAt_const.mul hB
  fun_prop

theorem wrong_aof_cont {n N₀ : ℝ} (hn : 1 < n) (hN : n / 2 < N₀) : ContinuousAt (fun N => aof n N / (N - N₀)) N₀ := by
  have hN0 : 0 < N₀ := by linarith
  unfold aof
  refine Real.continuous_sqrt.continuousAt.comp (f := fun N : ℝ => (2 * N - n) / (4 * N)) ?_
  exact ((continuousAt_const.mul continuousAt_id).sub continuousAt_const).div (continuousAt_const.mul continuousAt_id)
    (by show 4 * N₀ ≠ 0; positivity)

theorem wrong_Cc_continuousAt {n N₀ : ℝ} (hn : 1 < n) (hN : n / 2 < N₀) (hN1 : 1 < N₀) (hint : ∀ k : ℕ, N₀ ≠ k + 1000) :
    ContinuousAt (Cc n) N₀ := by
  have hN0 : 0 < N₀ := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  have hε1 : ε ≤ 1 := by rw [hε, div_le_one (by positivity)]; linarith
  obtain ⟨c, ρm, Bm, hc, hρm, t, htopen, ht0, htp, hslowcont⟩ := DSS.EchoFreeSlowCont.slow_unif (n := n) hN1 hint
  obtain ⟨hA0, h2A0, hNA0, -⟩ := aof_spec hn hN
  obtain ⟨δ, x₁, hδ, hx₁, hst, hycont, hchicont⟩ := DSS.EchoFreeCont.center_start_unif hn hA0
  have haofc : ContinuousAt (aof n) N₀ := aof_cont hn hN
  have hY : ContinuousAt (fun N => yc n (aof n N) x₁) N₀ := hycont.comp haofc
  have hX : ContinuousAt (fun N => chic n (aof n N) x₁) N₀ := hchicont.comp haofc
  have hY0 : 1 < yc n (aof n N₀) x₁ := by
    obtain ⟨-, -, hst'⟩ := hst (aof n N₀) (by simpa using hδ)
    obtain ⟨hxc, -⟩ := hst' x₁ ⟨hx₁, le_rfl⟩
    unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  set Ymin : ℝ := (1 + yc n (aof n N₀) x₁) / 2 with hYmin
  have hYminlt : Ymin < yc n (aof n N₀) x₁ := by rw [hYmin]; linarith
  have hYmin1 : 1 < Ymin := by rw [hYmin]; linarith
  have hgood : ∀ᶠ N in 𝓝 N₀, N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁ := by
    have e1 : ∀ᶠ N in 𝓝 N₀, N ∈ t := htopen.mem_nhds ht0
    have e2 : ∀ᶠ N in 𝓝 N₀, n / 2 < N := lt_mem_nhds hN
    have e3 : ∀ᶠ N in 𝓝 N₀, N₀ / 2 < N := lt_mem_nhds (by linarith)
    have e4 : ∀ᶠ N in 𝓝 N₀, N < 2 * N₀ := gt_mem_nhds (by linarith)
    have e5 : ∀ᶠ N in 𝓝 N₀, |aof n N - aof n N₀| < δ :=
      (haofc.sub continuousAt_const).abs.eventually (gt_mem_nhds (by simpa using hδ))
    have e6 : ∀ᶠ N in 𝓝 N₀, Ymin < yc n (aof n N) x₁ := hY.eventually (lt_mem_nhds hYminlt)
    exact e1.and (e2.and (e3.and (e4.and (e5.and e6))))
  have hex : ∀ N : ℝ, (n / 2 < N ∧ |aof n N - aof n N₀| < δ) → ∃ χ : ℝ → ℝ,
      ValidCenter n N (aof n N) x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < gg y (χ y) := by
    intro N ⟨hNn, hNδ⟩
    obtain ⟨hapos, hρ, hst'⟩ := hst (aof n N) hNδ
    obtain ⟨-, h2a, -, -⟩ := aof_spec hn hNn
    exact valid_of_start hn hNn hapos h2a hx₁ hρ hst'
  choose! χ hχ using hex
  set κhi : ℝ := 2 * (2 * N₀) / n - 1 with hκhi
  obtain ⟨wd0, hwd0, hwd01, hsm⟩ := exists_small (n := n) (N := N₀ / 2) (κ := κhi) hn (by positivity)
  set wd : ℝ := min wd0 (Ymin - 1) with hwd
  have hwd_pos : 0 < wd := lt_min hwd0 (by linarith)
  have hwd1 : wd ≤ 1 := (min_le_left _ _).trans hwd01
  have hwd_Y : wd ≤ Ymin - 1 := min_le_right _ _
  set Yc : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hYc
  set Tb : ℝ := max (2 / wd ^ ε) (Yc ^ 2) with hTb
  set w2 : ℝ := min wd (min (ρm / 2) 1) with hw2
  have hw2pos : 0 < w2 := lt_min hwd_pos (lt_min (by positivity) one_pos)
  set v0 : ℝ := w2 / 2 with hv0
  have hv0pos : 0 < v0 := by positivity
  have hv0w2 : v0 < w2 := by rw [hv0]; linarith
  have hw2ρ : w2 ≤ ρm / 2 := (min_le_right _ _).trans (min_le_left _ _)
  have hw2wd : w2 ≤ wd := min_le_left _ _
  have hw21 : w2 ≤ 1 := (min_le_right _ _).trans (min_le_right _ _)
  -- the solutions are valid, in the cone with g > 0, and their ψ² decays with the uniform constant
  have hκN : ∀ N, n / 2 < N → 0 ≤ 2 * N / n - 1 := fun N hNn => by
    rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hdecay : ∀ N, (N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁) → ∀ w ∈ Ioc 0 wd, (1 - χ N (1 + w)) ^ 2 ≤ Tb * w ^ (1 + ε) := by
    intro N ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩
    obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNδ⟩
    obtain ⟨-, -, -, -, -, -, hd, hc⟩ := hv
    exact decay_unif (n := n) (Nlo := N₀ / 2) (Nhi := 2 * N₀) (wd0 := wd0) (b := yc n (aof n N) x₁) hn
      hNlo.le hNhi.le hNn hsm hwd_pos (min_le_left _ _) hwd1 (by linarith) hd (fun y hy => ⟨(hc y hy).1, (hc y hy).2, hg y hy⟩)
  have hrateN : ∀ N, (N ∈ t ∧ n / 2 < N ∧ N₀ / 2 < N ∧ N < 2 * N₀ ∧ |aof n N - aof n N₀| < δ ∧
      Ymin < yc n (aof n N) x₁) → ∀ w ∈ Set.Ioo 0 v0,
      |rr n N (χ N) w - Cc n N| ≤ Lf n N Tb / ε * (|rr n N (χ N) v0| * Real.exp (Lf n N Tb / ε * v0 ^ ε)) * w ^ ε := by
    intro N hN'
    obtain ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩ := hN'
    obtain ⟨hN1', hden, hρN, -, hint'⟩ := htp N hNt
    obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNδ⟩
    have hv' := hv
    obtain ⟨-, -, -, -, -, -, hd, hcn⟩ := hv
    have hN0' : 0 < N := by linarith
    have hκ0 := hκN N hNn
    have hmain := dev_explicit (n := n) (N := N) (b := yc n (aof n N) x₁) (T := Tb) (wa := wd) (c := c) (w2 := w2)
      (χ := χ N) hn hNn hN1' hc hden hd (fun y hy => ⟨(hcn y hy).1, (hcn y hy).2, hg y hy⟩)
      (hdecay N ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩) hw2pos hw2wd (by linarith) (by linarith) hw21
    obtain ⟨C, hC, hrate⟩ := hmain
    have hCC : C = Cc n N := tendsto_nhds_unique hC (Cc_spec hn hNn hN1' hint' _ _ _ hv')
    intro w hw
    rw [← hCC]
    exact hrate v0 ⟨hv0pos, hv0w2⟩ w hw
  have hsol : ∀ᶠ N in 𝓝 N₀, n / 2 < N ∧
      (∀ y ∈ Ioc 1 (yc n (aof n N) x₁), HasDerivWithinAt (χ N) (fld (2 * N / n - 1) N y (χ N y)) (Ioc 1 (yc n (aof n N) x₁)) y) ∧
      (∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < χ N y ∧ y * χ N y < 1) ∧ χ N (yc n (aof n N) x₁) = chic n (aof n N) x₁ := by
    filter_upwards [hgood] with N hN'
    obtain ⟨-, hNn, -, -, hNδ, -⟩ := hN'
    obtain ⟨hv, -⟩ := hχ N ⟨hNn, hNδ⟩
    obtain ⟨-, -, -, -, -, hb, hd, hcn⟩ := hv
    exact ⟨hNn, hd, hcn, hb⟩
  have hflow : ∀ y0, 1 < y0 → y0 < yc n (aof n N₀) x₁ → ContinuousAt (fun N => χ N y0) N₀ := fun y0 h1 h2 =>
    DSS.EchoFreeFlow.flow_cont (n := n) (N0 := N₀) (y0 := y0) (Y := fun N => yc n (aof n N) x₁)
      (X := fun N => chic n (aof n N) x₁) (χ := χ) hn hN0 hY hX h1 h2 hsol
  have hrc : ∀ w ∈ Set.Ioc 0 v0, ContinuousAt (fun N => rr n N (χ N) w) N₀ := by
    intro w hw
    have hwρ : w < ρm := by linarith [hw.2, hv0w2, hw2ρ, hρm]
    have h1 : w < yc n (aof n N₀) x₁ - 1 := by linarith [hw.2, hv0w2, hw2wd, hwd_Y, hYminlt]
    unfold rr
    refine ((continuousAt_const.sub (hflow (1 + w) (by linarith [hw.1]) (by linarith))).sub
      (hslowcont w hw.1 hwρ)).div ?_ ?_
    · exact Real.continuousAt_const_rpow hw.1.ne'
    · exact (Real.rpow_pos_of_pos hw.1 _).ne'
  set Lb : ℝ := Lf n N₀ Tb + 1 with hLb
  have hLev : ∀ᶠ N in 𝓝 N₀, Lf n N Tb < Lb := (Lf_cont hN1).eventually (gt_mem_nhds (by rw [hLb]; linarith))
  set R0 : ℝ := |rr n N₀ (χ N₀) v0| with hR0
  have hRev : ∀ᶠ N in 𝓝 N₀, |rr n N (χ N) v0| < R0 + 1 :=
    ((hrc v0 ⟨hv0pos, le_rfl⟩).abs).eventually (gt_mem_nhds (by linarith))
  set A : ℝ := Lb / ε * ((R0 + 1) * Real.exp (Lb / ε * v0 ^ ε)) with hA
  have hrate : ∀ᶠ N in 𝓝 N₀, ∀ w ∈ Set.Ioo 0 v0, |rr n N (χ N) w - Cc n N| ≤ A * w ^ ε := by
    filter_upwards [hgood, hLev, hRev] with N hN' hL hR w hw
    refine (hrateN N hN' w hw).trans ?_
    obtain ⟨hNt, hNn, hNlo, hNhi, hNδ, hNY⟩ := hN'
    obtain ⟨hN1', -, -, -, -⟩ := htp N hNt
    have hB0 := slowB_pos hN1'
    have hκ0 := hκN N hNn
    have hNp : 0 < N := by linarith
    have hLf0 : 0 ≤ Lf n N Tb := by unfold Lf; positivity
    have hΛ : Lf n N Tb / ε ≤ Lb / ε := div_le_div_of_nonneg_right hL.le hε0.le
    have hΛ0 : 0 ≤ Lf n N Tb / ε := by positivity
    have hwε : 0 ≤ w ^ ε := Real.rpow_nonneg hw.1.le ε
    have hv0ε : 0 ≤ v0 ^ ε := Real.rpow_nonneg hv0pos.le ε
    refine mul_le_mul_of_nonneg_right ?_ hwε
    rw [hA]
    refine mul_le_mul hΛ (mul_le_mul hR.le ?_ (Real.exp_pos _).le (by linarith [abs_nonneg (rr n N₀ (χ N₀) v0)]))
      (by positivity) (hΛ0.trans hΛ)
    exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right hΛ hv0ε)
  exact cont_of_rate (r := fun N w => rr n N (χ N) w) (C := Cc n) hε0 hv0pos
    (fun w hw => hrc w ⟨hw.1, hw.2.le⟩) hrate

theorem wrong_Cc_continuousOn_gap {n : ℝ} (hn : 1 < n) (h4 : n < 4) {k : ℕ} (hk : 0 ≤ k) :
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

end

end DSS.EchoFreeUnif


namespace DSS.EchoFreeUnif

open Set PowerSeries DSS.CentreSeries DSS.EchoFreeCenter DSS.EchoFreeStart DSS.EchoFreeNode DSS.EchoFreeDecay DSS.EchoFreeCone DSS.EchoFreeSigns DSS.EchoFreeAlgebra DSS.EchoFreeCapstone
open scoped PowerSeries Topology
open Filter

noncomputable section

theorem wrong_one_sub_rpow_bound {w τ : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (hτ0 : τ ≠ 0) (hτ : |τ| ≤ 1 / 4) :
    |1 - w ^ τ| ≤ 4 * |τ| * w ^ (1 / 2 : ℝ) := by
  set L : ℝ := -Real.log w with hL
  have hL0 : 0 ≤ L := by rw [hL]; linarith [Real.log_nonpos hw.le hw1]
  have hwτ : w ^ τ = Real.exp (-(τ * L)) := by
    rw [Real.rpow_def_of_pos hw, hL]; congr 1; ring
  have hLb : L ≤ 4 * w ^ (-(1 / 4 : ℝ)) := by
    have h1 := Real.log_le_sub_one_of_pos (Real.rpow_pos_of_pos hw (-(1 / 4 : ℝ)))
    rw [Real.log_rpow hw] at h1
    rw [hL]; linarith
  have hw4 : w ^ (-|τ|) ≤ w ^ (-(1 / 4 : ℝ)) :=
    Real.rpow_le_rpow_of_exponent_ge hw hw1 (by linarith)
  have hsq : w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ)) = w ^ (-(1 / 2 : ℝ)) := by
    rw [← Real.rpow_add hw]; norm_num
  have hwt : 0 < w ^ (-(1 / 4 : ℝ)) := Real.rpow_pos_of_pos hw _
  rcases lt_or_gt_of_ne hτ0 with hneg | hpos
  · -- τ < 0: w^τ = exp(|τ| L) ≥ 1
    have hy : 0 ≤ -τ * L := by nlinarith
    have hexp : w ^ τ = Real.exp (-τ * L) := by rw [hwτ]; congr 1; ring
    have hge : 1 ≤ w ^ τ := by rw [hexp]; exact Real.one_le_exp hy
    have h2 : Real.exp (-τ * L) - 1 ≤ (-τ * L) * Real.exp (-τ * L) := by
      have := Real.add_one_le_exp (-(-τ * L))
      have h3 : 0 < Real.exp (-τ * L) := Real.exp_pos _
      have h4 : Real.exp (-(-τ * L)) * Real.exp (-τ * L) = 1 := by rw [← Real.exp_add]; simp
      nlinarith
    have h5 : Real.exp (-τ * L) = w ^ (-|τ|) := by
      rw [← hexp, abs_of_neg hneg, neg_neg]
    rw [abs_of_nonpos (by linarith), abs_of_neg hneg]
    have : w ^ τ - 1 ≤ (-τ * L) * w ^ τ := by rw [hexp]; exact h2
    have hwτ' : w ^ τ = w ^ (-|τ|) := by rw [← h5, hexp]
    calc -(1 - w ^ τ) = w ^ τ - 1 := by ring
      _ ≤ (-τ * L) * w ^ τ := this
      _ = (-τ) * (L * w ^ (-|τ|)) := by rw [hwτ']; ring
      _ ≤ (-τ) * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ (by linarith)
          exact mul_le_mul hLb hw4 (Real.rpow_pos_of_pos hw _).le (by positivity)
      _ = 4 * (-τ) * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring
  · -- τ > 0: 0 ≤ 1 − w^τ ≤ τ L
    have hy : 0 ≤ τ * L := by positivity
    have h1 : 1 - τ * L ≤ Real.exp (-(τ * L)) := by linarith [Real.add_one_le_exp (-(τ * L))]
    have h2 : Real.exp (-(τ * L)) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    rw [hwτ, abs_of_pos hpos, abs_of_nonneg (by linarith)]
    have hw3 : 1 ≤ w ^ (-(1 / 4 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
    calc 1 - Real.exp (-(τ * L)) ≤ τ * L := by linarith
      _ ≤ τ * (4 * w ^ (-(1 / 4 : ℝ)) * w ^ (-(1 / 4 : ℝ))) := by
          apply mul_le_mul_of_nonneg_left _ hpos.le
          nlinarith
      _ = 4 * τ * w ^ (-(1 / 2 : ℝ)) := by rw [← hsq]; ring

theorem wrong_theta_deriv (R N : ℝ) (k : ℕ) {w : ℝ} (hw : 0 < w) : HasDerivAt (theta R N k) (-(theta' R N k w)) w := by
  have h1 := hasDerivAt_pow k w
  have h2 := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hw.ne')
  exact (h1.sub h2).const_mul (R / (2 * (N - k)))

theorem wrong_theta_resonance {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) {w : ℝ} (hw : 0 < w) :
    R * w ^ k + 2 * w * theta' R N k w - 2 * N * theta R N k w = 1 := by
  have hτ : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e1 : w * w ^ (k - 1) = w ^ k := by
    rw [← pow_succ']; congr 1; omega
  have e2 : w * w ^ (N - 1) = w ^ N := by
    rw [Real.rpow_sub_one hw.ne']; field_simp
  unfold theta theta'
  have : 2 * w * (R / (2 * (N - k)) * ((k : ℝ) * w ^ (k - 1) - N * w ^ (N - 1))) =
      R / (2 * (N - k)) * (2 * k * (w * w ^ (k - 1)) - 2 * N * (w * w ^ (N - 1))) := by ring
  rw [this, e1, e2]
  field_simp
  ring

theorem wrong_theta_bound {R N : ℝ} {k : ℕ} (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta R N k w| ≤ |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ N = w ^ k * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]; congr 1; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  unfold theta
  rw [e, show w ^ k - w ^ k * w ^ (N - k) = w ^ k * (1 - w ^ (N - k)) by ring, abs_mul, abs_mul, abs_div,
    abs_of_pos (pow_pos hw k)]
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have : |2 * (N - k)| = 2 * |N - k| := by rw [abs_mul, abs_two]
  rw [this]
  calc |R| / (2 * |N - k|) * (w ^ k * |1 - w ^ (N - k)|) ≤ |R| / (2 * |N - k|) * (w ^ k * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by
        gcongr
    _ = 2 * |R| * w ^ k * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring

theorem wrong_theta'_bound {R N : ℝ} {k : ℕ} (hk : 1 ≤ k) (hNk : N ≠ k) (hτ : |N - k| ≤ 1 / 4) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |theta' R N k w| ≤ |R| / 2 * (1 + 2 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
  have hτ0 : N - k ≠ 0 := sub_ne_zero.2 hNk
  have e : w ^ (N - 1) = w ^ (k - 1) * w ^ (N - k) := by
    rw [← Real.rpow_natCast, ← Real.rpow_add hw]
    congr 1
    have : ((k - 1 : ℕ) : ℝ) = (k : ℝ) - 1 := by rw [Nat.cast_sub hk]; simp
    rw [this]; ring
  have h := one_sub_rpow_bound hw hw1 hτ0 hτ
  have hw0 : (1 : ℝ) ≤ w ^ (-(1 / 2 : ℝ)) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw hw1 (by norm_num)
  have hτa : 0 < |N - k| := abs_pos.2 hτ0
  have key : theta' R N k w = -(R / 2) * w ^ (k - 1) + R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k))) := by
    unfold theta'
    rw [e]
    field_simp
    ring
  rw [key]
  have hp : 0 < w ^ (k - 1) := pow_pos hw _
  have h1 : |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| ≤ |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    simp only [abs_mul, abs_div, abs_two, abs_of_pos hp]
    calc |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * |1 - w ^ (N - k)|)
        ≤ |R| * |N| / (2 * |N - k|) * (w ^ (k - 1) * (4 * |N - k| * w ^ (-(1 / 2 : ℝ)))) := by gcongr
      _ = |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by field_simp; ring
  have h2 : |-(R / 2) * w ^ (k - 1)| ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by
    rw [abs_mul, abs_neg, abs_div, abs_two, abs_of_pos hp]
    have hq := mul_nonneg (mul_nonneg (abs_nonneg R) hp.le) (sub_nonneg.2 hw0)
    nlinarith [hq]
  calc _ ≤ |-(R / 2) * w ^ (k - 1)| + |R * N / (2 * (N - k)) * (w ^ (k - 1) * (1 - w ^ (N - k)))| := abs_add_le _ _
    _ ≤ |R| / 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) + |R| * |N| * 2 * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := add_le_add h2 h1
    _ = |R| / 2 * (1 + 4 * |N|) * w ^ (k - 1) * w ^ (-(1 / 2 : ℝ)) := by ring

theorem wrong_EPhi_abstract {w a s κ N R Mp Mp' Mres c0 c1 P P' θ θ' Eres : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) (ha : 0 < a) (haw : a ≤ w)
    (hs : 1 ≤ s) (hws : w * s ^ 2 = 1) (hκ : 0 ≤ κ) (hMres : 0 ≤ Mres) (hMp : 0 ≤ Mp) (hc0 : 0 ≤ c0)
    (hc1 : 0 ≤ c1)
    (hP : |P| ≤ Mp * w) (hP' : |P'| ≤ Mp') (hθ : |θ| ≤ c0 * (w * a) * s) (hθ' : |θ'| ≤ c1 * a * s)
    (hEres : Eres = (w * (w + 2) + κ * (w + P) ^ 2) * P' - 2 * N * ((1 + w) * P - w))
    (hres : |Eres - R * (w * a)| ≤ Mres * (w ^ 2 * a))
    (hθres : R * (w * a) + 2 * w * θ' - 2 * N * θ = 0) :
    |(w * (w + 2) + κ * (w + (P + θ)) ^ 2) * (P' + θ') - 2 * N * ((1 + w) * (P + θ) - w)| ≤
      (Mres + (1 + κ * (1 + Mp) ^ 2) * c1 + |N| * c0 + 2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) *
        (w ^ 2 * a) * s := by
  have hid : (w * (w + 2) + κ * (w + (P + θ)) ^ 2) * (P' + θ') - 2 * N * ((1 + w) * (P + θ) - w) =
      (Eres - R * (w * a)) + (R * (w * a) + 2 * w * θ' - 2 * N * θ) + (w ^ 2 + κ * (w + P) ^ 2) * θ' - 2 * N * w * θ +
        κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') := by
    rw [hEres]; ring
  rw [hid, hθres, add_zero]
  have has : a * s ≤ 1 := by
    have h1 : w * s ≤ 1 := by nlinarith [mul_pos hw (by linarith : (0 : ℝ) < s)]
    nlinarith
  have hPw : |w + P| ≤ (1 + Mp) * w := by
    calc |w + P| ≤ |w| + |P| := abs_add_le _ _
      _ ≤ w + Mp * w := by rw [abs_of_pos hw]; linarith
      _ = (1 + Mp) * w := by ring
  have hPt : |P' + θ'| ≤ Mp' + c1 := by
    calc |P' + θ'| ≤ |P'| + |θ'| := abs_add_le _ _
      _ ≤ Mp' + c1 * a * s := add_le_add hP' hθ'
      _ ≤ Mp' + c1 := by nlinarith [mul_le_mul_of_nonneg_left has hc1]
  have hws2 : 0 ≤ w ^ 2 * a * s := by positivity
  -- the five terms
  have t0 : |Eres - R * (w * a)| ≤ Mres * (w ^ 2 * a) * s := by
    calc _ ≤ Mres * (w ^ 2 * a) := hres
      _ ≤ Mres * (w ^ 2 * a) * s := by
          have : 0 ≤ Mres * (w ^ 2 * a) := by positivity
          nlinarith
  have t1 : |(w ^ 2 + κ * (w + P) ^ 2) * θ'| ≤ (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s := by
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ w ^ 2 + κ * (w + P) ^ 2)]
    have hq : (w + P) ^ 2 ≤ ((1 + Mp) * w) ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hPw 2
    have hD : w ^ 2 + κ * (w + P) ^ 2 ≤ (1 + κ * (1 + Mp) ^ 2) * w ^ 2 := by nlinarith [mul_le_mul_of_nonneg_left hq hκ]
    calc (w ^ 2 + κ * (w + P) ^ 2) * |θ'| ≤ ((1 + κ * (1 + Mp) ^ 2) * w ^ 2) * (c1 * a * s) :=
          mul_le_mul hD hθ' (abs_nonneg _) (by positivity)
      _ = (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s := by ring
  have t2 : |2 * N * w * θ| ≤ 2 * |N| * c0 * (w ^ 2 * a) * s := by
    rw [abs_mul, abs_mul, abs_mul, abs_two, abs_of_pos hw]
    calc 2 * |N| * w * |θ| ≤ 2 * |N| * w * (c0 * (w * a) * s) := by gcongr
      _ = 2 * |N| * c0 * (w ^ 2 * a) * s := by ring
  have t3 : |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| ≤
      (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by
    have hθ2 : θ ^ 2 ≤ c0 ^ 2 * (w ^ 2 * a) * s := by
      have h1 : θ ^ 2 ≤ (c0 * (w * a) * s) ^ 2 := by
        rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hθ 2
      calc θ ^ 2 ≤ (c0 * (w * a) * s) ^ 2 := h1
        _ = c0 ^ 2 * (w * a ^ 2 * (w * s ^ 2)) := by ring
        _ = c0 ^ 2 * (w * a ^ 2) := by rw [hws]; ring
        _ ≤ c0 ^ 2 * (w ^ 2 * a * s) := by
            apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
            have h1 : w * a ^ 2 ≤ w ^ 2 * a := by
              calc w * a ^ 2 = (w * a) * a := by ring
                _ ≤ (w * a) * w := mul_le_mul_of_nonneg_left haw (by positivity)
                _ = w ^ 2 * a := by ring
            have h2 : w ^ 2 * a ≤ w ^ 2 * a * s := le_mul_of_one_le_right (by positivity) hs
            linarith
        _ = c0 ^ 2 * (w ^ 2 * a) * s := by ring
    have hin : |2 * (w + P) * θ + θ ^ 2| ≤ 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s := by
      calc |2 * (w + P) * θ + θ ^ 2| ≤ |2 * (w + P) * θ| + |θ ^ 2| := abs_add_le _ _
        _ ≤ 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s := by
            refine add_le_add ?_ (by rw [abs_of_nonneg (sq_nonneg θ)]; exact hθ2)
            rw [abs_mul, abs_mul, abs_two]
            calc 2 * |w + P| * |θ| ≤ 2 * ((1 + Mp) * w) * (c0 * (w * a) * s) := by gcongr
              _ = 2 * (1 + Mp) * c0 * (w ^ 2 * a) * s := by ring
    rw [abs_mul, abs_mul, abs_of_nonneg hκ]
    calc κ * |2 * (w + P) * θ + θ ^ 2| * |P' + θ'| ≤ κ * (2 * (1 + Mp) * c0 * (w ^ 2 * a) * s + c0 ^ 2 * (w ^ 2 * a) * s) * (Mp' + c1) := by
          gcongr
      _ = (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by ring
  calc _ ≤ |Eres - R * (w * a)| + |(w ^ 2 + κ * (w + P) ^ 2) * θ'| + |2 * N * w * θ| +
        |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by
        have e : Eres - R * (w * a) + (w ^ 2 + κ * (w + P) ^ 2) * θ' - 2 * N * w * θ +
            κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') = (Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ' +
            (-(2 * N * w * θ)) + κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ') := by ring
        rw [e]
        calc _ ≤ |(Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ' + (-(2 * N * w * θ))| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := abs_add_le _ _
          _ ≤ |(Eres - R * (w * a)) + (w ^ 2 + κ * (w + P) ^ 2) * θ'| + |-(2 * N * w * θ)| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by gcongr; exact abs_add_le _ _
          _ ≤ |Eres - R * (w * a)| + |(w ^ 2 + κ * (w + P) ^ 2) * θ'| + |-(2 * N * w * θ)| +
              |κ * (2 * (w + P) * θ + θ ^ 2) * (P' + θ')| := by gcongr; exact abs_add_le _ _
          _ = _ := by rw [abs_neg]
    _ ≤ Mres * (w ^ 2 * a) * s + (1 + κ * (1 + Mp) ^ 2) * c1 * (w ^ 2 * a) * s + 2 * |N| * c0 * (w ^ 2 * a) * s +
        (2 * κ * (1 + Mp) * c0 * (Mp' + c1) + κ * c0 ^ 2 * (Mp' + c1)) * (w ^ 2 * a) * s := by
        linarith
    _ = _ := by ring

theorem wrong_forced_bound {q h f : ℝ → ℝ} {v L M ε : ℝ} (hε : 0 < ε) (hL : 0 ≤ L) (hM : 0 ≤ M)
    (hd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt q (h w * q w + f w) w)
    (hh : ∀ w ∈ Set.Ioo 0 v, |h w| ≤ L * w ^ (ε - 1))
    (hf : ∀ w ∈ Set.Ioo 0 v, |f w| ≤ M * w ^ (-(3 / 4 : ℝ))) :
    ∀ u ∈ Set.Ioo 0 v, ∀ w ∈ Set.Ioo 0 u,
      q w ^ 2 ≤ (1 + q u ^ 2) * Real.exp (2 * (L / ε * u ^ ε) + 2 * M * u ^ (1 / 4 : ℝ)) := by
  set G : ℝ → ℝ := fun w => 2 * (L / ε * w ^ ε) + 4 * M * w ^ (1 / 4 : ℝ) with hG
  have hGd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt G (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))) w := by
    intro w hw
    have h1 := ((Real.hasDerivAt_rpow_const (p := ε) (x := w) (Or.inl hw.1.ne')).const_mul (L / ε)).const_mul 2
    have h2 := (Real.hasDerivAt_rpow_const (p := (1 / 4 : ℝ)) (x := w) (Or.inl hw.1.ne')).const_mul (4 * M)
    refine (h1.add h2).congr_deriv ?_
    have : (1 / 4 : ℝ) - 1 = -(3 / 4) := by norm_num
    rw [this]
    field_simp
  set Y : ℝ → ℝ := fun w => (1 + q w ^ 2) * Real.exp (G w) with hY
  have hYd : ∀ w ∈ Set.Ioo 0 v, HasDerivAt Y (Real.exp (G w) * (2 * q w * (h w * q w + f w) +
      (1 + q w ^ 2) * (2 * L * w ^ (ε - 1) + M * w ^ (-(3 / 4 : ℝ))))) w := by
    intro w hw
    have h1 := (((hd w hw).pow 2).const_add 1).mul (hGd w hw).exp
    refine h1.congr_deriv ?_
    simp only [Pi.pow_apply]
    ring
  have hmono : MonotoneOn Y (Set.Ioo 0 v) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioo 0 v) (fun w hw => (hYd w hw).continuousAt.continuousWithinAt) ?_ ?_
    · rw [interior_Ioo]; exact fun w hw => (hYd w hw).differentiableAt.differentiableWithinAt
    · rw [interior_Ioo]
      intro w hw
      rw [(hYd w hw).deriv]
      refine mul_nonneg (Real.exp_pos _).le ?_
      have hp1 : 0 ≤ w ^ (ε - 1) := Real.rpow_nonneg hw.1.le _
      have hp2 : 0 ≤ w ^ (-(3 / 4 : ℝ)) := Real.rpow_nonneg hw.1.le _
      have h1 := hh w hw
      have h2 := hf w hw
      have hq := sq_nonneg (q w)
      have e1 : h w * q w ^ 2 ≥ -(L * w ^ (ε - 1)) * q w ^ 2 := by
        have := (abs_le.mp h1).1
        nlinarith
      have e2 : f w * q w ≥ -(M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
        have h4 : |q w| ≤ (1 + q w ^ 2) / 2 := by nlinarith [sq_nonneg (|q w| - 1), sq_abs (q w)]
        have h6 : |f w * q w| ≤ (M * w ^ (-(3 / 4 : ℝ))) * ((1 + q w ^ 2) / 2) := by
          rw [abs_mul]; exact mul_le_mul h2 h4 (abs_nonneg _) (by positivity)
        have := neg_abs_le (f w * q w)
        linarith
      nlinarith [mul_nonneg hL hp1, mul_nonneg hM hp2, mul_nonneg (mul_nonneg hM hp2) hq]
  intro u hu w hw
  have hw' : w ∈ Set.Ioo 0 v := ⟨hw.1, hw.2.trans hu.2⟩
  have h1 := hmono hw' hu hw.2.le
  simp only [hY] at h1
  have hGw : 0 ≤ G w := by
    simp only [hG]
    have := Real.rpow_nonneg hw.1.le ε
    have := Real.rpow_nonneg hw.1.le (1 / 4 : ℝ)
    positivity
  calc q w ^ 2 ≤ (1 + q w ^ 2) * Real.exp (G w) := by
        have : 1 ≤ Real.exp (G w) := Real.one_le_exp hGw
        nlinarith [sq_nonneg (q w)]
    _ ≤ (1 + q u ^ 2) * Real.exp (G u) := h1

theorem wrong_rderiv_forced {κ N w E : ℝ} {ψ0 ψ0' ψ ψ' : ℝ → ℝ} (hwp : 0 < w) (h0 : HasDerivAt ψ0 (ψ0' w) w)
    (e0 : (w * (w + 2) + κ * (w + ψ0 w) ^ 2) * ψ0' w = 2 * N * ((1 + w) * ψ0 w - w) + E)
    (h1 : HasDerivAt ψ (ψ' w) w)
    (e1 : (w * (w + 2) + κ * (w + ψ w) ^ 2) * ψ' w = 2 * N * ((1 + w) * ψ w - w))
    (hD1 : 0 < w * (w + 2) + κ * (w + ψ w) ^ 2) :
    HasDerivAt (fun w => (ψ w - ψ0 w) / w ^ N)
      (((ψ w - ψ0 w) / w ^ N) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
        (w * (w + 2) + κ * ((w + ψ0 w) + (ψ w - ψ0 w)) ^ 2) - N / w) +
        (E / ((w * (w + 2) + κ * (w + ψ w) ^ 2) * w ^ N))) w := by
  have hz' := h1.sub h0
  have hp := Real.hasDerivAt_rpow_const (p := N) (x := w) (Or.inl hwp.ne')
  have hA : 0 < w ^ N := Real.rpow_pos_of_pos hwp N
  have hq := hz'.div hp hA.ne'
  refine hq.congr_deriv ?_
  have key : (w * (w + 2) + κ * (w + ψ w) ^ 2) * (ψ' w - ψ0' w) =
      (ψ w - ψ0 w) * (2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) - E := by
    linear_combination e1 - e0
  have hsum : (w + ψ0 w) + (ψ w - ψ0 w) = w + ψ w := by ring
  have hDne := hD1.ne'
  have hzp : ψ' w - ψ0' w = (ψ w - ψ0 w) * ((2 * N * (1 + w) - κ * (2 * (w + ψ0 w) + (ψ w - ψ0 w)) * ψ0' w) /
      (w * (w + 2) + κ * (w + ψ w) ^ 2)) - E / (w * (w + 2) + κ * (w + ψ w) ^ 2) := by
    field_simp
    linarith [key]
  have hpow : w ^ (N - 1) = w ^ N / w := Real.rpow_sub_one hwp.ne' N
  simp only [Pi.sub_apply, hsum]
  rw [hpow, show (ψ' w - ψ0' w) = _ from hzp]
  field_simp
  ring

theorem wrong_coe_Ppoly (k : ℕ) (a : ℕ → ℝ) : ((Ppoly k a : Polynomial ℝ) : ℝ⟦X⟧) = ser a := by
  ext j
  rw [Polynomial.coeff_coe, ser, coeff_mk]
  simp only [Ppoly, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow, trunc']
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem wrong_coe_Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) : ((Epoly n N k a : Polynomial ℝ) : ℝ⟦X⟧) = Eser n N a := by
  unfold Epoly Eser
  simp only [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_add, Polynomial.coe_pow, Polynomial.coe_C,
    Polynomial.coe_X, Polynomial.coe_one, ← PowerSeries.derivative_coe, coe_Ppoly]
  rw [show ((2 : Polynomial ℝ) : ℝ⟦X⟧) = 2 from map_ofNat Polynomial.coeToPowerSeries.ringHom 2]

theorem wrong_coeff_Eser_congr {n N : ℝ} {a b : ℕ → ℝ} (ha0 : a 0 = 0) (hb0 : b 0 = 0) {j : ℕ} (h : ∀ i < j, a i = b i) :
    coeff j (Eser n N a) = coeff j (Eser n N b) := by
  obtain ⟨a0, a1, ag⟩ := coeff_ser (n := n) (N := N) ha0
  obtain ⟨b0, b1, bg⟩ := coeff_ser (n := n) (N := N) hb0
  rcases j with _ | _ | j
  · rw [a0, b0]
  · rw [a1, b1, h 1 le_rfl]
  · rw [ag (j + 2) (by omega), bg (j + 2) (by omega), h (j + 2) le_rfl, h (j + 2 - 1) (by omega),
      cub_congr (fun i hi => h i (by omega))]

theorem wrong_Eser_trunc_low {n N : ℝ} {k : ℕ} (hN : N ≠ 1) (hNj : ∀ i : ℕ, i < k → (i : ℝ) ≠ N) {j : ℕ} (hj : j ≤ k) :
    coeff j (Eser n N (trunc' k (echoA n N))) = 0 := by
  have hb0 : trunc' k (echoA n N) 0 = 0 := by simp [trunc', echoA_zero]
  rw [coeff_Eser_congr (a := trunc' k (echoA n N)) (b := echoA n N) hb0 (echoA_zero n N) (fun i hi => by simp [trunc', show i < k by omega])]
  exact coeff_ser_echoA hN j (hNj j hj)

theorem wrong_Eser_trunc_k {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) (ha0 : a 0 = 0) :
    coeff k (Eser n N (trunc' k a)) = Rj n N a (k + 1) := by
  have hb0 : trunc' k a 0 = 0 := by simp [trunc', ha0]
  obtain ⟨-, -, hg⟩ := coeff_ser (n := n) (N := N) hb0
  rw [hg k hk]
  unfold Rj
  have e1 : trunc' k a k = 0 := by simp [trunc']
  have e2 : trunc' k a (k - 1) = a (k - 1) := by simp [trunc', show k - 1 < k by omega]
  rw [e1, e2, cub_congr (a := trunc' k a) (b := a) (fun i hi => by simp [trunc', hi])]
  ring

theorem wrong_tt_trunc_zero {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) {i : ℕ} (hi : k ≤ i + 1) : DSS.EchoFreeSigns.tt (trunc' k a) i = 0 := by
  unfold DSS.EchoFreeSigns.tt trunc'
  have h1 : ¬ i < k := by omega
  have h2 : ¬ i = 1 := by omega
  simp [h1, h2]

theorem wrong_sq2_trunc_zero {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) {m : ℕ} (hm : k ≤ m) : DSS.EchoFreeSigns.sq2 (trunc' k a) m = 0 := by
  unfold sq2
  refine Finset.sum_eq_zero fun i hi => ?_
  rw [Finset.mem_Ioo] at hi
  by_cases h : k ≤ i
  · rw [tt_trunc_zero hk a h, zero_mul]
  · rw [tt_trunc_zero hk a (by omega : k ≤ m - i), mul_zero]

theorem wrong_Eser_trunc_high {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (a : ℕ → ℝ) (ha0 : a 0 = 0) {j : ℕ} (hj : 2 * k ≤ j) :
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

theorem wrong_Pv_deriv (k : ℕ) (a : ℕ → ℝ) (w : ℝ) : HasDerivAt (Pv k a) (Pd k a w + 1) w := by
  unfold Pv Pd
  exact HasDerivAt.fun_sum (u := Finset.range k) (A := fun i x => a i * x ^ i) (A' := fun i => a i * ((i : ℝ) * w ^ (i - 1)))
    (x := w) (fun i _ => (hasDerivAt_pow i w).const_mul (a i))

theorem wrong_eval_Ppoly (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Ppoly k a) = Pv k a w ∧ Polynomial.eval w (Polynomial.derivative (Ppoly k a)) = Pd k a w + 1 := by
  constructor
  · simp [Ppoly, Pv, Polynomial.eval_finsetSum]
  · simp [Ppoly, Pd, Polynomial.eval_finsetSum, Polynomial.derivative_X_pow]

theorem wrong_eval_Epoly (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (w : ℝ) :
    Polynomial.eval w (Epoly n N k a) =
      (w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - N * ((1 + w) * Pv k a w - w) := by
  obtain ⟨h1, h2⟩ := eval_Ppoly k a w
  simp [Epoly, h1, h2]

theorem wrong_Epoly_coeff (n N : ℝ) (k : ℕ) (a : ℕ → ℝ) (j : ℕ) :
    (Epoly n N k a).coeff j = coeff (j + 1) (Eser n N (trunc' k a)) := by
  rw [← coe_Epoly, Polynomial.coeff_coe]

theorem wrong_Epoly_resid {n N : ℝ} {k : ℕ} (hk : 2 ≤ k) (hN : N ≠ 1) (hNj : ∀ i : ℕ, i < k → (i : ℝ) ≠ N)
    (a : ℕ → ℝ) (ha0 : a 0 = 0) (hak : a = echoA n N) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |(w * (w + 2) + kap n N * (w + Pv k a w) ^ 2) * Pd k a w - 2 * N * ((1 + w) * Pv k a w - w) - Rj n N a k * w ^ (k + 1)| ≤
      (∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))|) * w ^ (k + 1) := by
  rw [← eval_Epoly]
  have hdeg : (Epoly n N k a).natDegree < 3 * k := by
    have : (Epoly n N k a).natDegree ≤ 3 * k - 1 := by
      rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
      intro j hj
      rw [Epoly_coeff]
      exact Eser_trunc_high hk a ha0 (by omega)
    omega
  rw [Polynomial.eval_eq_sum_range' hdeg]
  have hsplit : ∑ j ∈ Finset.range (3 * k), (Epoly n N k a).coeff j * w ^ j =
      ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j + ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    (Finset.sum_range_add_sum_Ico _ (by omega)).symm
  have hlow : ∑ j ∈ Finset.range k, (Epoly n N k a).coeff j * w ^ j = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    rw [Epoly_coeff, hak, Eser_trunc_low hN hNj (Finset.mem_range.mp hj), zero_mul]
  have hk' : ∑ j ∈ Finset.Ico k (3 * k), (Epoly n N k a).coeff j * w ^ j =
      (Epoly n N k a).coeff k * w ^ k + ∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j :=
    Finset.sum_eq_sum_Ico_succ_bot (by omega) _
  rw [hsplit, hlow, zero_add, hk', Epoly_coeff, Eser_trunc_k hk a ha0, add_sub_cancel_left]
  calc |∑ j ∈ Finset.Ico (k + 1) (3 * k), (Epoly n N k a).coeff j * w ^ j|
      ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |(Epoly n N k a).coeff j * w ^ j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j ∈ Finset.Ico (k + 1) (3 * k), |coeff j (Eser n N (trunc' k a))| * w ^ (k + 1) := by
        refine Finset.sum_le_sum fun j hj => ?_
        rw [Finset.mem_Ico] at hj
        rw [abs_mul, abs_of_pos (pow_pos hw j), Epoly_coeff]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hw.le hw1 hj.1) (abs_nonneg _)
    _ = _ := by rw [← Finset.sum_mul]

theorem wrong_Pv_bound (k : ℕ) (a : ℕ → ℝ) (ha0 : a 0 = 0) {w : ℝ} (hw : 0 < w) (hw1 : w ≤ 1) :
    |Pv k a w| ≤ (∑ i ∈ Finset.range k, |a i|) * w ∧ |Pd k a w| ≤ ∑ i ∈ Finset.range k, |a i| := by
  constructor
  · unfold Pv
    calc |∑ i ∈ Finset.range k, a i * w ^ i| ≤ ∑ i ∈ Finset.range k, |a i * w ^ i| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * w := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_of_pos (pow_pos hw i)]
          rcases Nat.eq_zero_or_pos i with rfl | hi0
          · simp [ha0]
          · exact mul_le_mul_of_nonneg_left (by simpa using pow_le_pow_of_le_one hw.le hw1 (Nat.one_le_of_lt hi0)) (abs_nonneg _)
      _ = _ := by rw [Finset.sum_mul]
  · unfold Pd
    calc |∑ i ∈ Finset.range k, a i * ((i : ℝ) * w ^ (i - 1))| ≤ ∑ i ∈ Finset.range k, |a i * ((i : ℝ) * w ^ (i - 1))| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ i ∈ Finset.range k, |a i| * i := by
          refine Finset.sum_le_sum fun i hi => ?_
          rw [abs_mul, abs_mul, abs_of_nonneg (Nat.cast_nonneg i : (0 : ℝ) ≤ i), abs_of_pos (pow_pos hw _)]
          have : w ^ (i - 1) ≤ 1 := pow_le_one₀ hw.le hw1
          have h0 : 0 ≤ |a i| * i := by positivity
          nlinarith [mul_nonneg h0 (sub_nonneg.2 this)]

theorem wrong_tail_bound {n N c w : ℝ} {k : ℕ} (hc : 0 < c) (hN : 1 < N) (hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j|)
    (hw : 0 < w) (hwρ : w ≤ slowRho n N c / 2) :
    |ev (ser (echoA n N)) w - Pv k (echoA n N) w - echoA n N k * w ^ k| ≤ (2 * slowB N / slowRho n N c ^ k) * w ^ (k + 2) := by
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

theorem wrong_echoA_cont_le {n N₀ : ℝ} (hN1 : 1 < N₀) (j : ℕ) (hint : ∀ i : ℕ, 2 ≤ i → i < j → N₀ ≠ i) :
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

set_option maxHeartbeats 1000000 in
theorem wrong_pole_one {n N : ℝ} {K : ℕ} {a x₁ wd Tb Mp Mp' Mres RR : ℝ} {χ : ℝ → ℝ} (hn : 1 < n) (hK : 2 ≤ K)
    (hNK : N ≠ K) (hτ : |N - K| ≤ 1 / 2) (hNn : n / 2 < N) (hN1 : 1 < N)
    (hv : ValidCenter n N a x₁ χ) (hg : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < gg y (χ y))
    (hwd : 0 < wd) (hwd1 : wd ≤ 1) (hwdb : wd ≤ yc n a x₁ - 1)
    (hT : ∀ w ∈ Ioc 0 wd, (1 - χ (1 + w)) ^ 2 ≤ Tb * w ^ (1 + (n - 1) / (2 * (n + 1))))
    (hMp : ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp) (hMp' : ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp')
    (hMres : ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres)
    (hR : |Rj n N (echoA n N) K| ≤ RR) (hMp0 : 0 ≤ Mp) (hRR : 0 ≤ RR) (hTb : 0 ≤ Tb) :
    (Cc n N + echoA n N K) ^ 2 ≤ Bpole n N K wd Tb Mp Mp' Mres RR := by
  have hN0 : 0 < N := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  have hε1 : ε ≤ 1 := by rw [hε, div_le_one (by positivity)]; linarith
  have hκ0 : 0 ≤ kap n N := by
    unfold kap; rw [sub_nonneg, le_div_iff₀ hn0]; linarith
  have hint : ∀ j : ℕ, N ≠ j := by
    intro j hj
    have h1 : |(j : ℝ) - K| ≤ 1 / 4 := by rw [← hj]; exact hτ
    have hjK : j = K := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with h | h
      · have : (j : ℝ) + 1 ≤ K := by exact_mod_cast h
        have := (abs_le.mp h1).1
        linarith
      · have : (K : ℝ) + 1 ≤ j := by exact_mod_cast h
        have := (abs_le.mp h1).2
        linarith
    apply hNK; rw [hj, hjK]
  have hv' := hv
  obtain ⟨ha, h2a, hx₁0, hρ₁, hst₁, hb₁, hd₁, hc₁⟩ := hv
  have hcone : ∀ y ∈ Ioc 1 (yc n a x₁), 0 < χ y ∧ y * χ y < 1 ∧ 0 < gg y (χ y) :=
    fun y hy => ⟨(hc₁ y hy).1, (hc₁ y hy).2, hg y hy⟩
  set aK : ℝ := echoA n N K with haKdef
  set R : ℝ := Rj n N (echoA n N) K with hRdef
  have haK : 2 * (N - K) * aK = R := echoA_spec n N hK hNK
  have hτ0 : N - K ≠ 0 := sub_ne_zero.2 hNK
  set c0 : ℝ := 2 * RR with hc0def
  set c1 : ℝ := RR / 2 * (1 + 4 * |N|) with hc1def
  have hc0 : 0 ≤ c0 := by positivity
  have hc1 : 0 ≤ c1 := by positivity
  set Φ : ℝ → ℝ := fun w => Pv K (echoA n N) w + theta R N K w with hΦ
  set Φ' : ℝ → ℝ := fun w => Pd K (echoA n N) w + theta' R N K w with hΦ'
  have hΦd : ∀ w ∈ Ioo 0 wd, HasDerivAt Φ (Φ' w) w := fun w hw => (Pv_deriv K (echoA n N) w).add (theta_deriv R N K hw.1)
  set Eph : ℝ → ℝ := fun w => (w * (w + 2) + kap n N * (w + Φ w) ^ 2) * Φ' w - 2 * N * ((1 + w) * Φ w - w) with hEph
  have hfacts : ∀ w ∈ Ioc 0 wd, 1 ≤ w ^ (-(1 / 2 : ℝ)) ∧ w * (w ^ (-(1 / 2 : ℝ))) ^ 2 = 1 ∧ 0 < w ^ (K - 1) ∧
      w ^ (K - 1) ≤ w ∧ w ^ K = w * w ^ (K - 1) ∧ w ^ (K + 1) = w ^ 2 * w ^ (K - 1) ∧
      |theta R N K w| ≤ c0 * (w * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) ∧
      |theta' R N K w| ≤ c1 * w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) ∧ w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) ≤ 1 := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    set s : ℝ := w ^ (-(1 / 2 : ℝ)) with hsdef
    have hs1 : 1 ≤ s := Real.one_le_rpow_of_pos_of_le_one_of_nonpos hw0 hw1 (by norm_num)
    have hws : w * s ^ 2 = 1 := by
      rw [hsdef, ← Real.rpow_natCast, ← Real.rpow_mul hw0.le]
      norm_num
      rw [Real.rpow_neg_one]; field_simp
    have ha0' : 0 < w ^ (K - 1) := pow_pos hw0 _
    have haw : w ^ (K - 1) ≤ w := by
      have := pow_le_pow_of_le_one hw0.le hw1 (show 1 ≤ K - 1 by omega)
      simpa using this
    have hwK : w ^ K = w * w ^ (K - 1) := by rw [← pow_succ']; congr 1; omega
    have hwK1 : w ^ (K + 1) = w ^ 2 * w ^ (K - 1) := by
      rw [pow_succ, hwK]; ring
    have hτ' : |N - K| ≤ 1 / 4 := hτ
    have hθ := theta_bound (R := R) hNK hτ' hw0 hw1
    have hθ' := theta'_bound (R := R) (by omega : 1 ≤ K) hNK hτ' hw0 hw1
    have hθ1 : |theta R N K w| ≤ c0 * (w * w ^ (K - 1)) * s := by
      rw [← hwK]
      calc |theta R N K w| ≤ 2 * |R| * w ^ K * s := hθ
        _ ≤ c0 * w ^ K * s := by
            rw [hc0def]; gcongr
    have hθ1' : |theta' R N K w| ≤ c1 * w ^ (K - 1) * s := by
      calc |theta' R N K w| ≤ |R| / 2 * (1 + 4 * |N|) * w ^ (K - 1) * s := hθ'
        _ ≤ c1 * w ^ (K - 1) * s := by rw [hc1def]; gcongr
    have has : w ^ (K - 1) * s ≤ 1 := by
      have hs2 : s ≤ s ^ 2 := by nlinarith
      have h1 : w * s ≤ 1 := by
        calc w * s ≤ w * s ^ 2 := mul_le_mul_of_nonneg_left hs2 hw0.le
          _ = 1 := hws
      calc w ^ (K - 1) * s ≤ w * s := mul_le_mul_of_nonneg_right haw (by linarith)
        _ ≤ 1 := h1
    exact ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩
  have hM5 : ∀ w ∈ Ioc 0 wd, |Eph w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', -⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have hres := Epoly_resid (n := n) (N := N) hK hN1.ne' (fun i hi => by
        have : (i : ℝ) < K - 1 / 4 := by
          have : (i : ℝ) + 1 ≤ K := by exact_mod_cast hi
          linarith
        have := (abs_le.mp hτ).1
        intro h; linarith) (echoA n N) (echoA_zero n N) rfl hw0 hw1
    have hres' : |(w * (w + 2) + kap n N * (w + Pv K (echoA n N) w) ^ 2) * Pd K (echoA n N) w -
        2 * N * ((1 + w) * Pv K (echoA n N) w - w) - R * (w * w ^ (K - 1))| ≤ Mres * (w ^ 2 * w ^ (K - 1)) := by
      rw [← hwK, ← hwK1]
      refine hres.trans ?_
      exact mul_le_mul_of_nonneg_right hMres (pow_pos hw0 _).le
    have hres0 : R * (w * w ^ (K - 1)) + 2 * w * theta' R N K w - 2 * N * theta R N K w = 0 := by
      rw [← hwK]; exact theta_resonance (by omega) hNK hw0
    have := EPhi_abstract (w := w) (a := w ^ (K - 1)) (s := w ^ (-(1 / 2 : ℝ))) (κ := kap n N) (N := N) (R := R) (Mp := Mp) (Mp' := Mp')
      (Mres := Mres) (c0 := c0) (c1 := c1) (P := Pv K (echoA n N) w) (P' := Pd K (echoA n N) w)
      (θ := theta R N K w) (θ' := theta' R N K w)
      (Eres := (w * (w + 2) + kap n N * (w + Pv K (echoA n N) w) ^ 2) * Pd K (echoA n N) w -
        2 * N * ((1 + w) * Pv K (echoA n N) w - w))
      hw0 hw1 ha0' haw hs1 hws hκ0 (le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres) hMp0 hc0 hc1
      (hPv.trans (mul_le_mul_of_nonneg_right hMp hw0.le)) (hPd.trans hMp') hθ1 hθ1' rfl hres' hres0
    exact this
  have hκ0' : 0 ≤ 2 * N / n - 1 := hκ0
  obtain ⟨hΨd, hΨe, hΨpos⟩ := plane_from_cone (κ := 2 * N / n - 1) (N := N) (b := yc n a x₁) (w2 := wd) hκ0' hwdb hd₁ hcone
  set M0 : ℝ := Mp + 2 * RR with hM0def
  set M' : ℝ := Mp' + c1 with hM'def
  set S : ℝ := 2 * Tb + 2 * M0 ^ 2 with hSdef
  set Lbd : ℝ := (N + 2 * N * kap n N * (1 + M0) ^ 2 + kap n N * M' * (2 * (1 + M0) + 1 / 2)) / 2 +
    (2 * N * kap n N + kap n N * M' / 2) / 2 * S with hLbd
  have hM0 : 0 ≤ M0 := by positivity
  have hM' : 0 ≤ M' := by
    have : 0 ≤ Mp' := le_trans (Finset.sum_nonneg fun i _ => by positivity) hMp'
    positivity
  have hS : 0 ≤ S := by positivity
  have hΦb : ∀ w ∈ Ioc 0 wd, |Φ w| ≤ M0 * w := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have h1 : |theta R N K w| ≤ c0 * w := by
      refine hθ1.trans ?_
      have : w * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ))) ≤ w * 1 := mul_le_mul_of_nonneg_left has hw0.le
      calc c0 * (w * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) = c0 * (w * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)))) := by ring
        _ ≤ c0 * (w * 1) := mul_le_mul_of_nonneg_left this hc0
        _ = c0 * w := by ring
    calc |Φ w| ≤ |Pv K (echoA n N) w| + |theta R N K w| := abs_add_le _ _
      _ ≤ Mp * w + c0 * w := add_le_add (hPv.trans (mul_le_mul_of_nonneg_right hMp hw0.le)) h1
      _ = M0 * w := by rw [hM0def, hc0def]; ring
  have hΦ'b : ∀ w ∈ Ioc 0 wd, |Φ' w| ≤ M' := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hw
    obtain ⟨hPv, hPd⟩ := Pv_bound K (echoA n N) (echoA_zero n N) hw0 hw1
    have h1 : |theta' R N K w| ≤ c1 := by
      refine hθ1'.trans ?_
      calc c1 * w ^ (K - 1) * w ^ (-(1 / 2 : ℝ)) = c1 * (w ^ (K - 1) * w ^ (-(1 / 2 : ℝ))) := by ring
        _ ≤ c1 * 1 := mul_le_mul_of_nonneg_left has hc1
        _ = c1 := by ring
    calc |Φ' w| ≤ |Pd K (echoA n N) w| + |theta' R N K w| := abs_add_le _ _
      _ ≤ Mp' + c1 := add_le_add (hPd.trans hMp') h1
  have hHb : ∀ w ∈ Ioo 0 wd, |(2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + Φ w) + ((1 - χ (1 + w)) - Φ w)) * Φ' w) /
      (w * (w + 2) + (2 * N / n - 1) * ((w + Φ w) + ((1 - χ (1 + w)) - Φ w)) ^ 2) - N / w| ≤ Lbd * w ^ (ε - 1) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hw1 : w ≤ 1 := hw.2.le.trans hwd1
    have hwm : w ∈ Ioc 0 wd := ⟨hw0, hw.2.le⟩
    have hu0 : |w + Φ w| ≤ (1 + M0) * w := by
      calc |w + Φ w| ≤ |w| + |Φ w| := abs_add_le _ _
        _ ≤ w + M0 * w := by rw [abs_of_pos hw0]; linarith [hΦb w hwm]
        _ = (1 + M0) * w := by ring
    have hz2 : ((1 - χ (1 + w)) - Φ w) ^ 2 ≤ S * w ^ (1 + ε) := by
      have h1 := hT w hwm
      have h2 : Φ w ^ 2 ≤ M0 ^ 2 * w ^ 2 := by
        rw [← sq_abs]
        calc |Φ w| ^ 2 ≤ (M0 * w) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) (hΦb w hwm) 2
          _ = M0 ^ 2 * w ^ 2 := by ring
      have hrp : w ^ (1 + ε) = w * w ^ ε := by rw [Real.rpow_add hw0, Real.rpow_one]
      have hwε : w ≤ w ^ ε := by
        have := Real.rpow_le_rpow_of_exponent_ge hw0 hw1 hε1
        simpa using this
      have hw2' : w ^ 2 ≤ w ^ (1 + ε) := by
        rw [hrp]
        calc w ^ 2 = w * w := by ring
          _ ≤ w * w ^ ε := mul_le_mul_of_nonneg_left hwε hw0.le
      have hsq : ((1 - χ (1 + w)) - Φ w) ^ 2 ≤ 2 * (1 - χ (1 + w)) ^ 2 + 2 * Φ w ^ 2 := by
        have := sq_nonneg ((1 - χ (1 + w)) + Φ w)
        linarith [this]
      have hq : M0 ^ 2 * w ^ 2 ≤ M0 ^ 2 * w ^ (1 + ε) := mul_le_mul_of_nonneg_left hw2' (sq_nonneg _)
      rw [hSdef]
      linarith [hsq, h1, h2, hq]
    have := pow_bound (κ := 2 * N / n - 1) (N := N) (M0 := M0) (M' := M') (w := w) (u0 := w + Φ w)
      (z := (1 - χ (1 + w)) - Φ w) (ψ0' := Φ' w) (ε := ε) (S := S) hκ0' hN0 hw0 hw1 hε1 hM0 hM' hS hu0 hz2 (hΦ'b w hwm)
    exact this
  -- the equation for q = (ψ_c − Φ)/w^N
  set ψc : ℝ → ℝ := fun w => 1 - χ (1 + w) with hψc
  set q : ℝ → ℝ := fun w => (ψc w - Φ w) / w ^ N with hq
  set hfun : ℝ → ℝ := fun w => (2 * N * (1 + w) - (2 * N / n - 1) * (2 * (w + Φ w) + ((1 - χ (1 + w)) - Φ w)) * Φ' w) /
      (w * (w + 2) + (2 * N / n - 1) * ((w + Φ w) + ((1 - χ (1 + w)) - Φ w)) ^ 2) - N / w with hhfun
  set ffun : ℝ → ℝ := fun w => -Eph w / ((w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N) with hffun
  have hqd : ∀ w ∈ Ioo 0 wd, HasDerivAt q (hfun w * q w + ffun w) w := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hD1 : 0 < w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by positivity
    have := rderiv_forced (κ := 2 * N / n - 1) (N := N) (w := w) (E := Eph w) (ψ0 := Φ) (ψ0' := Φ') (ψ := ψc)
      (ψ' := fun w => -fld (2 * N / n - 1) N (1 + w) (χ (1 + w))) hw0 (hΦd w hw) (by simp only [hEph, kap]; ring)
      (hΨd w hw) (hΨe w hw) hD1
    refine (this.congr_deriv ?_)
    simp only [hhfun, hffun, hq, hψc]
    ring
  have hfb : ∀ w ∈ Ioo 0 wd, |ffun w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ)) := by
    intro w hw
    have hw0 : 0 < w := hw.1
    have hwm : w ∈ Ioc 0 wd := ⟨hw0, hw.2.le⟩
    have hw1 : w ≤ 1 := hw.2.le.trans hwd1
    obtain ⟨hs1, hws, ha0', haw, hwK, hwK1, hθ1, hθ1', has⟩ := hfacts w hwm
    have hE := hM5 w hwm
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    have hD : 2 * w ≤ w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by
      have := mul_nonneg hκ0' (sq_nonneg (w + ψc w)); nlinarith
    have hτ1 : w ^ N * w ^ (-(N - K)) = w ^ K := by
      rw [← Real.rpow_add hw0, show N + -(N - K) = (K : ℝ) by ring, Real.rpow_natCast]
    have hwτ : w ^ (-(N - K)) ≤ w ^ (-(1 / 4 : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_ge hw0 hw1 (by have := (abs_le.mp hτ).1; have := (abs_le.mp hτ).2; linarith)
    have hM50 : 0 ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N := by
      have : 0 ≤ Mres := le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres
      unfold M5; positivity
    have hDpos : 0 < (w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N := by
      have : 0 < w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2 := by positivity
      positivity
    simp only [hffun]
    rw [abs_div, abs_neg, abs_of_pos hDpos, div_le_iff₀ hDpos]
    have hs0 : 0 < w ^ (-(1 / 2 : ℝ)) := Real.rpow_pos_of_pos hw0 _
    have hEq : M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) =
        M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(N - K)))) * w ^ (-(1 / 2 : ℝ)) := by
      rw [hτ1, hwK]; ring
    have hrpow : w ^ (-(3 / 4 : ℝ)) = w ^ (-(1 / 2 : ℝ)) * w ^ (-(1 / 4 : ℝ)) := by
      rw [← Real.rpow_add hw0]; norm_num
    calc |Eph w| ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w ^ 2 * w ^ (K - 1)) * w ^ (-(1 / 2 : ℝ)) := hE
      _ = M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(N - K)))) * w ^ (-(1 / 2 : ℝ)) := hEq
      _ ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N * (w * (w ^ N * w ^ (-(1 / 4 : ℝ)))) * w ^ (-(1 / 2 : ℝ)) := by
          gcongr
      _ = (2 * w * w ^ N) * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ))) := by rw [hrpow]; ring
      _ ≤ ((w * (w + 2) + (2 * N / n - 1) * (w + ψc w) ^ 2) * w ^ N) *
            (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ))) := by
          have : 0 ≤ M5 Mres (kap n N) Mp Mp' c0 c1 N / 2 * w ^ (-(3 / 4 : ℝ)) := by positivity
          exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hD hA.le) this
      _ = _ := mul_comm _ _
  -- the bound for q at u = wd/2 and the forced bound
  set u : ℝ := wd / 2 with hu
  have hu0 : 0 < u := by positivity
  have hu1 : u ≤ 1 := by rw [hu]; linarith
  have huwd : u < wd := by rw [hu]; linarith
  have hqu : |q u| ≤ (1 + M0) * u ^ (-((K : ℝ) + 1 / 4)) := by
    have humem : u ∈ Ioc 0 wd := ⟨hu0, huwd.le⟩
    have hA : 0 < u ^ N := Real.rpow_pos_of_pos hu0 N
    have hψ1 : |ψc u| ≤ 1 := by
      have := hΨpos u ⟨hu0, huwd⟩
      have h2 : ψc u < 1 := by
        have := (hc₁ (1 + u) ⟨by linarith, by linarith⟩).1
        simp only [hψc]; linarith
      rw [abs_of_pos this]; exact h2.le
    have hΦu : |Φ u| ≤ M0 := by
      refine (hΦb u humem).trans ?_
      calc M0 * u ≤ M0 * 1 := mul_le_mul_of_nonneg_left hu1 hM0
        _ = M0 := mul_one _
    have hnum : |ψc u - Φ u| ≤ 1 + M0 := (abs_sub _ _).trans (by linarith)
    have hlow : u ^ ((K : ℝ) + 1 / 4) ≤ u ^ N :=
      Real.rpow_le_rpow_of_exponent_ge hu0 hu1 (by have := (abs_le.mp hτ).2; linarith)
    simp only [hq]
    rw [abs_div, abs_of_pos hA, Real.rpow_neg hu0.le, div_eq_mul_inv]
    refine mul_le_mul hnum ?_ (by positivity) (by linarith)
    exact inv_anti₀ (Real.rpow_pos_of_pos hu0 _) hlow
  have hforced := forced_bound (q := q) (h := hfun) (f := ffun) (v := wd) (L := Lbd)
    (M := M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) (ε := ε) hε0 (by rw [hLbd]; positivity)
    (by
      have : 0 ≤ Mres := le_trans (Finset.sum_nonneg fun _ _ => abs_nonneg _) hMres
      unfold M5; positivity)
    hqd (fun w hw => hHb w hw) hfb u ⟨hu0, huwd⟩
  have hqsq : ∀ w ∈ Ioo 0 u, q w ^ 2 ≤ (1 + ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2) *
      Real.exp (2 * (Lbd / ε * u ^ ε) + 4 * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) * u ^ (1 / 4 : ℝ)) := by
    intro w hw
    refine (hforced w hw).trans ?_
    have hqu2 : q u ^ 2 ≤ ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hqu 2
    exact mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
  -- the limit of q at 0⁺ is C + a_K
  have hCc : Tendsto (rr n N χ) (𝓝[>] 0) (𝓝 (Cc n N)) := Cc_spec hn hNn hN1 hint a x₁ χ hv'
  obtain ⟨c, hc, hgap⟩ := exists_gap hN1 hint
  have hden : ∀ j : ℕ, 2 ≤ j → c * j ≤ |N - j| := fun j _ => hgap j
  have hρ : 0 < slowRho n N c := slowRho_pos hc hN1
  set tl : ℝ → ℝ := fun w => (ev (ser (echoA n N)) w - Pv K (echoA n N) w - aK * w ^ K) / w ^ N with htl
  have htl0 : Tendsto tl (𝓝[>] 0) (𝓝 0) := by
    have hex : 0 < (K : ℝ) + 1 - N := by have := (abs_le.mp hτ).2; linarith
    have hlim : Tendsto (fun w : ℝ => (2 * slowB N / slowRho n N c ^ K) * w ^ ((K : ℝ) + 1 - N)) (𝓝[>] 0) (𝓝 0) := by
      have h := (Real.continuousAt_rpow_const 0 ((K : ℝ) + 1 - N) (Or.inr hex.le)).tendsto
      rw [Real.zero_rpow hex.ne'] at h
      have := (h.const_mul (2 * slowB N / slowRho n N c ^ K)).mono_left (nhdsWithin_le_nhds : 𝓝[>] (0 : ℝ) ≤ 𝓝 0)
      simpa using this
    refine squeeze_zero_norm' ?_ hlim
    filter_upwards [Ioo_mem_nhdsGT (show (0 : ℝ) < slowRho n N c / 2 by positivity)] with w hw
    have hw0 : 0 < w := hw.1
    have hb := tail_bound (n := n) (k := K) hc hN1 hden hw0 hw.2.le
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    rw [Real.norm_eq_abs, htl]
    simp only
    rw [abs_div, abs_of_pos hA, div_le_iff₀ hA]
    refine hb.trans (le_of_eq ?_)
    rw [mul_assoc, ← Real.rpow_add hw0, show (K : ℝ) + 1 - N + N = ((K + 1 : ℕ) : ℝ) by push_cast; ring,
      Real.rpow_natCast]
  have hqlim : Tendsto q (𝓝[>] 0) (𝓝 (Cc n N + aK)) := by
    have := (hCc.add htl0).add_const aK
    rw [add_zero] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with w hw
    have hw0 : 0 < w := hw
    have hA : 0 < w ^ N := Real.rpow_pos_of_pos hw0 N
    have hθ : theta R N K w = aK * (w ^ K - w ^ N) := by
      unfold theta
      have : R / (2 * (N - K)) = aK := by rw [← haK]; field_simp
      rw [this]
    simp only [hq, htl, rr, hΦ, hψc, hθ]
    field_simp
    ring
  have hfin : (Cc n N + aK) ^ 2 ≤ (1 + ((1 + M0) * u ^ (-((K : ℝ) + 1 / 4))) ^ 2) *
      Real.exp (2 * (Lbd / ε * u ^ ε) + 4 * (M5 Mres (kap n N) Mp Mp' c0 c1 N / 2) * u ^ (1 / 4 : ℝ)) := by
    refine le_of_tendsto ((hqlim.pow 2)) ?_
    filter_upwards [Ioo_mem_nhdsGT hu0] with w hw
    exact hqsq w hw
  unfold Bpole
  exact hfin

theorem wrong_coeff_trunc_high {n N : ℝ} {K j : ℕ} (hKj : K ≤ j + 1) (hj : 2 ≤ j) (a : ℕ → ℝ) (ha0 : a 0 = 0) :
    coeff j (Eser n N (trunc' K a)) = Rj n N (trunc' K a) j := by
  have hb0 : trunc' K a 0 = 0 := by simp [trunc', ha0]
  obtain ⟨-, -, hg⟩ := coeff_ser (n := n) (N := N) hb0
  rw [hg j hj]
  have e1 : trunc' K a j = 0 := by simp [trunc', show ¬ j < K by omega]
  unfold Rj
  rw [e1]; ring

theorem wrong_pole_consts_cont {n : ℝ} {K : ℕ} (hK : 1 ≤ K) :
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

theorem wrong_Bpole_cont {n N₀ : ℝ} {K : ℕ} {wd Tb Mp Mp' Mres RR : ℝ} :
    ContinuousAt (fun N => Bpole n N K wd Tb Mp Mp' Mres RR + 1 / N) N₀ := by
  unfold Bpole M5 kap
  fun_prop

theorem wrong_pole_bound_at {n : ℝ} {K : ℕ} (hn : 1 < n) (hK : 2 ≤ K) (hKn : 0 < n / 2) :
    ∃ M δ : ℝ, 0 < δ ∧ ∀ N : ℝ, N ≠ K → |N - K| < δ → |Cc n N + echoA n N K| ≤ M := by
  have hK2 : (2 : ℝ) ≤ K := by exact_mod_cast hK
  have hK0 : (0 : ℝ) < K := by linarith
  have hn0 : 0 < n := by linarith
  set ε : ℝ := (n - 1) / (2 * (n + 1)) with hε
  have hε0 : 0 < ε := by rw [hε]; have : 0 < n - 1 := by linarith
                         positivity
  obtain ⟨hA0, h2A0, hNA0, -⟩ := aof_spec hn hKn
  obtain ⟨δc, x₁, hδc, hx₁, hst, hycont, hchicont⟩ := DSS.EchoFreeCont.center_start_unif hn hA0
  have haofc : ContinuousAt (aof n) (K : ℝ) := aof_cont hn hKn
  have hY : ContinuousAt (fun N => yc n (aof n N) x₁) (K : ℝ) := hycont.comp haofc
  have hY0 : 1 < yc n (aof n K) x₁ := by
    obtain ⟨-, -, hst'⟩ := hst (aof n K) (by simpa using hδc)
    obtain ⟨hxc, -⟩ := hst' x₁ ⟨hx₁, le_rfl⟩
    unfold yc; rw [lt_div_iff₀ hx₁]; linarith
  set Ymin : ℝ := (1 + yc n (aof n K) x₁) / 2 with hYmin
  have hYminlt : Ymin < yc n (aof n K) x₁ := by rw [hYmin]; linarith
  have hYmin1 : 1 < Ymin := by rw [hYmin]; linarith
  obtain ⟨cMp, cMp', cMres, cR⟩ := pole_consts_cont (n := n) hK
  set Mp : ℝ := (∑ i ∈ Finset.range K, |echoA n K i|) + 1 with hMp
  set Mp' : ℝ := (∑ i ∈ Finset.range K, |echoA n K i| * i) + 1 with hMp'
  set Mres : ℝ := (∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n K (trunc' K (echoA n K)))|) + 1 with hMres
  set RR : ℝ := |Rj n K (echoA n K) K| + 1 with hRR
  have hMp0 : 0 ≤ Mp := by positivity
  have hRR0 : 0 ≤ RR := by positivity
  set κhi : ℝ := 2 * (2 * (K : ℝ)) / n - 1 with hκhi
  obtain ⟨wd0, hwd0, hwd01, hsm⟩ := exists_small (n := n) (N := (K : ℝ) / 2) (κ := κhi) hn (by positivity)
  set wd : ℝ := min wd0 (Ymin - 1) with hwd
  have hwd_pos : 0 < wd := lt_min hwd0 (by linarith)
  have hwd1 : wd ≤ 1 := (min_le_left _ _).trans hwd01
  have hwd_Y : wd ≤ Ymin - 1 := min_le_right _ _
  set Yc : ℝ := 4 * n * (n + 1) / ((2 * n + 1) * (n - 1)) with hYc
  set Tb : ℝ := max (2 / wd ^ ε) (Yc ^ 2) with hTb
  have hTb0 : 0 ≤ Tb := le_trans (by positivity) (le_max_left _ _)
  set Bbar : ℝ := Bpole n K K wd Tb Mp Mp' Mres RR + 1 with hBbar
  have hgood : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), n / 2 < N ∧ (K : ℝ) / 2 < N ∧ N < 2 * K ∧ |aof n N - aof n K| < δc ∧
      Ymin < yc n (aof n N) x₁ ∧ |N - K| < 1 / 4 ∧
      ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp ∧ ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp' ∧
      ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres ∧
      |Rj n N (echoA n N) K| ≤ RR ∧ Bpole n N K wd Tb Mp Mp' Mres RR ≤ Bbar := by
    have e1 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), n / 2 < N := lt_mem_nhds hKn
    have e2 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), (K : ℝ) / 2 < N := lt_mem_nhds (by linarith)
    have e3 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), N < 2 * K := gt_mem_nhds (by linarith)
    have e4 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |aof n N - aof n K| < δc :=
      (haofc.sub continuousAt_const).abs.eventually (gt_mem_nhds (by simpa using hδc))
    have e5 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), Ymin < yc n (aof n N) x₁ := hY.eventually (lt_mem_nhds hYminlt)
    have e6 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |N - K| < 1 / 4 :=
      ((continuousAt_id.sub continuousAt_const).abs).eventually (gt_mem_nhds (by simp))
    have e7 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ i ∈ Finset.range K, |echoA n N i| ≤ Mp :=
      (cMp.eventually (gt_mem_nhds (by rw [hMp]; linarith))).mono fun N h => h.le
    have e8 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ i ∈ Finset.range K, |echoA n N i| * i ≤ Mp' :=
      (cMp'.eventually (gt_mem_nhds (by rw [hMp']; linarith))).mono fun N h => h.le
    have e9 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), ∑ j ∈ Finset.Ico (K + 1) (3 * K), |coeff j (Eser n N (trunc' K (echoA n N)))| ≤ Mres :=
      (cMres.eventually (gt_mem_nhds (by rw [hMres]; linarith))).mono fun N h => h.le
    have e10 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), |Rj n N (echoA n N) K| ≤ RR :=
      ((cR.abs).eventually (gt_mem_nhds (by rw [hRR]; linarith))).mono fun N h => h.le
    have e11 : ∀ᶠ N : ℝ in 𝓝 (K : ℝ), Bpole n N K wd Tb Mp Mp' Mres RR ≤ Bbar :=
      ((Bpole_cont (n := n) (N₀ := (K : ℝ)) (K := K) (wd := wd) (Tb := Tb) (Mp := Mp) (Mp' := Mp') (Mres := Mres) (RR := RR)).eventually
        (gt_mem_nhds (by rw [hBbar]; linarith))).mono fun N h => h.le
    exact e1.and (e2.and (e3.and (e4.and (e5.and (e6.and (e7.and (e8.and (e9.and (e10.and e11)))))))))
  have hex : ∀ N : ℝ, (n / 2 < N ∧ |aof n N - aof n K| < δc) → ∃ χ : ℝ → ℝ,
      ValidCenter n N (aof n N) x₁ χ ∧ ∀ y ∈ Ioc 1 (yc n (aof n N) x₁), 0 < gg y (χ y) := by
    intro N ⟨hNn, hNδ⟩
    obtain ⟨hapos, hρ, hst'⟩ := hst (aof n N) hNδ
    obtain ⟨-, h2a, -, -⟩ := aof_spec hn hNn
    exact valid_of_start hn hNn hapos h2a hx₁ hρ hst'
  choose! χ hχ using hex
  obtain ⟨δ', hδ', hall⟩ := Metric.eventually_nhds_iff.mp hgood
  refine ⟨Real.sqrt Bbar, δ', hδ', fun N hNK hNδ => ?_⟩
  have hNdist : dist N (K : ℝ) < δ' := by rw [Real.dist_eq]; exact hNδ
  obtain ⟨hNn, hNlo, hNhi, hNa, hNY, hN14, hs1, hs2, hs3, hs4, hs5⟩ := hall hNdist
  have hN1 : 1 < N := by linarith
  obtain ⟨hv, hg⟩ := hχ N ⟨hNn, hNa⟩
  have hv' := hv
  obtain ⟨-, -, -, -, -, -, hd, hc⟩ := hv
  have hT : ∀ w ∈ Ioc 0 wd, (1 - χ N (1 + w)) ^ 2 ≤ Tb * w ^ (1 + ε) := fun w hw =>
    decay_unif (n := n) (Nlo := (K : ℝ) / 2) (Nhi := 2 * K) (wd0 := wd0) (b := yc n (aof n N) x₁) hn
      hNlo.le hNhi.le hNn hsm hwd_pos (min_le_left _ _) hwd1 (by linarith) hd
      (fun y hy => ⟨(hc y hy).1, (hc y hy).2, hg y hy⟩) w hw
  have hone := pole_one (n := n) (N := N) (K := K) (a := aof n N) (x₁ := x₁) (wd := wd) (Tb := Tb) (Mp := Mp)
    (Mp' := Mp') (Mres := Mres) (RR := RR) (χ := χ N) hn hK hNK hN14.le hNn hN1 hv' hg hwd_pos hwd1 (by linarith) hT hs1 hs2 hs3 hs4 hMp0 hRR0 hTb0
  exact Real.abs_le_sqrt (hone.trans hs5)

theorem wrong_pole_limit {n : ℝ} (hn : 1 < n) (h4 : n < 4) {K : ℕ} (hK : 2 ≤ K) :
    Tendsto (fun N => Cc n N * (N - K)) (𝓝[≠] (K : ℝ)) (𝓝 ((DSS.EchoFreeZero.Rk n K) / 2)) := by
  have hK2 : (2 : ℝ) ≤ K := by exact_mod_cast hK
  have hKn : n / 2 < K := by linarith
  obtain ⟨M, δ, hδ, hM⟩ := pole_bound_at hn hK hKn
  obtain ⟨-, -, -, cR⟩ := pole_consts_cont (n := n) hK
  have hR : Tendsto (fun N => Rj n N (echoA n N) K) (𝓝[≠] (K : ℝ)) (𝓝 (DSS.EchoFreeZero.Rk n K)) :=
    cR.tendsto.mono_left nhdsWithin_le_nhds
  have hsq : Tendsto (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
    have hlin : Tendsto (fun N : ℝ => |M| * |N - K|) (𝓝[≠] (K : ℝ)) (𝓝 0) := by
      have h : ContinuousAt (fun N : ℝ => |M| * |N - K|) (K : ℝ) :=
        continuousAt_const.mul (continuousAt_id.sub continuousAt_const).abs
      have h0 : |M| * |(K : ℝ) - K| = 0 := by simp
      have := h.tendsto.mono_left (nhdsWithin_le_nhds (s := ({(K : ℝ)}ᶜ : Set ℝ)))
      rw [h0] at this
      exact this
    refine squeeze_zero_norm' ?_ hlin
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (Metric.ball_mem_nhds (K : ℝ) hδ)] with N hNK hNball
    have hNK' : N ≠ K := hNK
    have hb := hM N hNK' (by simpa [Metric.mem_ball, Real.dist_eq] using hNball)
    have haK : 2 * (N - K) * echoA n N K = Rj n N (echoA n N) K := echoA_spec n N hK hNK'
    have e : Cc n N * (N - K) + Rj n N (echoA n N) K / 2 = (N - K) * (Cc n N + echoA n N K) := by
      rw [← haK]; ring
    rw [Real.norm_eq_abs, e, abs_mul]
    calc |N - K| * |Cc n N + echoA n N K| ≤ |N - K| * M := mul_le_mul_of_nonneg_left hb (abs_nonneg _)
      _ ≤ |N - K| * |M| := mul_le_mul_of_nonneg_left (le_abs_self M) (abs_nonneg _)
      _ = |M| * |N - K| := mul_comm _ _
  have h2 := hsq.sub (hR.div_const 2)
  have h3 : (fun N => Cc n N * (N - K) + Rj n N (echoA n N) K / 2 - Rj n N (echoA n N) K / 2) =
      fun N => Cc n N * (N - K) := by funext N; ring
  have h4 : (0 : ℝ) - DSS.EchoFreeZero.Rk n K / 2 = -(DSS.EchoFreeZero.Rk n K) / 2 := by ring
  rw [h3, h4] at h2
  exact h2

theorem wrong_normalFormData_Cc {n : ℝ} (hn : 1 < n) (h4 : n < 4) {k₀ : ℕ} (hk₀ : 1 ≤ k₀) :
    DSS.EchoFreeZero.NormalFormData n (Cc n) k₀ := by
  refine ⟨fun k hk => Cc_continuousOn_gap hn h4 (by omega), fun k hk => ?_⟩
  have hpole := pole_limit hn h4 (K := k) (by omega)
  refine ⟨1, 0, fun _ => 0, fun N => if N = k then -(DSS.EchoFreeZero.Rk n k) else 2 * (N - k) * Cc n N, one_pos, ?_, ?_,
    Filter.Eventually.of_forall fun _ => by simp, ?_⟩
  · rw [continuousAt_iff_punctured_nhds]
    have hq : (if (k : ℝ) = k then -(DSS.EchoFreeZero.Rk n k) else 2 * ((k : ℝ) - k) * Cc n k) =
        -(DSS.EchoFreeZero.Rk n k) := by simp
    rw [hq]
    have : Tendsto (fun N : ℝ => 2 * (N - k) * Cc n N) (𝓝[≠] (k : ℝ)) (𝓝 (-(DSS.EchoFreeZero.Rk n k))) := by
      have h := hpole.const_mul 2
      have e : (fun N : ℝ => 2 * (Cc n N * (N - k))) = fun N : ℝ => 2 * (N - k) * Cc n N := by funext N; ring
      have e2 : 2 * (-(DSS.EchoFreeZero.Rk n k) / 2) = -(DSS.EchoFreeZero.Rk n k) := by ring
      rw [e, e2] at h
      exact h
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with N hN
    have : N ≠ k := hN
    simp [this]
  · simp
  · filter_upwards [self_mem_nhdsWithin] with N hN
    have hNk : N ≠ k := hN
    have hτ : (k : ℝ) - N ≠ 0 := sub_ne_zero.2 (Ne.symm hNk)
    simp only [hNk, ↓reduceIte, Real.one_rpow, mul_zero, zero_sub, mul_one]
    field_simp
    ring

theorem wrong_echoFree_zeros_center {n : ℝ} {k₀ : ℕ} (h1 : 1 < n) (h4 : n < 4) (hk1 : 0 < k₀) (hk : 2 / (4 - n) < k₀) :
    ∃ N : ℕ → ℝ, StrictMono N ∧ Tendsto N atTop atTop ∧
      ∀ j : ℕ, Cc n (N j) = 0 ∧ ((k₀ + j : ℕ) : ℝ) < N j ∧ N j < ((k₀ + j : ℕ) : ℝ) + 1 :=
  DSS.EchoFreeZero.echoFree_zeros h1 h4 hk1 hk (normalFormData_Cc h1 h4 (by omega))

end

end DSS.EchoFreeUnif

