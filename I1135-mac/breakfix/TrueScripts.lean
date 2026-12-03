import DSS


open Complex ComplexConjugate Filter Topology Set
open DSS.LemmaB51 (Phi wC w Qup Phi_upper Phi_up Phi_real wC_ofReal im_one_sub_inv_sq)

noncomputable section

namespace DSS.LemmaB8

theorem true_lemmaB81 {κ δ R : ℝ} (hκ : κ ∈ Ioo 0 (Real.pi / 4)) (hδ : δ ∈ Ioo 0 (1 / 4)) {x : ℂ}
    (hx : x ∈ Sig κ δ R) : MonotoneOn (fun τ => (Phi (Ppath κ x τ)).re) (Ioc 0 (plen κ x)) := by
  intro a ha b hb hab
  have hc := (cos_two_alpha hκ).le
  have hr := hx.1
  simp only
  unfold Ppath
  by_cases hbr : b ≤ ‖x‖
  · rw [ite_eq_left (hab.trans hbr), ite_eq_left hbr, re_Phi_pol (show (0 : ℝ) ≤ a by linarith [ha.1]),
      re_Phi_pol (show (0 : ℝ) ≤ b by linarith [hb.1])]
    exact ray_mono hc ha.1 hab
  · rw [ite_eq_right hbr, re_Phi_pol hr.le]
    have hb2 := hb.2
    unfold plen at hb2
    have hQb := Q_pos_of_mem hκ hδ.1 (arc_mem hκ hx (ψ := alpha κ - (b - ‖x‖)) (by linarith)
      (by linarith))
    have hψ0 : 0 ≤ alpha κ - (b - ‖x‖) := by linarith [hx.2.2.1]
    have hα2 := alpha_lt hκ
    by_cases har : a ≤ ‖x‖
    · rw [ite_eq_left har, re_Phi_pol (show (0 : ℝ) ≤ a by linarith [ha.1])]
      exact (ray_mono hc ha.1 har).trans (arc_anti hψ0 (by linarith) hα2.le hQb)
    · rw [ite_eq_right har, re_Phi_pol hr.le]
      exact arc_anti hψ0 (by linarith) (by linarith) hQb

theorem true_lemmaB81_log {κ δ R : ℝ} {x : ℂ} (hx : x ∈ Sig κ δ R) :
    MonotoneOn (fun τ => (log (Ppath κ x τ)).re) (Ioc 0 (plen κ x)) := by
  intro a ha b hb hab
  have hr := hx.1
  simp only [log_re]
  unfold Ppath
  apply Real.log_le_log
  · split_ifs
    · rw [norm_pol (show (0 : ℝ) ≤ a by linarith [ha.1])]; exact ha.1
    · rw [norm_pol hr.le]; exact hr
  · split_ifs with h1 h2 h2
    · rw [norm_pol (show (0 : ℝ) ≤ a by linarith [ha.1]), norm_pol (show (0 : ℝ) ≤ b by linarith [hb.1])]; exact hab
    · rw [norm_pol (show (0 : ℝ) ≤ a by linarith [ha.1]), norm_pol hr.le]; exact h1
    · exact absurd (lt_of_not_ge h1) (not_lt.2 (hab.trans h2))
    · simp only [norm_pol hr.le, le_rfl]

end DSS.LemmaB8

#print axioms DSS.LemmaB8.true_lemmaB81
#print axioms DSS.LemmaB8.true_lemmaB81_log
