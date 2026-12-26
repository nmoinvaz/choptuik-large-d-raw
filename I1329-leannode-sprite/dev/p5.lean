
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

