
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

