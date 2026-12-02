import DSS.Route3Sup

open Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior
open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs A al be facts A_sub1 A_sub2)

example (nu : ℝ) (p : ℂ) : (M3 (nu - 2) p).F2 nu 0 = -(I * p) / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp
  ring_nf
  simp
  ring

example (nu : ℝ) (p : ℂ) : (M3 nu p).F2 nu 1 = -(I * p) / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp
  ring_nf
  norm_num
  ring

example (nu : ℝ) (p : ℂ) : (M3 nu p).F2 nu 0 = I * p / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp
  ring_nf
  norm_num
  ring

example (nu : ℝ) (p : ℂ) : (M3 (nu + 2) p).F2 nu 1 = I * p / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp
  ring_nf
  simp
  ring
