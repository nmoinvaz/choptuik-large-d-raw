import DSS.Route3W

namespace DSS.Route3SupTest

open Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior
open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs A al be facts A_sub1 A_sub2)

noncomputable section

theorem F2_zero (nu : ℝ) (p : ℂ) : (M3 nu p).F2 nu 2 = 1 / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp

theorem Cg_zero_nu (w nu : ℝ) (p J : ℂ) :
    Cg (M3 nu p) w nu id 2 J = near w nu 1 (-1) nu (-I) I p J + near w nu (-1) 1 nu I (-I) p J
      + far w nu (-I) p I J + far w nu I p (-I) J + far w nu p (-I) I J + far w nu p I (-I) J
      + single w nu nu 1 1 (1 / 2) p J := by
  have hF := F2_zero nu p
  simp only [Cg, Fin.sum_univ_three, adm_M3, trip_zero, hF]
  simp [M3, lab, amp]
  ring

def PfC (J nu w p : ℂ) : ℂ :=
    32 * J ^ 4 * nu ^ 2 * I ^ 2 * p + 32 * J ^ 4 * nu ^ 2 * p + 48 * J ^ 3 * nu ^ 3 * w * I ^ 3 * p
    + 64 * J ^ 3 * nu ^ 3 * w * I * p + 8 * J ^ 3 * nu ^ 2 * w ^ 2 * I ^ 4 * p + 32 * J ^ 3 * nu ^ 2 * I ^ 2 * p
    - 24 * J ^ 3 * nu ^ 2 * p + 24 * J ^ 2 * nu ^ 4 * w ^ 2 * I ^ 4 * p + 48 * J ^ 2 * nu ^ 4 * w ^ 2 * I ^ 2 * p
    + 4 * J ^ 2 * nu ^ 3 * w ^ 3 * I ^ 5 * p + 48 * J ^ 2 * nu ^ 3 * w * I ^ 3 * p - 36 * J ^ 2 * nu ^ 3 * w * I * p
    - 80 * J ^ 2 * nu ^ 2 * I ^ 2 * p - 20 * J ^ 2 * nu ^ 2 * p + 4 * J * nu ^ 5 * w ^ 3 * I ^ 5 * p
    + 16 * J * nu ^ 5 * w ^ 3 * I ^ 3 * p + 28 * J * nu ^ 4 * w ^ 2 * I ^ 4 * p
    - 18 * J * nu ^ 4 * w ^ 2 * I ^ 2 * p - 76 * J * nu ^ 3 * w * I ^ 3 * p - 20 * J * nu ^ 3 * w * I * p
    - 8 * J * nu ^ 2 * w ^ 2 * I ^ 4 * p + 16 * J * nu ^ 2 * I ^ 2 * p + 12 * J * nu ^ 2 * p
    + 2 * nu ^ 6 * w ^ 4 * I ^ 4 * p + 6 * nu ^ 5 * w ^ 3 * I ^ 5 * p - 3 * nu ^ 5 * w ^ 3 * I ^ 3 * p
    - 18 * nu ^ 4 * w ^ 2 * I ^ 4 * p - 5 * nu ^ 4 * w ^ 2 * I ^ 2 * p + 12 * nu ^ 3 * w * I ^ 3 * p
    + 6 * nu ^ 3 * w * I * p

