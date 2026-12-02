"""Lean text of DSS/Route3SupCtl.lean: two controls per family (ctl_pts.py chose the rows and points).
Usage: python3 gen_ctl.py OUT.lean"""
import json
import sys
D = json.load(open(__file__.replace('gen_ctl.py', 'gen_fam.json')))
W = '(38221 / 10000) (38222 / 10000)'
# family: (group, k, mu text with nu := (NU : ℕ), d, c0, n - 4, failing row, nu, j, S' text, S' decimal, value)
C = [('m2', 'Minus', 2, 28, 23, 1000, 10 ** 6, '47 / 100', '0.47', '0.47609'),
     ('m0', 'Minus', 0, 12, 0, 1000, 10 ** 6, '9 / 10', '0.9', '0.90939'),
     ('z1', 'Zero', 1, 32, 28, 3, 10 ** 6, '101 / 100', '1.01', '1.01081'),
     ('z0', 'Zero', 0, 20, 14, 3, 10 ** 6, '91 / 100', '0.91', '0.91881'),
     ('p2', 'Plus', 2, 16, 12, 3, 10 ** 6, '104 / 100', '1.04', '1.04722'),
     ('p1', 'Plus', 1, 60, 56, 3, 10 ** 6, '257 / 100', '2.57', '2.57572')]
