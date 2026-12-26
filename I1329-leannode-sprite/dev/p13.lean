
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