def qC (J nu w p : ℂ) : ℂ :=
    32 * J ^ 4 * nu ^ 2 * p + 48 * J ^ 3 * nu ^ 3 * w * I * p + 8 * J ^ 3 * nu ^ 2 * w ^ 2 * I ^ 2 * p
    - 8 * J ^ 3 * nu ^ 2 * w ^ 2 * p + 32 * J ^ 3 * nu ^ 2 * p + 24 * J ^ 2 * nu ^ 4 * w ^ 2 * I ^ 2 * p
    + 24 * J ^ 2 * nu ^ 4 * w ^ 2 * p + 4 * J ^ 2 * nu ^ 3 * w ^ 3 * I ^ 3 * p - 4 * J ^ 2 * nu ^ 3 * w ^ 3 * I * p
    + 48 * J ^ 2 * nu ^ 3 * w * I * p - 80 * J ^ 2 * nu ^ 2 * p + 4 * J * nu ^ 5 * w ^ 3 * I ^ 3 * p
    + 12 * J * nu ^ 5 * w ^ 3 * I * p + 28 * J * nu ^ 4 * w ^ 2 * I ^ 2 * p - 46 * J * nu ^ 4 * w ^ 2 * p
    - 76 * J * nu ^ 3 * w * I * p - 8 * J * nu ^ 2 * w ^ 2 * I ^ 2 * p + 8 * J * nu ^ 2 * w ^ 2 * p
    + 16 * J * nu ^ 2 * p + 2 * nu ^ 6 * w ^ 4 * I ^ 2 * p - 2 * nu ^ 6 * w ^ 4 * p + 6 * nu ^ 5 * w ^ 3 * I ^ 3 * p
    - 9 * nu ^ 5 * w ^ 3 * I * p - 18 * nu ^ 4 * w ^ 2 * I ^ 2 * p + 13 * nu ^ 4 * w ^ 2 * p
    + 12 * nu ^ 3 * w * I * p

def PRr (j nu w : ℝ) : ℝ :=
    8 * j ^ 3 * nu ^ 2 * w ^ 2 - 56 * j ^ 3 * nu ^ 2 - 24 * j ^ 2 * nu ^ 4 * w ^ 2 + 60 * j ^ 2 * nu ^ 2
    + 46 * j * nu ^ 4 * w ^ 2 - 8 * j * nu ^ 2 * w ^ 2 - 4 * j * nu ^ 2 + 2 * nu ^ 6 * w ^ 4 - 13 * nu ^ 4 * w ^ 2

def PIr (j nu w : ℝ) : ℝ :=
    16 * j ^ 3 * nu ^ 3 * w + 4 * j ^ 2 * nu ^ 3 * w ^ 3 - 84 * j ^ 2 * nu ^ 3 * w - 12 * j * nu ^ 5 * w ^ 3
    + 56 * j * nu ^ 3 * w + 9 * nu ^ 5 * w ^ 3 - 6 * nu ^ 3 * w

/-- The five linear factors 2j + c + iνω, c = 0, −1, 1, −2, 2. -/
def Qc (J nu w : ℂ) : ℂ :=
  2 * nu ^ 2 * ((2 * J + I * nu * w) * (2 * J - 1 + I * nu * w) * (2 * J + 1 + I * nu * w)
    * (2 * J - 2 + I * nu * w) * (2 * J + 2 + I * nu * w))

theorem Cg_mul (w nu : ℝ) (p : ℂ) {j : ℝ} (hj : 2 < j) :
    Cg (M3 nu p) w nu id 2 (j : ℂ) * Qc j nu w = PfC j nu w p := by
  obtain ⟨e0, e1, e2, e3, e4, e5, e6, e7, e8⟩ := facts w nu nu hj
  rw [Cg_zero_nu]
  simp only [near, far, single, r0, r1, r2, Route3Cancel.cj, sub_self, ↓reduceIte, A_sub1, A_sub2]
  simp only [A]
  field_simp
  simp only [al, be, T1, Qc, PfC]
  ring

theorem Pf_split (j nu w : ℝ) (p : ℂ) :
    PfC j nu w p = p * ((PRr j nu w : ℂ) + I * (PIr j nu w : ℂ)) := by
  have h : PfC j nu w p - p * ((PRr j nu w : ℂ) + I * (PIr j nu w : ℂ))
      = qC j nu w p * (I ^ 2 + 1) := by
    simp only [PfC, PRr, PIr, qC]; push_cast; ring
  rw [I_sq] at h
  linear_combination h

end

end DSS.Route3SupTest
