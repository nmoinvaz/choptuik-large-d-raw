import Mathlib

namespace DSS.Route3SupT5

/-- A monomial c s^a u^b w^e, as (c, a, b, e). -/
abbrev Mono := ℤ × ℕ × ℕ × ℕ

/-- A box [s0, s1] × [u0, u1] × [w0, w1] with rational ends. -/
structure Box where
  s0 : ℚ
  s1 : ℚ
  u0 : ℚ
  u1 : ℚ
  w0 : ℚ
  w1 : ℚ

def Box.loM (B : Box) (m : Mono) : ℚ := B.s0 ^ m.2.1 * B.u0 ^ m.2.2.1 * B.w0 ^ m.2.2.2

def Box.hiM (B : Box) (m : Mono) : ℚ := B.s1 ^ m.2.1 * B.u1 ^ m.2.2.1 * B.w1 ^ m.2.2.2

def hiB (B : Box) : List Mono → ℚ
  | [] => 0
  | m :: P => (if 0 ≤ m.1 then (m.1 : ℚ) * B.hiM m else (m.1 : ℚ) * B.loM m) + hiB B P

def loB (B : Box) : List Mono → ℚ
  | [] => 0
  | m :: P => (if 0 ≤ m.1 then (m.1 : ℚ) * B.loM m else (m.1 : ℚ) * B.hiM m) + loB B P

def loP (B : Box) : List (List Mono) → ℚ
  | [] => 1
  | F :: Fs => loB B F * loP B Fs

def posP (B : Box) : List (List Mono) → Bool
  | [] => true
  | F :: Fs => decide (0 ≤ loB B F) && posP B Fs

def sqB (lo hi : ℚ) : ℚ := max (lo ^ 2) (hi ^ 2)

structure Fam where
  nR : List Mono
  nI : List Mono
  Fs : List (List Mono)
  K : ℚ

def Fam.ok (f : Fam) (B : Box) : Bool :=
  decide (0 ≤ f.K) && posP B f.Fs &&
    decide (sqB (loB B f.nR) (hiB B f.nR) + sqB (loB B f.nI) (hiB B f.nI) ≤ f.K * loP B f.Fs)

def grid (n : ℕ) (w0 w1 : ℚ) (a c : ℕ) : Box :=
  ⟨a / (3 * n), (a + 1) / (3 * n), c / (2 * n), (c + 1) / (2 * n), w0, w1⟩

def Fam.cover (f : Fam) (n : ℕ) (w0 w1 : ℚ) : Bool :=
  (List.range (n + 1)).all fun a => (List.range (n + 1)).all fun c => f.ok (grid n w0 w1 a c)

def famNu : Fam where
  nR := [(-8, 3, 2, 2), (-4, 3, 2, 0), (-13, 2, 3, 2), (60, 2, 1, 0), (46, 1, 2, 2), (8, 1, 0, 2), (-56, 1, 0, 0),
    (2, 0, 3, 4), (-24, 0, 1, 2)]
  nI := [(-6, 3, 3, 1), (56, 2, 2, 1), (9, 1, 3, 3), (4, 1, 1, 3), (-84, 1, 1, 1), (-12, 0, 2, 3), (16, 0, 0, 1)]
  Fs := [[(1, 0, 2, 2), (4, 0, 0, 0)], [(1, 2, 2, 0), (-4, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)],
    [(1, 2, 2, 0), (4, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)], [(4, 2, 2, 0), (-8, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)],
    [(4, 2, 2, 0), (8, 1, 1, 0), (1, 0, 2, 2), (4, 0, 0, 0)]]
  K := 4 * (11028 / 10000) ^ 2

def Fam.row (f : Fam) (n : ℕ) (w0 w1 : ℚ) (a : ℕ) : Bool :=
  (List.range (n + 1)).all fun c => f.ok (grid n w0 w1 a c)

