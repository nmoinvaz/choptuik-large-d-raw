"""Write review/MustFail1135za.lean: each theorem of DSS/FastEigenvaluesM.lean (controls excepted) copied with one change
to its statement, under its own proof script and its section's `variable` and `open` lines. Run from lean/:
python3 scratch1135/b2m/mkmustfail1135za.py N_ERRORS
The points named in the docstrings are checked by scratch1135/b2m/check_b2m.py (part 3, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/FastEigenvaluesM.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, _ = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


def sections(src):
    """(name, start, end, header lines) of each top-level section of the file."""
    out = []
    for m in re.finditer(r"\nsection (\S+)\n", src):
        e = src.index("\nend %s\n" % m.group(1), m.end())
        body = src[m.end():e]
        hdr, lines = [], body.split("\n")
        for j, l in enumerate(lines):
            if l.startswith("variable ") or l.startswith("open "):
                hdr.append(l)
                k = j + 1
                while k < len(lines) and lines[k].startswith("  "):
                    hdr.append(lines[k])
                    k += 1
        out.append((m.group(1), m.end(), e, hdr))
    return out


S1 = "the scalar model"
H1 = "the harmonic model at M = 1"
MUTS = [
    ("charpoly_prod_of_snd", "(h : ∀ y, (f (0, y)).1 = 0)", "(h : ∀ y, (f (0, y)).2 = 0)",
     "f(0 × M₂) ⊆ M₁ × 0 in place of 0 × M₂: false for the swap (a, b) ↦ (b, a) of ℚ², whose characteristic "
     "polynomial is X² − 1 while both diagonal blocks are 0."),
    ("charpoly_prod_of_fst", "(h : ∀ x, (f (x, 0)).2 = 0)", "(h : ∀ x, (f (x, 0)).1 = 0)",
     "f(M₁ × 0) ⊆ 0 × M₂ in place of M₁ × 0: false for the swap of ℚ², X² − 1 against X²."),
    ("charpoly_of_eigenbasis", "∏ i, (X - C (d i))", "∏ i, (X + C (d i))",
     "X + dᵢ in place of X − dᵢ: false for f = id on ℚ with d = 1, X − 1 against X + 1."),
    ("charpoly_smul_id", "(X - C a) ^ Module.finrank R M₁", "X ^ Module.finrank R M₁",
     "X in place of X − a: false for a = 1 on ℚ, X − 1 against X."),
    ("rhs_eqs", "x ^ 2 • (rhs P n x ω Y).1 - x •", "x ^ 2 • (rhs P n x ω Y).1 + x •",
     "x² + x[c ·] in place of x² − x[c ·] in the p equation: false in %s at n = ω = 0, x = 1, Y = (1, 0, 1, 1/2), "
     "where the left side is −3/2 and the right −1/2." % S1),
    ("rhs_split", "n • F1 P x Y + F0 P x ω Y", "n • F1 P x Y - F0 P x ω Y",
     "−𝓕₀ in place of +𝓕₀: false in %s at n = ω = 0, x = 1, Y = (1, 0, 1, 1/2), where 𝓕₀'s first entry is −1." % S1),
    ("F1_slow", "F1 P x (p, -p, P.one, c) = 0", "F1 P x (p, p, P.one, c) = 0",
     "m = p in place of m = −p: false in %s at x = 1, p = 1, c = 1/2, where 𝓕₁'s first entry is 1." % S1),
    ("jac_apply", "-(x⁻¹ • h.2.2.1), x⁻¹ •", "(x⁻¹ • h.2.2.1), x⁻¹ •",
     "+δb/x in place of −δb/x: false in %s at x = 1, p = 0, c = 1/2, h = (0, 0, 1, 0)." % S1),
    ("hasFDerivAt_F1", "(p, -p, P.one, c)", "(p, p, P.one, c)",
     "The point (p, p, 1, c) in place of (p, −p, 1, c): false in %s at x = 2, p = 1, c = 1, where ∂𝓕₁/∂c has "
     "first entry 1 and `jac` has none." % S1),
    ("charpoly_jac", "(X - C (-x⁻¹)) ^ Module.finrank 𝕜 W", "(X - C (x⁻¹)) ^ Module.finrank 𝕜 W",
     "λ_b = +1/x in place of −1/x: false in %s at x = 1, p = c = 0, X³(X + 1) against X³(X − 1)." % S1),
    ("inverse_apply_cancel", "(hT : IsUnit T)", "(hT : T ≠ 0)",
     "T ≠ 0 in place of T invertible: false for T = diag(1, 0) on ℂ², v = (1, 0), where Ring.inverse T = 0."),
    ("apply_inverse_cancel", "(hT : IsUnit T)", "(hT : T ≠ 0)",
     "T ≠ 0 in place of T invertible: false for T = diag(1, 0) on ℂ², v = (1, 0), where Ring.inverse T = 0."),
    ("invA_C", "= x • Ring.inverse (Aop P x c) v - x⁻¹ • v", "= x • Ring.inverse (Aop P x c) v + x⁻¹ • v",
     "+v/x in place of −v/x: false in %s at x = 1, c = 1/2, v = 1, 1 against 3." % S1),
    ("invB_C", "= x⁻¹ • v - x • Ring.inverse (Bop P x c) v", "= x⁻¹ • v + x • Ring.inverse (Bop P x c) v",
     "+x B⁻¹v in place of −x B⁻¹v: false in %s at x = 1, c = 1/2, v = 1, 1/3 against 5/3." % S1),
    ("Meo_invA", "Ring.inverse (Aop P x c) (P.Meo c w)", "Ring.inverse (Bop P x c) (P.Meo c w)",
     "B⁻¹ in place of A⁻¹ on the right: false in %s at x = 1, c = 1/2, w = 1, 1 against 1/3." % S1),
    ("Meo_invB", "Ring.inverse (Bop P x c) (P.Meo c w)", "Ring.inverse (Aop P x c) (P.Meo c w)",
     "A⁻¹ in place of B⁻¹ on the right: false in %s at x = 1, c = 1/2, w = 1, 1/3 against 1." % S1),
    ("ell_jac", "= lamU P x c (ell P x p c h)", "= (2 : 𝕜) • lamU P x c (ell P x p c h)",
     "2Λ_u in place of Λ_u: false in %s at x = 1, p = 0, c = 1/2, h = (1, 0, 0, 0), 1/3 against 2/3." % S1),
    ("jac_right", "Yu P x c (lamU P x c a)", "Yu P x c a",
     "Y_u(a) in place of Y_u(Λ_u a): false in %s at x = 1, p = 0, c = 1/2, a = 1, where Λ_u = 1/3." % S1),
    ("lamU_injective", "(hC : Function.Injective (P.Meo c))", "(hC : True)",
     "Without [c ·] injective: false in %s at x = 1, c = 0, where Λ_u = 0." % S1),
    ("jac_eq_zero_iff", "h.1 + h.2.1 = 0 ∧ h.2.2.1 = 0", "h.1 - h.2.1 = 0 ∧ h.2.2.1 = 0",
     "δv = 0 in place of δu = 0: false in %s at x = 1, p = 0, c = 1/2, h = (1, −1, 0, 0)." % S1),
    ("jac_sq_eq_zero", "jac P x p c h = 0", "h = 0",
     "h = 0 in place of 𝒥h = 0: false in %s at x = 1, p = 0, c = 1/2, h = (1, −1, 0, 0)." % S1),
    ("isUnit_of_eigenbasis", "Ring.inverse T (e i) = (d i)⁻¹ • e i", "Ring.inverse T (e i) = d i • e i",
     "dᵢ in place of dᵢ⁻¹: false for T = 2 on ℂ, e = 1, d = 2, 1/2 against 2."),
    ("lamU_of_eigenbasis", "lam x (γ i) • e i", "lam x (2 * γ i) • e i",
     "λ_u(2γᵢ) in place of λ_u(γᵢ): false in %s at x = 1, c = γ = 1/2, e = 1, 1/3 against lam 1 1 = 0 "
     "(division by zero is 0 in Lean)." % S1),
    ("charpoly_jac_of_eigenbasis", "(X - C (lam x (γ i)))", "(X + C (lam x (γ i)))",
     "X + λ_u in place of X − λ_u: false in %s at x = 1, p = 0, c = γ = 1/2, e = 1, where λ_u = 1/3." % S1),
    ("charpoly_jac_const", "(X - C (lam x γ)) ^ Module.finrank 𝕜 V", "(X - C (lam x γ)) ^ Module.finrank 𝕜 W",
     "dim W values λ_u in place of dim V: false in %s, x = 1, p = 0, c = 1/2 (constant), γ = 1/2, degree 10 "
     "against 11." % H1),
    ("zero_mem_Ev", "(0 : ℤ) ∈ Ev M", "(1 : ℤ) ∈ Ev M", "1 in place of 0: false for every M, 1 is odd."),
    ("prodL_apply", "ext0 S a (μ - ν)", "ext0 S a (μ + ν)",
     "μ + ν in place of μ − ν: false for S = {0}, T = U = {1}, a = b = 1, 1 against a₂ = 0."),
    ("harm_one", "(harm M).Mee (harm M).one w = w", "(harm M).Mee (harm M).one w = (harm M).one",
     "1 in place of w: false for every M at w = 0."),
    ("cmat_herm", "(hc : IsReal (Ev M) c)", "(hc : True)",
     "Without c real: false at M = 1, c = i (constant), where the matrix is i·1."),
    ("harm_eig", "((cmat_herm M c hc).eigenvalues j : ℂ) •", "(-((cmat_herm M c hc).eigenvalues j : ℂ)) •",
     "−γⱼ in place of γⱼ: false at M = 1, c = 1 (constant), where every γⱼ is 1."),
    ("injective_of_eigenbasis", "(hd : ∀ i, d i ≠ 0)", "(hd : ∃ i, d i ≠ 0)",
     "One dᵢ ≠ 0 in place of all: false for T = diag(1, 0) on ℂ², e the standard basis, d = (1, 0)."),
    ("lemmaB2M", "(X - C (-x⁻¹)) ^ (Ev M).card", "(X - C (-x⁻¹)) ^ (Od M).card",
     "One λ_b per odd harmonic: false at M = 1, x = 1, p = 0, c = 1/2 (constant), degree 10 against 9."),
    ("lemmaB2M_kernel", "(hγ0 : ∀ i, (cmat_herm M c hc).eigenvalues i ≠ 0)",
     "(hγ0 : ∃ i, (cmat_herm M c hc).eigenvalues i ≠ 0)",
     "One γᵢ ≠ 0 in place of all: false at M = 1, x = 1, p = 0, c = 1 + 2 cos 2θ (γ = 0, 2), h = (v, v, 0, 0) with "
     "v = e^{−iθ} − e^{iθ}, where 𝒥h = 0 and δu = 2v."),
    ("card_Od_3", "= 4", "= 3", "3 in place of 4: Od 3 = {−3, −1, 1, 3}."),
    ("card_Ev_3", "= 5", "= 4", "4 in place of 5: Ev 3 = {−4, −2, 0, 2, 4}."),
    ("card_Od_1", "= 2", "= 1", "1 in place of 2: Od 1 = {−1, 1}."),
    ("card_Ev_1", "= 3", "= 2", "2 in place of 3: Ev 1 = {−2, 0, 2}."),
    ("mem_Ev_neg", "↔ k ∈ Ev M", "↔ k ∈ Od M", "Od in place of Ev: false at every M, k = 0."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/FastEigenvaluesM.lean` "
                     "(row 11 of proof/FORMAL.md: Lemma B2(M) for the M-harmonic model; the controls are not copied). "
                     "This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135za.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. The scalar model is V = W = ℂ with every product the product of numbers, 1 = 1 and ∂_θ = 0; the
harmonic model is `harm M`. Made by the scratch script `mkmustfail1135za.py`, which copies each true theorem and changes
only its statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.FastEigenvaluesM\n\nopen Polynomial\n\nnoncomputable section\n\n")
secs = sections(src)
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
for name, s0, e0, hdr in secs:
    here = sorted([m for m in MUTS if s0 <= pos[m[0]] < e0], key=lambda m: pos[m[0]])
    if not here:
        continue
    out.append("section %s\n\n%s\n\n" % (name, "\n".join(hdr)) if hdr else "section %s\n\n" % name)
    out += [mutate(src, *m) for m in here]
    out.append("end %s\n\n" % name)
out.append("end\n\nend DSS.FastEigenvaluesM\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
assert sum(len([m for m in MUTS if s0 <= pos[m[0]] < e0]) for _, s0, e0, _ in secs) == n
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135za.lean", "w", encoding="utf-8").write(text)
print("MustFail1135za:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
