import Mathlib

namespace DSS.Route3SupT4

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

end DSS.Route3SupT4
