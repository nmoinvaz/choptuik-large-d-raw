import DSS.Route3W

namespace DSS.Route3SupTest

open Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior
open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs A al be facts A_sub1 A_sub2)

noncomputable section

theorem F2_zero (nu : ℝ) (p : ℂ) : (M3 nu p).F2 nu 2 = 1 / 2 := by
  simp only [Inputs.F2, M3, Fin.sum_univ_three, lab, amp, deg]
  simp
  norm_num

theorem Cg_zero_nu (w nu : ℝ) (p J : ℂ) :
    Cg (M3 nu p) w nu id 2 J = near w nu 1 (-1) nu (-I) I p J + near w nu (-1) 1 nu I (-I) p J
      + far w nu (-I) p I J + far w nu I p (-I) J + far w nu p (-I) I J + far w nu p I (-I) J
      + single w nu nu 1 1 (1 / 2) p J := by
  have hF := F2_zero nu p
  simp only [Cg, Fin.sum_univ_three, adm_M3, trip_zero, hF]
  simp [M3, lab, amp]
  ring

def Pab (J a b i w p : ℂ) : ℂ :=
    (1 / 2) * J ^ 4 * i ^ 2 * p + (1 / 2) * J ^ 4 * p + (1 / 2) * J ^ 3 * a * i ^ 2 * p + (3 / 4) * J ^ 3 * a * p
    + J ^ 3 * b * i ^ 2 * p + (5 / 4) * J ^ 3 * b * p - (1 / 8) * J ^ 3 * i ^ 2 * w ^ 2 * p
    - (3 / 4) * J ^ 3 * i ^ 2 * p - 2 * J ^ 3 * p + (1 / 4) * J ^ 2 * a ^ 2 * p + J ^ 2 * a * b * i ^ 2 * p
    + (7 / 4) * J ^ 2 * a * b * p - (1 / 2) * J ^ 2 * a * i ^ 2 * p - (5 / 2) * J ^ 2 * a * p
    + (1 / 2) * J ^ 2 * b ^ 2 * i ^ 2 * p + J ^ 2 * b ^ 2 * p - (1 / 8) * J ^ 2 * b * i ^ 2 * w ^ 2 * p
    - (1 / 2) * J ^ 2 * b * i ^ 2 * p - (7 / 2) * J ^ 2 * b * p + (1 / 8) * J ^ 2 * i ^ 2 * w ^ 2 * p
    - (3 / 2) * J ^ 2 * i ^ 2 * p + (5 / 2) * J ^ 2 * p + (1 / 2) * J * a ^ 2 * b * p - (3 / 4) * J * a ^ 2 * p
    + (1 / 2) * J * a * b ^ 2 * i ^ 2 * p + (5 / 4) * J * a * b ^ 2 * p + (1 / 4) * J * a * b * i ^ 2 * p
    - (7 / 2) * J * a * b * p - (7 / 4) * J * a * i ^ 2 * p + (9 / 4) * J * a * p + (1 / 4) * J * b ^ 3 * p
    + (1 / 4) * J * b ^ 2 * i ^ 2 * p - (7 / 4) * J * b ^ 2 * p - (5 / 2) * J * b * i ^ 2 * p + (11 / 4) * J * b * p
    + (1 / 8) * J * i ^ 2 * w ^ 2 * p + 3 * J * i ^ 2 * p - J * p + (1 / 4) * a ^ 2 * b ^ 2 * p
    - (3 / 4) * a ^ 2 * b * p + (1 / 2) * a ^ 2 * p + (1 / 4) * a * b ^ 3 * p + (3 / 4) * a * b ^ 2 * i ^ 2 * p
    - a * b ^ 2 * p - (9 / 4) * a * b * i ^ 2 * p + (5 / 4) * a * b * p + (3 / 2) * a * i ^ 2 * p - (1 / 2) * a * p
    - (1 / 4) * b ^ 3 * p - (3 / 4) * b ^ 2 * i ^ 2 * p + (3 / 4) * b ^ 2 * p + (9 / 4) * b * i ^ 2 * p
    - (1 / 2) * b * p - (3 / 2) * i ^ 2 * p

def PRg {R : Type*} [CommRing R] (j nu w : R) : R :=
    8 * j ^ 3 * nu ^ 2 * w ^ 2 - 56 * j ^ 3 * nu ^ 2 - 24 * j ^ 2 * nu ^ 4 * w ^ 2 + 60 * j ^ 2 * nu ^ 2
    + 46 * j * nu ^ 4 * w ^ 2 - 8 * j * nu ^ 2 * w ^ 2 - 4 * j * nu ^ 2 + 2 * nu ^ 6 * w ^ 4 - 13 * nu ^ 4 * w ^ 2

