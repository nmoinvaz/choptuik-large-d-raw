"""Write review/MustFail1135zj.lean: theorems of DSS/Route3Sup.lean (controls excepted) copied with one change
to their statements, under their own proof scripts. Run from lean/:
python3 scratch1135/route3c/mkmustfail1135zj.py N_ERRORS
The points named in the docstrings are checked by scratch1135/route3c/check_c.py (part 4, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Route3Sup.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |section |variable |open |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, i = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    elif len(head) > 120:
        k = max(head.rfind(" (", 0, 120), head.rfind(" {", 0, 120))
        b = head[:k] + "\n    " + head[k + 1:] + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


C = " (check_c.py, part 4)"
UB = "the box [0, 1]³ and the monomial s"
MUTS = [
    ("famNu_cover", "famNu.cover 24", "famNu.cover 12",
     "13 × 13 boxes in place of 25 × 25: false, a box of that grid fails `Fam.ok`" + C + "."),
    ("loM_le", "(B.loM m : ℝ) ≤", "(B.hiM m : ℝ) ≤",
     "the upper corner in place of the lower: false at " + UB + " at s = 0, where hiM = 1" + C + "."),
    ("le_hiM", "≤ (B.hiM m : ℝ)", "≤ (B.loM m : ℝ)",
     "the lower corner in place of the upper: false at " + UB + " at s = 1, where loM = 0" + C + "."),
    ("ev_le_hiB", "≤ (hiB B P : ℝ)", "≤ (loB B P : ℝ)",
     "loB in place of hiB: false at " + UB + " at s = 1, where loB = 0" + C + "."),
    ("loB_le_ev", "(loB B P : ℝ) ≤", "(hiB B P : ℝ) ≤",
     "hiB in place of loB: false at " + UB + " at s = 0, where hiB = 1" + C + "."),
    ("sq_le_sqB", "≤ (sqB lo hi : ℝ)", "≤ (sqLo lo hi : ℝ)",
     "sqLo in place of sqB: false at lo = −1, hi = x = 1, where sqLo = 0" + C + "."),
    ("sqLo_le_sq", "(sqLo lo hi : ℝ) ≤", "(sqB lo hi : ℝ) ≤",
     "sqB in place of sqLo: false at lo = −1, hi = 1, x = 0, where sqB = 1" + C + "."),
    ("loP_le_evP", "(loP B Fs : ℝ) ≤ evP", "(hiP B Fs : ℝ) ≤ evP",
     "hiP in place of loP: false at " + UB + " as the one factor, at s = 0, where hiP = 1" + C + "."),
    ("evP_le_hiP", "≤ (hiP B Fs : ℝ)", "≤ (loP B Fs : ℝ)",
     "loP in place of hiP: false at " + UB + " as the one factor, at s = 1, where loP = 0" + C + "."),
    ("Fam.ok_sound", "≤ (f.K : ℝ) * evP s u w f.Fs", "< (f.K : ℝ) * evP s u w f.Fs",
     "< in place of ≤: false for the family with no terms and K = 0, where both sides are 0" + C + "."),
    ("Fam.bad_sound", "(f.K : ℝ) * evP s u w f.Fs <", "(f.K : ℝ) * evP s u w f.Fs + 1 <",
     "K∏F + 1 in place of K∏F: false for n_R = 1, n_I = 0, no factors, K = 0, where 1 < 1 is claimed" + C + "."),
    ("Fam.cover_sound", "(hs1 : s ≤ 1 / 3)", "(hs1 : s ≤ 1)",
     "s ≤ 1 in place of s ≤ 1/3: false for n_R = s, K = 4/9, no factors, n = 1, w0 = w1 = 0, where the cover passes "
     "and s = 1 gives 1 ≤ 4/9" + C + "."),
    ("F2_zero", "= 1 / 2", "= 1",
     "1 in place of 1/2: false, F2 = 1/2 at ν = 3, p = 1" + C + "."),
    ("Cg_zero_nu", "(1 / 2) p J", "1 p J",
     "F2 = 1 in place of 1/2 in the single term: false at w = ω, ν = 3, p = 1, J = 10" + C + "."),
    ("T1_sum", "^ 2 / 2", "^ 2 / 4",
     "w²/4 in place of w²/2: false at w = 1, where the sum is 1/2" + C + "."),
    ("Cg_ab", "Pab j (al w nu) (be w nu)", "Pab j (be w nu) (al w nu)",
     "α and β swapped: false at w = ω, ν = 3, p = 1, j = 10" + C + "."),
    ("Pab_red", "64 * nu ^ 2", "32 * nu ^ 2",
     "32 in place of 64: false at J = 3, ν = 1, w = 0, p = 1, where the right side is not 0" + C + "."),
    ("Cg_mul", "+ I * PIg", "- I * PIg",
     "P_R − iP_I in place of P_R + iP_I: false at w = ω, ν = 3, p = 1, j = 10" + C + "."),
    ("PRg_cast", "((PRg j nu w : ℝ) : ℂ)", "((PIg j nu w : ℝ) : ℂ)",
     "P_I in place of P_R on the right: false at j = 3, ν = 1, w = 0, where P_R = −984 and P_I = 0" + C + "."),
    ("PIg_cast", "((PIg j nu w : ℝ) : ℂ)", "((PRg j nu w : ℝ) : ℂ)",
     "P_R in place of P_I on the right: false at j = 3, ν = 1, w = 0, where P_I = 0 and P_R = −984" + C + "."),
    ("sq_norm_Qc", "4 * nu ^ 4", "4 * nu ^ 2",
     "ν² in place of ν⁴: false at w = 0, ν = 2, j = 3, where ∏F ≠ 0" + C + "."),
    ("PR_scale", "nu ^ 3", "nu ^ 2",
     "ν² in place of ν³: false at ν = 2, j = 3, w = 0, where P_R ≠ 0" + C + "."),
    ("PI_scale", "nu ^ 3", "nu ^ 2",
     "ν² in place of ν³: false at ν = 2, j = 3, w = 1, where P_I = −1872" + C + "."),
    ("prod_scale", "j ^ 10", "j ^ 9",
     "j⁹ in place of j¹⁰: false at ν = 1, j = 3, w = 0, where ∏F ≠ 0" + C + "."),
    ("evP_pos", "(hj : 2 < j)", "(hj : 0 < j)",
     "j > 0 in place of j > 2: false at ν = j = 1, w = 0, where F₋₂ = (2 − 2su)² + u²w² = 0" + C + "."),
    ("norm_C_sq", "4 * j ^ 4", "4 * j ^ 3",
     "j³ in place of j⁴: false at w = ω, ν = 3, j = 10, p = 1" + C + "."),
    ("ω_ge", "(38221 / 10000 : ℝ)", "(38222 / 10000 : ℝ)",
     "3.8222 in place of 3.8221: false, ω = 3.82213589362" + C + "."),
    ("ω_le", "(38222 / 10000 : ℝ)", "(38221 / 10000 : ℝ)",
     "3.8221 in place of 3.8222: false, ω = 3.82213589362" + C + "."),
    ("C_zero_nu_le", "11028 / 10000 * |p|", "1 * |p|",
     "1 in place of 1.1028: false at ν = 3, j = 10⁴, p = 1, where j²‖C‖/ν = 1.006100732" + C + "."),
    ("hC_zero", "![11028 / 10000,", "![1,",
     "1 in place of 1.1028: false at ν = 3, j = 10⁴, p = 1, where j²‖C‖/ν = 1.006100732" + C + "."),
    ("boxCtl_bad", "famNu1.bad", "famNu.bad",
     "S = 1.1028 in place of S = 1: false, `Fam.bad` fails on the box at s = 1/3, u = 3/10⁴" + C + "."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in "
                     "`DSS/Route3Sup.lean` (component 0 of route 3's hC, §10.2's sup for the family ν of μ = ν, FORMAL.md row 21; "
                     "the controls are "
                     "not copied). This file must NOT compile. "
                     "From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zj.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zj.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.Route3Sup\n\nopen Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior\n"
           "open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs A al be facts A_sub1 A_sub2)\n\n"
           "noncomputable section\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
for m in sorted(MUTS, key=lambda m: pos[m[0]]):
    out.append(mutate(src, *m))
out.append("end\n\nend DSS.Route3Sup\n")
names = [x for x in re.findall(r"\n(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zj.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zj:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
