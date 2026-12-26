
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

