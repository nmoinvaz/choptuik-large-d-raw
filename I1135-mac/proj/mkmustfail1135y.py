"""Write review/MustFail1135y.lean: each theorem of DSS/Proposition1Proj.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/proj/mkmustfail1135y.py N_ERRORS
The points named in the docstrings are checked by scratch1135/proj/check_proj.py (part 2, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition1Proj.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


E = "e^{iθ}"
HS = [
    ("add", "HS H h (f + g)", "HS H (h + 1) (f + g)",
     "Class h + 1 in place of h: false at 𝕜 = ℂ, R = TP, H = Htp, h = 1, f the constant series %s and g = 0, whose "
     "coefficient %s is odd." % (E, E)),
    ("sub", "HS H h (f - g)", "HS H (h + 1) (f - g)",
     "Class h + 1 in place of h: false at R = TP, H = Htp, h = 1, f = %s and g = 0." % E),
    ("smul", "HS H h (a • f)", "HS H (h + 1) (a • f)",
     "Class h + 1 in place of h: false at R = TP, H = Htp, h = 1, a = 1 and f = %s." % E),
    ("mul", "(e : a + b = h", "(e : a = h",
     "Class a in place of a + b: false at R = TP, H = Htp, a = b = h = 1 and f = g = %s, whose product e^{2iθ} is "
     "even." % E),
    ("xd", "HS H h (xd f)", "HS H (h + 1) (DSS.Proposition1.xd f)",
     "Class h + 1 in place of h: false at R = TP, H = Htp, h = 1 and f the constant series x %s, which x∂_x "
     "fixes." % E),
    ("one", "HS H 0 (1 : PS R)", "HS H 1 (1 : PS R)",
     "Class 1 in place of 0: false at R = TP, H = Htp, where 1 = e^{0iθ} is even."),
    ("mk", "HS H h (PowerSeries.mk g)", "HS H (h + 1) (PowerSeries.mk g)",
     "Class h + 1 in place of h: false at R = TP, H = Htp, h = 1 and g_k = %s for every k." % E),
    ("cwm_into", "HS H h (cwm L f)", "HS H (h + 1) (cwm L f)",
     "Class h + 1 in place of h: false at R = TP, H = Htp, h = 1, L = PM1 1 and f = %s, which PM1 1 fixes." % E),
]
TOP = [
    ("cwm_congr", "(hf : HS H h f)", "(hf : HS H (h + 1) f)",
     "f in the other class: false at R = TP, H = Htp, h = 0, L = PM 1 and L' = PM0 1 (equal on the even harmonics) "
     "and the odd f = %s, where PM 1 gives %s and PM0 1 gives 0." % (E, E)),
]
DATA0 = [
    ("zmod2_cases", "z = 0 ∨ z = 1", "z = 0 ∨ z = 2", "2 in place of 1: false at z = 1, since 2 = 0 in ℤ/2."),
]
SPLIT = [
    ("P_mem", "A.P r ∈ H a", "A.P r ∈ H (a + 1)",
     "Class a + 1 in place of a: false at `tp_split`'s data with M = 1, F = K = 0, a = 1 and r = %s, which P_1 "
     "fixes." % E),
    ("F_mem", "A.F ∈ H 1", "A.F ∈ H 0", "Class 0 in place of 1: false at `tp_split`'s data with M = 1, F = %s." % E),
    ("K_mem", "A.K (k + 1) ∈ H 1", "A.K (k + 1) ∈ H 0",
     "Class 0 in place of 1: false at `tp_split`'s data with M = 1, K_k = %s for every k, at k = 0." % E),
    ("good", ": A.Good H", ": A.Good (fun z => H (z + 1))",
     "The classes exchanged: false at `tp_split`'s data with M = 1, F = K = 0, since 1 = e^{0iθ} is not odd."),
    ("P_add", "= P0 r0 + P1 r1", "= P1 r0 + P0 r1",
     "P0 and P1 exchanged: false at `tp_split`'s data with M = 1, F = K = 0, r0 = 1 and r1 = %s, where "
     "P_1(1 + %s) = 1 + %s and P1 1 + P0 %s = 0." % (E, E, E, E)),
    ("proj", ": A.Proj where", ": ({ A with P := P0 } : Data 𝕜 R).Proj where",
     "The even part P0 in place of P: false at `tp_split`'s data with M = 1, F = %s, K = 0, since P0 %s = 0 is not "
     "F." % (E, E)),
]
DATA = [
    ("eqsMM_iff", "(hS : A.Split H P0 P1)", "(hS : A.Split H P1 P0)",
     "P0 and P1 exchanged in the hypothesis: false at A = mdata 1 0 0 0, H = Htp, P0 = PM1 1, P1 = PM0 1 (so the "
     "hypothesis is `tp_split`) and Q with S_0 = %s and every other order 0. Each product of EqsMM is then 0 or killed "
     "by its projection, so EqsMM holds; EqsPM's second equation fails, since ε² P_1(P_1(p² + m²)) = ε² e^{2iθ}/2."
     % E),
    ("par_of_truncMM", ": Par H Q", ": Par (fun z => H (z + 1)) Q",
     "The classes exchanged: false at `tp_split`'s data with M = 1, F = K = 0 and Q with S_0 = %s and every other "
     "order 0, which TruncMM's projections fix." % E),
    ("truncMM_iff", "TruncMM P0 P1 Q ↔", "TruncMM P1 P0 Q ↔",
     "P0 and P1 exchanged: false at `tp_split`'s data with M = 1, F = K = 0 and Q with S_0 = %s and every other order "
     "0: P_1 fixes S_0, PM0 1 does not." % E),
    ("solMM_iff", "∧ A.EqsPM Q", "∧ ¬ A.EqsPM Q",
     "¬EqsPM in place of EqsPM: false at `tp_split`'s data with M = 1, F = %s, K = 0, ω = 0 and Q the bare ansatz "
     "(D_0 = 2x%s, every other order 0): it is truncated and has the structure, and its p equation's residual "
     "εx%s is not zero, so the right side holds and the left does not." % (E, E, E)),
    ("solMM_iff_sol", "A.SolMM P0 P1 Q ↔", "A.SolMM P1 P0 Q ↔",
     "P0 and P1 exchanged: false at `tp_split`'s data with M = 1, F = %s, K = 0, ω = 0 and Q the solution of "
     "`lemmaB1M`, whose D_0 = 2x%s PM0 1 does not fix." % (E, E)),
    ("lemmaB1M_MM", "A.SolMM P0 P1 Q", "A.SolMM P1 P0 Q",
     "P0 and P1 exchanged: false at `tp_split`'s data with M = 1, F = %s, K = 0, ω = 0, where no Q solves it: the "
     "ansatz D_0 = 2x%s is odd, and PM0 1 does not fix it." % (E, E)),
]
TPS = [
    ("coeff_fmul", "= c ν * f.coeff ν", "= c (ν + 1) * f.coeff ν",
     "c(ν + 1) in place of c(ν): false at c(ν) = ν, f = %s, ν = 1, where the coefficient is 1, not 2." % E),
    ("tp_ext", "(h : ∀ ν, f.coeff ν = g.coeff ν)", "(h : ∀ ν, f.coeff ν = g.coeff (-ν))",
     "−ν in place of ν: false at f = %s and g = e^{−iθ}." % E),
    ("mem_Htp", "par ν = a", "par ν = a + 1", "Class a + 1 in place of a: false at a = 1 and r = %s." % E),
    ("tp_grading", ": Grading Htp where", ": Grading (fun z => Htp (z + 1)) where",
     "The classes exchanged: false, since 1 = e^{0iθ} is not odd."),
    ("fmul_mem", "fmul c r ∈ Htp a", "fmul c r ∈ Htp (a + 1)",
     "Class a + 1 in place of a: false at a = 1, c(ν) = 1 for odd ν and 0 for even ν, and r = %s." % E),
    ("zmod2_ne", "(0 : ZMod 2) ≠ 1", "(0 : ZMod 2) ≠ 2", "2 in place of 1: false, since 2 = 0 in ℤ/2."),
    ("tp_split", "Split Htp (PM0 M) (PM1 M)", "Split Htp (PM0 M) (PM1 (M + 2))",
     "PM1 (M + 2) in place of PM1 M: false at M = 1, F = K = 0, since P_1 e^{3iθ} = 0 and PM1 3 e^{3iθ} = e^{3iθ}."),
    ("mmodel_existsUnique", "SolMM (PM0 M) (PM1 M) Q", "SolMM (PM1 M) (PM0 M) Q",
     "PM0 and PM1 exchanged: false at M = 1, F = %s, K = 0, ω = 0, where no Q solves it: the ansatz D_0 = 2x%s is "
     "odd, and PM0 1 does not fix it." % (E, E)),
    ("mmodel_sol_iff", "SolMM (PM0 M) (PM1 M) Q ↔", "SolMM (PM1 M) (PM0 M) Q ↔",
     "PM0 and PM1 exchanged: false at M = 1, F = %s, K = 0, ω = 0 and Q the solution of `lemmaB1M`, whose D_0 = "
     "2x%s PM0 1 does not fix." % (E, E)),
]
V = "variable {𝕜 R : Type*} [Field 𝕜] [CommRing R] [Algebra 𝕜 R]"
SECTIONS = [
    ("DSS.Proposition1.HS", V + "\nvariable {H : ZMod 2 → Submodule 𝕜 R} {h : ZMod 2}\n\n", HS),
    ("DSS.Proposition1", V + "\n\n", TOP),
    ("DSS.Proposition1.Data", "", DATA0),
    ("DSS.Proposition1.Data.Split", V + "\nvariable {A : Data 𝕜 R} {H : ZMod 2 → Submodule 𝕜 R} {P0 P1 : R →ₗ[𝕜] R}\n\n",
     SPLIT),
    ("DSS.Proposition1.Data", V + "\nvariable {A : Data 𝕜 R} {H : ZMod 2 → Submodule 𝕜 R} {P0 P1 : R →ₗ[𝕜] R}\n\n",
     DATA),
    ("DSS.Proposition1", "", TPS),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = sum(len(s[2]) for s in SECTIONS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition1Proj.lean` "
                     "(row 6 of proof/FORMAL.md: def:Mmodel's per-product projection; the controls are not copied). "
                     "This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135y.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names (e^{iθ} = `AddMonoidAlgebra.single 1 1`, TP = `AddMonoidAlgebra ℂ ℤ`). Made by the scratch script
`mkmustfail1135y.py`, which copies each true theorem and changes only its statement.
-/
""" % (para, nerr)]
for ns, extra, groups in SECTIONS:
    out.append("namespace %s\n\nopen Finset Polynomial\n\nnoncomputable section\n\n%s" % (ns, extra))
    out += [mutate(src, *m) for m in groups]
    out.append("end\n\nend %s\n" % ns)
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for s in SECTIONS for m in s[2]]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135y.lean", "w", encoding="utf-8").write(text)
print("MustFail1135y:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
