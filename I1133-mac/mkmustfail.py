"""Assemble lean/review/MustFail1133.lean: each true theorem's statement and proof script copied from
DSS/FactoredBand1.lean, with one break in the statement. Run from lean/."""
import sys
src = open("DSS/FactoredBand1.lean").read()

def block(name):
    i = src.index(f"\ntheorem {name} ") + 1
    j = src.index("\n\n", i)
    return src[i:j]

cases = [  # (true theorem, new name, old text, new text, doc)
    ("hasDerivAt_EN", "wrong_EN", "(EN a N t * (N / (t * (1 - t))))", "(EN a N t * (N / t))",
     "The log-derivative of E_N with N/t in place of N/(t (1 − t))."),
    ("hasDerivAt_ENr", "wrong_ENr", "(ENr a N t * (N / (t * (1 - t))))", "(ENr a N t * (N / t))",
     "The same for real N."),
    ("conj_EN", "wrong_conj", "EN a N t * opLE N α β γ f i t θ", "EN a N t * opLs (fun s => N / s) α β γ f i t θ",
     "The conjugation with ∂_t + N/t in place of ∂_t + N/(t (1 − t))."),
    ("conj_ENr", "wrong_conjr", "= ENr a N t * opLs (fun s => N / (s * (1 - s))) α β γ f i t θ",
     "= ENr a N t * opLs (fun s => N / s) α β γ f i t θ",
     "The conjugation for real N with ∂_t + N/t."),
    ("eps_part_EN", "wrong_eps", "(EN a N t * opLE N (fun", "(EN a N t * opLs (fun s => N / s) (fun",
     "The ε¹ part of a nonlinear row with ∂_t + N/t in L_E."),
    ("split_map", "wrong_map_pow", "      (1 + a) ^ N * ∑ i ∈ range (j + 1), b i * ((N + j - i - 1).choose (j - i) : ℝ)",
     "      (1 + a) ^ (N - 1) * ∑ i ∈ range (j + 1), b i * ((N + j - i - 1).choose (j - i) : ℝ)",
     "The split's map with (1 + a)^(N − 1) in place of (1 + a)^N."),
    ("split_map", "wrong_map_binom", "b i * ((N + j - i - 1).choose (j - i) : ℝ)", "b i * ((N + j - i).choose (j - i) : ℝ)",
     "The split's map with the binomial index shifted, C(N + j − i, j − i)."),
    ("split_inv", "wrong_inv_sign", "      (-1) ^ l * (N.choose l : ℝ) * coeff", "      (N.choose l : ℝ) * coeff",
     "The split's inverse with the sign (−1)^l dropped."),
    ("split_b0", "wrong_b0", "/ (1 + a) ^ N := by", "/ (1 + a) ^ (N - 1) := by",
     "The corollary with (1 + a)^(N − 1) in place of (1 + a)^N."),
]
out = ['import DSS', '', '/-!',
 f'#1133: {len(cases)} mutated statements under the proof scripts of the true ones in `DSS/FactoredBand1.lean`.',
 'This file must NOT compile. From `lean/`:', '',
 f'    lake env lean review/MustFail1133.lean      -- exit 1, with {len(cases)} errors', '',
 'It shows that those proof scripts do not close a false goal. Each mutation is also proved false at a rational',
 'point there (the `_control` theorems). Made by the scratch script `mkmustfail.py`, which copies each true',
 'theorem and changes only its statement.', '-/', '',
 'namespace DSS.Review1133', '', 'open Finset PowerSeries DSS.FactoredBand1', '',
 'variable {R K : Type*} [Fintype K]', '']
for name, new, a, b, doc in cases:
    blk = block(name)
    assert blk.count(a) == 1, (name, a)
    blk = blk.replace(a, b).replace(f"theorem {name} ", f"theorem {new} ", 1)
    out += [f"/-- {doc} -/", blk, ""]
out += ["end DSS.Review1133", ""]
open("review/MustFail1133.lean", "w").write("\n".join(out))
print(len(cases), "cases")