MU = {'Minus': '(((%d : ℕ) : ℝ) - 2)', 'Zero': '((%d : ℕ) : ℝ)', 'Plus': '(((%d : ℕ) : ℝ) + 2)'}
S = {'m2': '0.56383', 'm0': '0.92291', 'z1': '1.0454', 'z0': '0.953', 'p2': '1.1776', 'p1': '2.6324'}
out = ['''import DSS.Route3SupMinus
import DSS.Route3SupZero
import DSS.Route3SupPlus

/-!
# P6 route 3: controls for §10.2's six remaining sups (notes/P6_route3.md §10.2; #1135)

False statements proved false, two per family of `Route3SupMinus.lean`, `Route3SupZero.lean` and
`Route3SupPlus.lean`:
1. `control_cover_X`: the family's check fails on the grid with four rows and four columns fewer, from one failing
   row (`cover_false_of_row`, the row by `decide +kernel`).
2. `control_S_X`: the family's bound with S lowered to S′ fails at one natural point (ν, j) with p = 1, from the
   evaluator's lower side on the point's box (`Fam.bad_sound`) and the norm identity `norm_C_sq_X`.
-/

namespace DSS.Route3SupCtl

open Complex DSS.Route3 DSS.Route3Split DSS.Route3Interior DSS.Route3Sup DSS.Route3SupG
open DSS.Route3SupMinus DSS.Route3SupZero DSS.Route3SupPlus

/-- A cover with a failing row is false. -/
theorem cover_false_of_row (f : Fam) {n : ℕ} {w0 w1 : ℚ} {a : ℕ} (ha : a < n + 1)
    (h : rowOk f n w0 w1 a = false) : f.cover n w0 w1 = false := by
  rw [Bool.eq_false_iff] at h ⊢
  intro hc
  apply h
  simp only [Fam.cover, List.all_eq_true, List.mem_range] at hc
  simpa only [rowOk, List.all_eq_true, List.mem_range] using hc a ha
''']
A = out.append
for f, grp, k, n, row, nu, j, Sp, Spd, val in C:
    F = 'fam' + f.upper()[0] + f[1:]
    d = D[f]['d']
    c0 = D[f]['K0'] ** 2 // 1024
    m = n - 4
    mu = MU[grp] % nu
    nupow = '((%d : ℕ) : ℝ)' % nu if d == 1 else '((%d : ℕ) : ℝ) ^ %d' % (nu, d)
    A('/-! ## The family %s -/\n' % f)
    A('/-- The family %s\'s check fails on the %d × %d grid (row %d). -/' % (f, m + 1, m + 1, row))
    A('theorem control_cover_%s : %s.cover %d %s = false :=' % (f, F, m, W))
    A('  cover_false_of_row %s (a := %d) (by norm_num) (by decide +kernel)\n' % (F, row))
    A('/-- The family %s with S = %s. -/' % (f, Spd))
    A('def %sc : Fam := { %s with K := %d * (%s) ^ 2 }\n' % (F, F, c0, Sp))
    A('/-- The point ν = %d, j = %d as a box in s = 1/ν and u = ν/j. -/' % (nu, j))
    A('def box_%s : Box :=\n  ⟨1 / %d, 1 / %d, %d / %d, %d / %d, 38221 / 10000, 38222 / 10000⟩\n' % (f, nu, nu, nu, j, nu, j))
    A('theorem box_%s_bad : %sc.bad box_%s = true := by decide +kernel\n' % (f, F, f))
    A('/-- **Control:** j²‖C‖ ≤ %s|p|ν^%d fails for the family %s at ν = %d, j = %d, p = 1' % (Spd, d, f, nu, j))
    A('(there j²‖C‖/ν^%d = %s), so %s cannot be replaced by %s. -/' % (d, val, S[f], Spd))
    A('theorem control_S_%s :' % f)
    A('    ¬ ‖Cg (M3 %s (1 : ℝ)) ω (%d : ℕ) id %d (%d : ℕ)‖' % (mu, nu, k, j))
    A('      ≤ %s * |(1 : ℝ)| * %s / ((%d : ℕ) : ℝ) ^ 2 := by' % (Sp, nupow, j))
    A('  intro hle')
    A('  rw [show ((%d : ℕ) : ℂ) = (((%d : ℕ) : ℝ) : ℂ) from (Complex.ofReal_natCast _).symm] at hle' % (j, j))
    A('  have hn0 : (0 : ℝ) < ((%d : ℕ) : ℝ) := by norm_num' % nu)
    A('  have hj : (2 : ℝ) < ((%d : ℕ) : ℝ) := by norm_num' % j)
    A('  have hw : ω ≠ 0 := (lt_of_lt_of_le (by norm_num) Route3Sup.ω_ge).ne\'')
    A('  have hE := evP_pos_%s _ _ ω hn0 hj' % f)
    A('  have hsq := norm_C_sq_%s ((%d : ℕ) : ℝ) ((%d : ℕ) : ℝ) ω 1 (by norm_num) hj hw' % (f, nu, j))
    A('  have hmem : box_%s.mem (1 / ((%d : ℕ) : ℝ)) (((%d : ℕ) : ℝ) / ((%d : ℕ) : ℝ)) ω := by' % (f, nu, nu, j))
    A('    simp only [Box.mem, box_%s]' % f)
    A('    norm_num')
    A('    exact ⟨by linarith [Route3Sup.ω_ge], by linarith [Route3Sup.ω_le]⟩')
    A('  have hbad := %sc.bad_sound hmem box_%s_bad' % (F, f))
    A('  have hK : ((%sc.K : ℚ) : ℝ) = %d * (%s) ^ 2 := by' % (F, c0, Sp))
    A('    simp only [%sc]' % F)
    A('    push_cast')
    A('    ring')
    A('  have e1 : %sc.Fs = %s.Fs := rfl' % (F, F))
    A('  have e2 : %sc.nR = %s.nR := rfl' % (F, F))
    A('  have e3 : %sc.nI = %s.nI := rfl' % (F, F))
    A('  rw [hK, e1, e2, e3] at hbad')
    A('  have hsq\' := pow_le_pow_left₀ (norm_nonneg _) hle 2')
    A('  norm_num at hsq hsq\' hbad hE')
    A('  nlinarith [mul_le_mul_of_nonneg_right hsq\' (mul_pos (by norm_num : (0 : ℝ) < %d * %d ^ 4) hE).le]\n'
      % (c0, j))
A('end DSS.Route3SupCtl')
txt = '\n'.join(out) + '\n'
open(sys.argv[1], 'w').write(txt)
print('over 120:', [(i + 1, len(l)) for i, l in enumerate(txt.split('\n')) if len(l) > 120])