theorem row47_0 : famNu.row 47 (38221 / 10000) (38222 / 10000) 0 = true := by decide +kernel
theorem row47_1 : famNu.row 47 (38221 / 10000) (38222 / 10000) 1 = true := by decide +kernel
theorem row47_2 : famNu.row 47 (38221 / 10000) (38222 / 10000) 2 = true := by decide +kernel
theorem row47_3 : famNu.row 47 (38221 / 10000) (38222 / 10000) 3 = true := by decide +kernel
theorem row47_4 : famNu.row 47 (38221 / 10000) (38222 / 10000) 4 = true := by decide +kernel
theorem row47_5 : famNu.row 47 (38221 / 10000) (38222 / 10000) 5 = true := by decide +kernel
theorem row47_6 : famNu.row 47 (38221 / 10000) (38222 / 10000) 6 = true := by decide +kernel
theorem row47_7 : famNu.row 47 (38221 / 10000) (38222 / 10000) 7 = true := by decide +kernel
theorem row47_8 : famNu.row 47 (38221 / 10000) (38222 / 10000) 8 = true := by decide +kernel
theorem row47_9 : famNu.row 47 (38221 / 10000) (38222 / 10000) 9 = true := by decide +kernel
theorem row47_10 : famNu.row 47 (38221 / 10000) (38222 / 10000) 10 = true := by decide +kernel
theorem row47_11 : famNu.row 47 (38221 / 10000) (38222 / 10000) 11 = true := by decide +kernel
theorem row47_12 : famNu.row 47 (38221 / 10000) (38222 / 10000) 12 = true := by decide +kernel
theorem row47_13 : famNu.row 47 (38221 / 10000) (38222 / 10000) 13 = true := by decide +kernel
theorem row47_14 : famNu.row 47 (38221 / 10000) (38222 / 10000) 14 = true := by decide +kernel
theorem row47_15 : famNu.row 47 (38221 / 10000) (38222 / 10000) 15 = true := by decide +kernel
theorem row47_16 : famNu.row 47 (38221 / 10000) (38222 / 10000) 16 = true := by decide +kernel
theorem row47_17 : famNu.row 47 (38221 / 10000) (38222 / 10000) 17 = true := by decide +kernel
theorem row47_18 : famNu.row 47 (38221 / 10000) (38222 / 10000) 18 = true := by decide +kernel
theorem row47_19 : famNu.row 47 (38221 / 10000) (38222 / 10000) 19 = true := by decide +kernel
theorem row47_20 : famNu.row 47 (38221 / 10000) (38222 / 10000) 20 = true := by decide +kernel
theorem row47_21 : famNu.row 47 (38221 / 10000) (38222 / 10000) 21 = true := by decide +kernel
theorem row47_22 : famNu.row 47 (38221 / 10000) (38222 / 10000) 22 = true := by decide +kernel
theorem row47_23 : famNu.row 47 (38221 / 10000) (38222 / 10000) 23 = true := by decide +kernel
theorem row47_24 : famNu.row 47 (38221 / 10000) (38222 / 10000) 24 = true := by decide +kernel
theorem row47_25 : famNu.row 47 (38221 / 10000) (38222 / 10000) 25 = true := by decide +kernel
theorem row47_26 : famNu.row 47 (38221 / 10000) (38222 / 10000) 26 = true := by decide +kernel
theorem row47_27 : famNu.row 47 (38221 / 10000) (38222 / 10000) 27 = true := by decide +kernel
theorem row47_28 : famNu.row 47 (38221 / 10000) (38222 / 10000) 28 = true := by decide +kernel
theorem row47_29 : famNu.row 47 (38221 / 10000) (38222 / 10000) 29 = true := by decide +kernel
theorem row47_30 : famNu.row 47 (38221 / 10000) (38222 / 10000) 30 = true := by decide +kernel
theorem row47_31 : famNu.row 47 (38221 / 10000) (38222 / 10000) 31 = true := by decide +kernel
theorem row47_32 : famNu.row 47 (38221 / 10000) (38222 / 10000) 32 = true := by decide +kernel
theorem row47_33 : famNu.row 47 (38221 / 10000) (38222 / 10000) 33 = true := by decide +kernel
theorem row47_34 : famNu.row 47 (38221 / 10000) (38222 / 10000) 34 = true := by decide +kernel
theorem row47_35 : famNu.row 47 (38221 / 10000) (38222 / 10000) 35 = true := by decide +kernel
theorem row47_36 : famNu.row 47 (38221 / 10000) (38222 / 10000) 36 = true := by decide +kernel
theorem row47_37 : famNu.row 47 (38221 / 10000) (38222 / 10000) 37 = true := by decide +kernel
theorem row47_38 : famNu.row 47 (38221 / 10000) (38222 / 10000) 38 = true := by decide +kernel
theorem row47_39 : famNu.row 47 (38221 / 10000) (38222 / 10000) 39 = true := by decide +kernel
theorem row47_40 : famNu.row 47 (38221 / 10000) (38222 / 10000) 40 = true := by decide +kernel
theorem row47_41 : famNu.row 47 (38221 / 10000) (38222 / 10000) 41 = true := by decide +kernel
theorem row47_42 : famNu.row 47 (38221 / 10000) (38222 / 10000) 42 = true := by decide +kernel
theorem row47_43 : famNu.row 47 (38221 / 10000) (38222 / 10000) 43 = true := by decide +kernel
theorem row47_44 : famNu.row 47 (38221 / 10000) (38222 / 10000) 44 = true := by decide +kernel
theorem row47_45 : famNu.row 47 (38221 / 10000) (38222 / 10000) 45 = true := by decide +kernel
theorem row47_46 : famNu.row 47 (38221 / 10000) (38222 / 10000) 46 = true := by decide +kernel
theorem row47_47 : famNu.row 47 (38221 / 10000) (38222 / 10000) 47 = true := by decide +kernel

end DSS.Route3SupT5
