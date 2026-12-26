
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
