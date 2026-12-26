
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

end

end DSS.EchoFreeUnif