def PIg {R : Type*} [CommRing R] (j nu w : R) : R :=
    16 * j ^ 3 * nu ^ 3 * w + 4 * j ^ 2 * nu ^ 3 * w ^ 3 - 84 * j ^ 2 * nu ^ 3 * w - 12 * j * nu ^ 5 * w ^ 3
    + 56 * j * nu ^ 3 * w + 9 * nu ^ 5 * w ^ 3 - 6 * nu ^ 3 * w

theorem T1_sum (w : ℝ) : T1 w (-1) + T1 w 1 = 1 - (w : ℂ) ^ 2 / 2 := by
  simp only [T1, al, be]
  push_cast
  linear_combination ((w : ℂ) ^ 2 / 2) * I_sq

theorem Cg_ab (w nu : ℝ) (p : ℂ) {j : ℝ} (hj : 2 < j) :
    Cg (M3 nu p) w nu id 2 (j : ℂ) * (((j : ℂ) + al w nu) * ((j : ℂ) + be w nu) * ((j : ℂ) + (al w nu - 1))
      * ((j : ℂ) + (be w nu - 1)) * ((j : ℂ) + (be w nu - 2))) = Pab j (al w nu) (be w nu) I w p := by
  obtain ⟨e0, e1, e2, e3, e4, e5, e6, e7, e8⟩ := facts w nu nu hj
  have k1 : 2 * (j : ℂ) - 1 + I * nu * w = 2 * ((j : ℂ) + (al w nu - 1)) := by simp only [al]; ring
  have k2 : 2 * (j : ℂ) + 2 + I * nu * w = 2 * ((j : ℂ) + be w nu) := by simp only [be]; ring
  have k3 : 2 * (j : ℂ) - 3 + I * nu * w = 2 * ((j : ℂ) + (al w nu - 2)) := by simp only [al]; ring
  have hT := T1_sum w
  have hT' : T1 w 1 + T1 w (-1) = 1 - (w : ℂ) ^ 2 / 2 := by rw [add_comm]; exact hT
  rw [Cg_zero_nu]
  simp only [near, far, single, r0, r1, r2, Route3Cancel.cj, sub_self, eq_self_iff_true, if_true, ↓reduceIte,
    A_sub1, A_sub2]
  simp only [A, k1, k2, k3, hT, hT', Pab]
  clear k1 k2 k3 hT hT'
  generalize al w nu = a at e3 e5 e7 ⊢
  generalize be w nu = b at e4 e6 e8 ⊢
  generalize I = i
  field_simp
  ring

theorem Pab_red (J nu w p : ℂ) :
    64 * nu ^ 2 * Pab J ((1 + I * nu * w) / 2) ((2 + I * nu * w) / 2) I w p
      = p * (PRg J nu w + I * PIg J nu w) := by
  simp only [Pab, PRg, PIg]
  linear_combination (
      32 * J ^ 4 * nu ^ 2 * p + 48 * J ^ 3 * nu ^ 3 * w * I * p - 8 * J ^ 3 * nu ^ 2 * w ^ 2 * p
      + 32 * J ^ 3 * nu ^ 2 * p + 24 * J ^ 2 * nu ^ 4 * w ^ 2 * I ^ 2 * p + 24 * J ^ 2 * nu ^ 4 * w ^ 2 * p
      - 4 * J ^ 2 * nu ^ 3 * w ^ 3 * I * p + 48 * J ^ 2 * nu ^ 3 * w * I * p - 80 * J ^ 2 * nu ^ 2 * p
      + 4 * J * nu ^ 5 * w ^ 3 * I ^ 3 * p + 12 * J * nu ^ 5 * w ^ 3 * I * p + 28 * J * nu ^ 4 * w ^ 2 * I ^ 2 * p
      - 46 * J * nu ^ 4 * w ^ 2 * p - 76 * J * nu ^ 3 * w * I * p + 8 * J * nu ^ 2 * w ^ 2 * p + 16 * J * nu ^ 2 * p
      + 2 * nu ^ 6 * w ^ 4 * I ^ 2 * p - 2 * nu ^ 6 * w ^ 4 * p + 6 * nu ^ 5 * w ^ 3 * I ^ 3 * p
      - 9 * nu ^ 5 * w ^ 3 * I * p - 18 * nu ^ 4 * w ^ 2 * I ^ 2 * p + 13 * nu ^ 4 * w ^ 2 * p
      + 12 * nu ^ 3 * w * I * p) * I_sq

end

end DSS.Route3SupTest
