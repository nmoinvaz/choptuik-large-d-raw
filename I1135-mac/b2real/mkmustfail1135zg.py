"""Write review/MustFail1135zg.lean: theorems of DSS/FastEigenvaluesMReal.lean (controls excepted) copied with one
change to their statements, under their own proof scripts. Run from lean/:
python3 scratch1135/b2real/mkmustfail1135zg.py N_ERRORS
The points named in the docstrings are checked by scratch1135/b2real/check_b2real.py (part 5, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/FastEigenvaluesMReal.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |section |variable |open |@\[)")
POLY = {"lemmaB2M_real", "lemmaB2M_real_odd"}  # preceded by `open Polynomial in`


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


def sections(src):
    """(start, end, name, variable lines) of each named section."""
    out = []
    for m in re.finditer(r"\nsection (\S+)\n", src):
        e = src.index("\nend %s\n" % m.group(1), m.end())
        body = src[m.end():e]
        out.append((m.start(), e, m.group(1), re.findall(r"\n(variable [^\n]*)", "\n" + body)))
    return out


def mutate(src, name, old, new, doc):
    kind, blk, i = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name),
                                                "theorem wrong_%s " % name.replace(".", "_"), 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    elif len(head) > 120:
        k = max(head.rfind(" (", 0, 120), head.rfind(" {", 0, 120))
        b = head[:k] + "\n    " + head[k + 1:] + ("\n" + rest if rest else "")
    pre = ""
    if name in POLY:
        assert src[:i].rstrip().rsplit("\n/--", 1)[0].endswith("open Polynomial in"), name
        pre = "open Polynomial in\n"
    else:
        assert not src[:i].rstrip().rsplit("\n/--", 1)[0].endswith("open Polynomial in"), name
    return "%s%s\n%s\n" % (pre, textwrap.fill("/-- %s -/" % doc, 120), b)


C = " (check_b2real.py, part 5)"
MUTS = [
    ("Od_odd", "2 * (k : ℤ) - M)", "2 * (k : ℤ) - M + 1)",
     "2k − M + 1 in place of 2k − M: false at M = 1, {0, 2} against Od 1 = {−1, 1}."),
    ("card_Od", "card = M + 1", "card = M + 2",
     "#odd = M + 2 in place of M + 1: false at M = 1, where Od 1 = {−1, 1}" + C + "."),
    ("Ev_odd", "2 * (k : ℤ) - M - 1)", "2 * (k : ℤ) - M)",
     "2k − M in place of 2k − M − 1: false at M = 1, {−1, 1, 3} against Ev 1 = {−2, 0, 2}."),
    ("card_Ev", "card = M + 2", "card = M + 1",
     "#even = M + 1 in place of M + 2: false at M = 1, where Ev 1 = {−2, 0, 2}" + C + "."),
    ("card_Od_even", "card = M", "card = M + 1",
     "M + 1 in place of M for even M: false at M = 0, where Od 0 is empty."),
    ("card_Ev_even", "card = M + 1", "card = M",
     "M in place of M + 1 for even M: false at M = 0, where Ev 0 = {0}."),
    ("integral_e", "then (2 * π : ℂ)", "then (π : ℂ)",
     "π in place of 2π: false at k = 0, where the integral is 2π" + C + "."),
    ("ee_mul", "= ee (j + k) θ", "= ee (j - k) θ",
     "e^{i(j−k)θ} in place of e^{i(j+k)θ}: false at j = 0, k = 1, θ = π/2, i against −i" + C + "."),
    ("star_ee", "= ee (-k) θ", "= ee k θ",
     "e^{ikθ} in place of e^{−ikθ}: false at k = 1, θ = π/2, −i against i" + C + "."),
    ("quad_eq", "(2 * π : ℂ)⁻¹ * ∫", "∫",
     "without the factor 1/2π: false at S = T = {0}, c = v = 1, 1 against 2π" + C + "."),
    ("norm_field_le", "≤ ∑ k, ‖a k‖", "< ∑ k, ‖a k‖",
     "< in place of ≤: false at a = 0, 0 < 0."),
    ("mem_Od_neg", "↔ k ∈ Od M", "↔ k ∈ Ev M",
     "k ∈ Ev M in place of k ∈ Od M: false at M = 1, k = 1, where −1 is odd and 1 is not even."),
    ("star_field", "star (ext0 S a (-k)) * ee k θ", "star (ext0 S a k) * ee k θ",
     "conj a_k in place of conj a_{−k}: false at S = {−1, 1}, a = e_1, θ = π/2, −i against i" + C + "."),
    ("eig_bounds", "m ≤ (cmat_herm M c hc).eigenvalues i ∧", "m < (cmat_herm M c hc).eigenvalues i ∧",
     "the strict bound m < γᵢ: false at M = 1, c = 1 (constant), m = m' = 1, where γᵢ = 1" + C + "."),
    ("eig_iInf_iSup", "≤ ⨆ θ,", "≤ ⨅ θ,",
     "γᵢ ≤ inf c in place of γᵢ ≤ sup c: false at M = 1, c = 2 cos 2θ (c₂ = c₋₂ = 1), where γ = ±1 and inf c = −2"
     + C + "."),
    ("cj_apply", "star (ext0 S a (-k))", "star (ext0 S a k)",
     "conj a_k in place of conj a_{−k}: false at S = {−1, 1}, a = e_1, k = −1, 1 against 0."),
    ("ext0_cj", "= star (ext0 S a (-j))", "= star (ext0 S a j)",
     "conj a_j in place of conj a_{−j}: false at S = {−1, 1}, a = e_1, j = −1, 1 against 0."),
    ("isReal_iff_cj", "↔ cj S a = a", "↔ cj S a = -a",
     "cj a = −a in place of cj a = a: false at S = {0}, a = e_0, which is real with cj a = a ≠ −a."),
    ("charpoly_fix", "Module.finrank ℝ (fixSub J) = Module.finrank ℂ V",
     "Module.finrank ℝ (fixSub J) = 2 * Module.finrank ℂ V",
     "dim_ℝ Fix J = 2 dim_ℂ V in place of dim_ℂ V: false at V = ℂ, J = conj, T = 0, where Fix J = ℝ, 1 against 2."),
    ("span_fix", "Submodule.span ℂ", "Submodule.span ℝ",
     "the ℝ-span in place of the ℂ-span: false at V = ℂ, J = conj, b = (1), where the ℝ-span of 1 is ℝ."),
    ("prodL_cj", "= cj U (prodL S T U a b)", "= prodL S T U a b",
     "without the conjugation on the right: false at S = T = U = {0}, a = i e_0, b = e_0, −i against i" + C + "."),
    ("Dθ_apply", "Complex.I * ((μ : ℤ) : ℂ) * v μ", "((μ : ℤ) : ℂ) * v μ",
     "∂_θ without its i: false at M = 1, v = e_1, μ = 1, i against 1" + C + "."),
    ("Dθ_cj", "(harm M).Dθ (cj (Od M) v) =", "(harm M).Dθ v =",
     "∂_θ v in place of ∂_θ (cj v): false at M = 1, v = e_1, i e_1 against −i e_{−1}" + C + "."),
    ("cj_one", "= (harm M).one", "= -(harm M).one",
     "−1 in place of 1: false at every M, since 1 = e_0 ≠ 0."),
    ("inverse_conj", "= J (Ring.inverse T v)", "= Ring.inverse T v",
     "without J on the right: false at V = ℂ, J = conj, T = 1, v = i, −i against i."),
    ("RealProducts.invA", "= Ring.inverse (Aop P x c) (Jv v)", "= Ring.inverse (Aop P x c) v",
     "without the conjugation of v: false at P = harm 1, Jv = cj, Jw = cj, x = 2, c = 1, v = i e_1, where "
     "A = x² − x = 2, −(i/2) e_{−1} against (i/2) e_1" + C + "."),
    ("RealProducts.jac", "(hp : Jv p = p)", "(hp : Jv p = -p)",
     "cj p = −p in place of cj p = p: false at P = harm 1, x = 2, c = 1, p = i(e_1 + e_{−1}), h = (0, 0, 1, 0), "
     "where the p components are p/2 against −p/2" + C + "."),
    ("mem_realY", "IsReal (Ev M) Y.2.2.1 ∧ IsReal (Ev M) Y.2.2.2", "IsReal (Ev M) Y.2.2.1",
     "without the reality of c: false at M = 1, Y = (0, 0, 0, i)."),
    ("lemmaB2M_real", "C (lam x ((cmat_herm M c hc).eigenvalues i))",
     "C (-lam x ((cmat_herm M c hc).eigenvalues i))",
     "the roots −λ_u(γᵢ) in place of λ_u(γᵢ): false at M = 1, x = 2, p = 0, c = 1, where γ = 1, 1 and "
     "λ_u(1) = 1/6" + C + "."),
    ("lemmaB2M_real_odd", "= 8 * N + 2", "= 8 * N + 1",
     "8N + 1 unknowns in place of 8N + 2: false at M = 1, N = 1, where the real dimension is 2(2 + 3) = 10"
     + C + "."),
    ("coef_field", "ee (-j) θ", "ee j θ",
     "e^{ijθ} in place of e^{−ijθ}: false at S = {1}, a = e_1, j = 1, 0 against 1" + C + "."),
    ("isReal_iff_field", "∀ θ, star (field S a θ) = field S a θ", "∀ θ, star (field S a θ) = -field S a θ",
     "conj a(θ) = −a(θ) in place of a(θ) real: false at S = {0}, a = e_0, the field 1."),
    ("mem_realY_field", "star (field (Ev M) Y.2.2.2 θ) = field (Ev M) Y.2.2.2 θ",
     "star (field (Ev M) Y.2.2.2 θ) = -field (Ev M) Y.2.2.2 θ",
     "conj c(θ) = −c(θ) in place of c(θ) real: false at M = 1, Y = (0, 0, 0, 1)."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
secs = sections(src)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in "
                     "`DSS/FastEigenvaluesMReal.lean` (Lemma B2(M) for the real system, the counts and "
                     "min c ≤ γᵢ ≤ max c, FORMAL.md row 11; the controls are not copied). "
                     "This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zg.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zg.py`, which copies each true theorem and changes only its
statement; a theorem of a section is copied into a section with the same variables.
-/
""" % (para, nerr)]
out.append("namespace DSS.FastEigenvaluesM\n\nopen Real Matrix\n\nnoncomputable section\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
cur = None
for m in sorted(MUTS, key=lambda m: pos[m[0]]):
    sec = next((s for s in secs if s[0] < pos[m[0]] < s[1]), None)
    if sec is not cur:
        if cur is not None:
            out.append("end %s\n" % cur[2])
        if sec is not None:
            out.append("section %s\n\n%s\n" % (sec[2], "\n\n".join(sec[3])))
        cur = sec
    out.append(mutate(src, *m))
if cur is not None:
    out.append("end %s\n" % cur[2])
out.append("end\n\nend DSS.FastEigenvaluesM\n")
names = [x for x in re.findall(r"\n(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zg.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zg:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
