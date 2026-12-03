"""Write review/MustFail1135zt.lean (the real fields, the operator [c ·] and the map Psi of
DSS/FastEigenvaluesMRealKer.lean) and review/MustFail1135zu.lean (the eigen-equations, the kernel, the eigenbasis and
the helpers of the controls): each theorem copied with one change to its statement, under its own proof script (the
controls are not copied). Run from lean/: python3 scratch1135/b2ker/mkmustfail1135zt.py N_ERRORS_ZT N_ERRORS_ZU
`check_b2ker.py` (part 5) evaluates every mutated statement at its point."""
import re
import sys
import textwrap

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[|open |section |variable )")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    depth = 0
    for k, ch in enumerate(b):
        depth += ch in "([{⟨" and 1 or ch in ")]}⟩" and -1 or 0
        if depth == 0 and b.startswith(" :=", k):
            return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, i = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    out_lines = []
    for ln in b.split("\n"):
        while len(ln) > 120:
            k = max(ln.rfind(" (", 0, 120), ln.rfind(" {", 0, 120))
            assert k > 4, ln
            out_lines.append(ln[:k])
            ln = "    " + ln[k + 1:]
        out_lines.append(ln)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), "\n".join(out_lines))


W = ""
G0 = "∀ i, (cmat_herm M c hc).eigenvalues i ≠ 0)"
G0X = "∃ i, (cmat_herm M c hc).eigenvalues i ≠ 0)"
GAM = "c = 1 + 2 cos 2θ (γ = 0, 2)"
MUTS_T = [
    ("inner_re", "= Complex.re (inner ℂ a b)", "= Complex.im (inner ℂ a b)",
     "Im in place of Re: false at S = {0} and a = b the unit vector, 1 against 0."),
    ("meo_mem", "(harm M).Meo c a ∈ VR M", "Complex.I • (harm M).Meo c a ∈ VR M",
     "i[c a] in place of [c a]: false at M = 1, c = 1, a = 2 cos θ, where i[c a] = 2i cos θ is not real" + W + "."),
    ("CR_apply", "= (harm M).Meo c a", "= (harm M).Meo c a + a",
     "[c a] + a in place of [c a]: false at M = 1, c = 1, a = 2 cos θ, 2 cos θ against 4 cos θ."),
    ("CR_sym", "LinearMap.IsSymmetric (𝕜 := ℝ) (E := VR M) (CR M c hc)",
     "∀ a b : VR M, inner ℝ (CR M c hc a) b = -inner ℝ a (CR M c hc b)",
     "antisymmetric in place of symmetric: false at M = 1, c = 1, a = b = 2 cos θ, where ⟨[c a], a⟩ = 2 against −2."),
    ("finrank_VR", "= (Od M).card", "= (Ev M).card",
     "#even in place of #odd: false at M = 1, 2 against 3" + W + "."),
    ("eig_real", "∏ i, (X - C ((cmat_herm M c hc).eigenvalues i))", "∏ i, (X + C ((cmat_herm M c hc).eigenvalues i))",
     "X + γᵢ in place of X − γᵢ: false at M = 1, c = 1, where every dⱼ and γᵢ is 1, (X − 1)² against (X + 1)²" + W
     + "."),
    ("kernel_real", "(Y : Ys M).1 + (Y : Ys M).2.1 = 0", "(Y : Ys M).1 - (Y : Ys M).2.1 = 0",
     "δp − δm in place of δp + δm: false at M = 1, x = 2, p = 0, c = 1, Y = (2 cos θ, −2 cos θ, 0, 0), which 𝒥 maps "
     "to 0 and whose δp − δm is 4 cos θ" + W + "."),
    ("finrank_WR", "= (Ev M).card", "= (Od M).card",
     "#odd in place of #even: false at M = 1, 3 against 2" + W + "."),
    ("cj_c", "cj (Ev M) c = c", "cj (Ev M) c = -c", "−c in place of c: false at M = 1, c = 1."),
    ("cj_p", "cj (Od M) p = p", "cj (Od M) p = -p", "−p in place of p: false at M = 1, p = 2 cos θ."),
    ("Yu_mem", "Yu (harm M) (x : ℂ) c a ∈ realY M", "Yu (harm M) (Complex.I * x) c a ∈ realY M",
     "ix in place of x: false at M = 1, x = 1, c = 1, a = 2 cos θ, where δp = (1 + i) cos θ is not real" + W + "."),
    ("Yb_mem", "Yb (harm M) (x : ℂ) p c β ∈ realY M", "Yb (harm M) (Complex.I * x) p c β ∈ realY M",
     "ix in place of x: false at M = 1, x = 1, c = 1, p = 2 cos θ, β = 1, where δp = −(ix)⁻¹[[c β] p] = 2i cos θ is "
     "not real" + W + "."),
    ("K_mem", "((ν, -ν, 0, κ) : Ys M)", "((ν, -ν, 0, Complex.I • κ) : Ys M)",
     "iκ in place of κ: false at M = 1, ν = 0, κ = 1."),
    ("PsiL_apply", "-(z.2.1 : Vo M)", "(z.2.1 : Vo M)",
     "ν in place of −ν: false at M = 1, z = ((0, 0), (ν, 0)) with ν = 2 cos θ."),
    ("meo_inj", G0, G0X,
     "one γᵢ ≠ 0 in place of every γᵢ: false at M = 1, " + GAM + ", which maps sin θ to 0" + W + "."),
    ("Psi_inj", G0, G0X,
     "one γᵢ ≠ 0 in place of every γᵢ: false at M = 1, x = 1, p = 0, " + GAM + ", where a = 2 sin θ and ν = −sin θ "
     "give Y_u(a) + (ν, −ν, 0, 0) = 0" + W + "."),
]
MUTS_U = [
    ("AB_units", "(hx : x ≠ 0)", "(hx : x ≠ 1)",
     "x ≠ 1 in place of x ≠ 0: false at M = 1, x = 0, c = 1 (γ = 1), where A = x² − x[c ·] = 0" + W + "."),
    ("lamU_eig", "= lam x d • a", "= lam (2 * x) d • a",
     "λ_u at 2x in place of x: false at M = 1, x = 2, c = 1, d = 1, a = 2 cos θ, where Λ_u a = a/6 and "
     "λ_u(4, 1) = 1/60" + W + "."),
    ("charpoly_CR", "∏ i, (X - C ((cmat_herm M c hc).eigenvalues i))", "∏ i, (X + C ((cmat_herm M c hc).eigenvalues i))",
     "X + γᵢ in place of X − γᵢ: false at M = 1, c = 1, (X − 1)² against (X + 1)²" + W + "."),
    ("eig_of_vec", "(ha : a ≠ 0)", "(ha : a = a)",
     "without a ≠ 0: false at M = 1, c = 1, a = 0, d = 5, where every γᵢ is 1."),
    ("comp_mem", "(Y : Ys M).2.2.2 ∈ WR M", "Complex.I • (Y : Ys M).2.2.2 ∈ WR M",
     "iδc in place of δc: false at M = 1, Y = (0, 0, 0, 1)."),
    ("lam_ofReal", "((lam x d : ℝ) : ℂ)", "((lam d x : ℝ) : ℂ)",
     "x and d exchanged on the right: false at x = 2, d = 1, 1/6 against −4/3" + W + "."),
    ("Yu_eig", "= (lam x d) • Yu (harm M) (x : ℂ) c a", "= (lam x d + 1) • Yu (harm M) (x : ℂ) c a",
     "λ_u(d) + 1 in place of λ_u(d): false at M = 1, x = 2, p = 0, c = 1, a = 2 cos θ, d = 1, where 𝒥Y_u(a) = "
     "Y_u(a)/6 ≠ 0" + W + "."),
    ("Yb_eig", "= (-x⁻¹) • Yb (harm M) (x : ℂ) p c β", "= (x⁻¹) • Yb (harm M) (x : ℂ) p c β",
     "+1/x in place of −1/x: false at M = 1, x = 2, p = 0, c = 1, β = 1, where 𝒥Y_b(β) has δb = −1/2" + W + "."),
    ("Psi_u", "= Yu (harm M) (x : ℂ) c a", "= Yu (harm M) (-x : ℂ) c a",
     "−x in place of x: false at M = 1, x = 1, c = 1, a = 2 cos θ, where δp = 2 cos θ against 0" + W + "."),
    ("Psi_b", "= Yb (harm M) (x : ℂ) p c β", "= Yb (harm M) (-x : ℂ) p c β",
     "−x in place of x: false at M = 1, x = 1, c = 1, p = 2 cos θ, β = 1, where δp = −2 cos θ against 2 cos θ" + W
     + "."),
    ("Psi_k", "-(ν : Vo M)", "(ν : Vo M)", "ν in place of −ν: false at M = 1, ν = 2 cos θ, κ = 0."),
    ("finrank_dom", "= 2 * ((Od M).card + (Ev M).card)", "= 2 * ((Od M).card + (Ev M).card) + 1",
     "one more: false at every M, 10 against 11 at M = 1."),
    ("ker_jacR", "(LinearMap.inr ℝ _ _)", "(LinearMap.inl ℝ _ _)",
     "the directions Y_u, Y_b in place of the kernel's: false at M = 1, x = 2, p = 0, c = 1, where Y_b(1) is in the "
     "image and 𝒥Y_b(1) = −Y_b(1)/2 ≠ 0" + W + "."),
    ("finrank_ker", "= (Od M).card + (Ev M).card", "= (Od M).card + (Ev M).card + 1",
     "one more: false at M = 1, x = 2, p = 0, c = 1, where the real kernel has dimension 5 against 6" + W + "."),
    ("rootMult_zero", G0, G0X,
     "one γᵢ ≠ 0 in place of every γᵢ: false at M = 1, x = 1, p = 0, " + GAM + ", where λ_u(0) = 0 makes 0 a root "
     "of multiplicity 6 against 5" + W + "."),
    ("dirs_real", "jacR M x p c hp hc Y = (-x⁻¹) • Y", "jacR M x p c hp hc Y = (x⁻¹) • Y",
     "+1/x in place of −1/x: false at M = 1, x = 2, p = 0, c = 1, β = 1, as for `Yb_eig`" + W + "."),
    ("eigenbasis_real", "(-x⁻¹) • b (.inl (.inr k))", "(x⁻¹) • b (.inl (.inr k))",
     "+1/x in place of −1/x: false at M = 1, x = 2, p = 0, c = 1, where the eigenvalues of 𝒥 are 1/6, −1/2 and 0, "
     "so no non-zero Y has 𝒥Y = Y/2" + W + "."),
    ("univ_Od1", ", ⟨1, by decide⟩}", "}", "{−1} in place of {−1, 1}: false, since 1 is odd and |1| ≤ 1."),
    ("meo1", "ext0 (Ev 1) c 2 * a ⟨-1, by decide⟩", "ext0 (Ev 1) c (-2) * a ⟨-1, by decide⟩",
     "c₋₂ in place of c₂ in the harmonic 1: false at c = e^{2iθ}, a = e^{−iθ}, 1 against 0" + W + "."),
    ("vo1_ext", "(h2 : a ⟨-1, by decide⟩ = 0)", "(h2 : a ⟨1, by decide⟩ = 0)",
     "the harmonic 1 twice in place of ±1: false at a = e^{−iθ}."),
    ("meo_one", "(harm M).Meo (harm M).one v = v", "(harm M).Meo (harm M).one v = 2 • v",
     "2v in place of v: false at M = 1, v = 2 cos θ."),
]
CTL = {"control_kernel_needs_gamma", "control_meo_real", "control_exchanged"}
OPENS = "namespace DSS.FastEigenvaluesM\n\nopen Polynomial\n\nnoncomputable section\n"
PATH = "DSS/FastEigenvaluesMRealKer.lean"
CFG = [("zt", MUTS_T, "the real fields, [c ·] on them and the map `Psi`"),
       ("zu", MUTS_U, "the eigen-equations, the kernel, the eigenbasis and the helpers of the controls; the controls "
                      "are not copied")]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if x not in CTL]
alldone = []
for (suf, muts, what), nerr in zip(CFG, (int(a) for a in sys.argv[1:3])):
    n = len(muts)
    para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `%s` (%s; FORMAL.md "
                         "row 11). This file must NOT compile. From `lean/`:" % (n, PATH, what), 120)
    out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135%s.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names, where `check_b2ker.py` (part 5) evaluates it. Made by the scratch script `mkmustfail1135zt.py`, which
copies each true theorem and changes only its statement.
-/
""" % (para, suf, nerr)]
    out.append(OPENS)
    pos = {m[0]: block(src, m[0])[2] for m in muts}
    out += [mutate(src, *m) for m in sorted(muts, key=lambda m: pos[m[0]])]
    out.append("end\n\nend DSS.FastEigenvaluesM\n")
    done = [m[0] for m in muts]
    alldone += done
    assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
    text = "\n".join(out)
    long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
    assert not long, long
    open("review/MustFail1135%s.lean" % suf, "w", encoding="utf-8").write(text)
    print("MustFail1135%s:" % suf, n, "mutations")
assert len(alldone) == len(set(alldone))
print("not covered:", [x for x in names if x not in alldone], "; controls:", sorted(CTL))
