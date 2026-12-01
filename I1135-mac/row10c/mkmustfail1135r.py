"""Write review/MustFail1135r.lean: each theorem of DSS/Lambda2Linear.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r10c/mkmustfail1135r.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Lambda2Linear.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n(?=\n|theorem |lemma |def |/--|/-!|set_option )").search(src, i + 1)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(name, old, new, doc):
    kind, blk = block(name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


SYM = [
    ("pt_Yr", "= deriv T t * pt Y (s + ε) (T t)", "= pt Y (s + ε) (T t)",
     "no factor T′: false at T(t) = 2t, Y = t, ε = 0, where the sides are 2 and 1."),
    ("ps_Yr", "ps Y (s + ε) (T t)", "ps Y s (T t)",
     "s in place of s + ε: false at ε = 1, T = id, Y = s², s = 0, where the sides are 2 and 0."),
    ("ps_Cr", "= deriv T t * ps C (s + ε) (T t)", "= ps C (s + ε) (T t)",
     "no factor T′: false at T(t) = 2t, C = s, ε = 0, where the sides are 2 and 1."),
    ("A1_reparam", "= deriv T t * A1 Y S C (s + ε) (T t)", "= A1 Y S C (s + ε) (T t)",
     "no factor T′: false at T(t) = 2t, Y = t, S = C = 0, ε = 0, where the sides are 2 and 1."),
    ("A2_reparam", "= deriv T t * A2 Y S C (s + ε) (T t)", "= A2 Y S C (s + ε) (T t)",
     "no factor T′: false at T(t) = 2t, S = t, Y = C = 0, ε = 0, where the sides are 2 and 1."),
    ("A3_reparam", "= deriv T t * A3 Y C (s + ε) (T t)", "= A3 Y C (s + ε) (T t)",
     "no factor T′: false at T(t) = 2t, C = s, Y = 0, ε = 0, where the sides are 2 and 1."),
    ("heat_reparam", "(h : A1 Y S C (s + ε) (T t) = 0", "(h : A1 Y S C s (T t) = 0",
     "the first old residual at s in place of s + ε: false at ε = 1, T = id, Y = st, S = C = 0, s = 0, where the "
     "new Y_t is 1."),
    ("diff_line_t", "(h : DifferentiableAt ℝ (U2 F) (s, t))", "(h : DifferentiableAt ℝ (fun x => F x t) s)",
     "the s-line in place of the joint derivative: false at F = |t|, (s, t) = (0, 0)."),
    ("diff_line_s", "(h : DifferentiableAt ℝ (U2 F) (s, t))", "(h : DifferentiableAt ℝ (fun x => F s x) t)",
     "the t-line in place of the joint derivative: false at F = |s|, (s, t) = (0, 0)."),
    ("Heat_reparam", "(hε : 0 ≤ ε)", "(hε : -1 ≤ ε)",
     "−1 ≤ ε in place of 0 ≤ ε: false at ε = −1, T = id, S = C = 0, Y = t for s ≤ 0 and 0 for s > 0, at "
     "(s, t) = (1/2, −1), where the new Y_t is 1."),
    ("pt_scale", "(t / a) / a", "(t / a) * a",
     "·a in place of /a: false at a = 2, F = t, (s, t) = (0, 0), where the sides are 1/2 and 2."),
    ("ps_scale", "(t / a) / a ^ 2", "(t / a) / a",
     "/a in place of /a²: false at a = 2, F = s, (s, t) = (0, 0), where the sides are 1/4 and 1/2."),
    ("A1_scale", "(t / a) / a ^ 2", "(t / a) / a",
     "a⁻¹ in place of a⁻²: false at a = 2, Y = t, S = C = 0, where the sides are 1/4 and 1/2."),
    ("A2_scale", "/ a ^ 3", "/ a ^ 2",
     "a⁻² in place of a⁻³: false at a = 2, S = t, Y = C = 0, where the sides are 1/8 and 1/4."),
    ("A3_scale", "(t / a) / a ^ 2", "(t / a) / a",
     "a⁻¹ in place of a⁻²: false at a = 2, C = s, Y = 0, where the sides are 1/4 and 1/2."),
    ("Heat_scale", "(ha : 0 < a)", "(ha : a ≠ 0)",
     "a ≠ 0 in place of 0 < a: false at a = −1, Y = max(t, 0), S = C = 0, where the new Y_t is 1 on the quadrant."),
]
C2 = [
    ("isOpen_H", "IsOpen H", "IsClosed H", "closed in place of open: false, since (0, 0) is in the closure of ξ > 0."),
    ("cdAt", "(hξ : 0 < ξ)", "(hξ : 0 ≤ ξ)", "0 ≤ ξ in place of 0 < ξ: false at n = 1, f = |ξ|, (ξ, θ) = (0, 0)."),
    ("hps", "(hn : n ≠ 0)", "(hn : n ≠ 1)",
     "n ≠ 1 in place of n ≠ 0: false at n = 0, f = |ξ − 1|, (ξ, θ) = (1, 0), where f is not differentiable."),
    ("hpt", "(pt f ξ θ) θ", "(ps f ξ θ) θ", "f_ξ in place of f_θ: false at n = 1, f = θ, where f_ξ = 0."),
    ("c1_ps", "ContDiffOn ℝ 1 (U2 (ps f)) H", "ContDiffOn ℝ 2 (U2 (ps f)) H",
     "C² in place of C¹: false at f = |ξ − 1|³, whose f_ξ = 3(ξ − 1)|ξ − 1| is not C² at ξ = 1."),
    ("c1_pt", "ContDiffOn ℝ 1 (U2 (pt f)) H", "ContDiffOn ℝ 2 (U2 (pt f)) H",
     "C² in place of C¹: false at f = |θ|³, whose f_θ = 3θ|θ| is not C² at θ = 0."),
    ("comm2", "= pt (ps f) ξ θ", "= ps (ps f) ξ θ",
     "f_ξξ in place of f_ξθ: false at f = ξθ, (ξ, θ) = (1, 0), where the sides are 1 and 0."),
    ("hasDerivAt_sq_id", "(2 * x) x", "x x", "x in place of 2x: false at x = 1."),
    ("sqD", "(2 * f x * f')", "(f x * f')", "no factor 2: false at f = id, f′ = 1, x = 1."),
]
MODE = [
    ("lin1_eq", "- 2 / ξ ^ 2", "- 3 / ξ ^ 2",
     "m₁ = 3 in place of 2: false at y = 0, σ = c = 1, P = 0, ω = 1, (ξ, θ) = (1, 0), where E₁ = −1."),
    ("lin2_eq", "- 3 / ξ ^ 2", "- 2 / ξ ^ 2",
     "m₂ = 2 in place of 3: false at y = c = P = 0, σ = ξ, ω = 1, (ξ, θ) = (1, 0), where E₂ = 1 (`control_m2`)."),
    ("lin3_eq", "- 2 / ξ ^ 2", "- 3 / ξ ^ 2",
     "m₃ = 3 in place of 2: false at y = P = 0, c = ξ, (ξ, θ) = (1, 0), where E₃ = 1."),
    ("ps_of_zero", "0 < ξ → g ξ θ = 0", "1 < ξ → g ξ θ = 0",
     "g = 0 only on ξ > 1: false at g = min(ξ − 1, 0), ξ = 1/2, where g_ξ = 1."),
    ("pt_of_zero", "pt g ξ θ = 0", "pt g ξ θ = 1", "g_θ = 1 in place of 0: false at g = 0."),
    ("mode2", "LinE1 ω 2 σ c", "LinE1 ω 1 σ c",
     "λ = 1 in place of 2: false on the exact solution y = √2, σ = 0, c = ξ with P = 0, ω = 1, (ξ, θ) = (1, 0), "
     "where LinE1 = √2 (`control_lambda_one`)."),
]
FAM = [
    ("inv_tq_sq", "Real.exp (2 * θ / ω)", "Real.exp (θ / ω)",
     "e^τ in place of e^{2τ}: false at ω = θ = 1, where 1/t² = e²."),
    ("curve", "/ tq ω θ ^ 2) 0", "* tq ω θ ^ 2) 0",
     "·t² in place of /t²: false at f = ξ, P = 0, ω = 1, (ξ, θ) = (1, 1), where the derivative is e²."),
    ("sq_eq", "/ 2", "/ 4", "/4 in place of /2: false at ω = ξ = 1, θ = 0, where s = 1/2."),
    ("fam_y", "Phy ω P y ξ θ / tq ω θ ^ 2", "Phy ω P y ξ θ * tq ω θ ^ 2",
     "·t² in place of /t²: false at y = 1, P = 0, ω = 1, (ξ, θ) = (1, 1), where Φ_y = −1 and t² = e⁻²."),
    ("fam_s", "Phs ω P σ ξ θ / tq ω θ ^ 2", "Phy ω P σ ξ θ / tq ω θ ^ 2",
     "the weight of Φ_y in place of Φ_σ's: false at σ = 1, P = 0, ω = 1, (ξ, θ) = (1, 0), where Φ_σ = −2 and "
     "Φ_y(σ) = −1."),
    ("hasDerivAt_eta", "(P θ + ω * deriv P θ)", "(P θ - ω * deriv P θ)",
     "P − ωP′ in place of P + ωP′: false at P = id, ω = θ = 1, where P + ωP′ = 2 and P − ωP′ = 0."),
    ("fam_c", "Phc ω P c ξ θ / tq ω θ ^ 2", "Phy ω P c ξ θ / tq ω θ ^ 2",
     "Φ_y(c) in place of Φ_c: false at c = 1, P = 0, ω = 1, (ξ, θ) = (1, 0), where Φ_c = 0 and Φ_y(c) = −1."),
    ("mode2_family", "Real.exp (2 * θ / ω) * Phc", "Real.exp (θ / ω) * Phc",
     "e^τ in place of e^{2τ} in the c derivative: false on the exact solution y = √2, σ = 0, c = ξ with P = 1, "
     "ω = 1, (ξ, θ) = (1, 1), where Φ_c = 3."),
]
LIN = [
    ("lps", "(ps f ξ θ) ξ", "(pt f ξ θ) ξ", "f_θ in place of f_ξ: false at f = ξ, where f_θ = 0."),
    ("lpt", "(pt f ξ θ) θ", "(pt f ξ θ) ξ",
     "the derivative at ξ in place of θ: false at f = θ², (ξ, θ) = (1, 0), where the sides are 2 and 0."),
    ("hasDerivAt_expl", "* (l / ω)) θ", "* l) θ", "l in place of l/ω: false at ω = 2, l = 1, θ = 0."),
    ("ps_pert", "ε * (Real.exp (l * θ / ω) * ps u ξ θ)", "ε * ps u ξ θ",
     "no factor e^{λτ}: false at ε = l = ω = θ = 1, f = 0, u = ξ, where the sides are e and 1."),
    ("pt_pert", "(l / ω * u ξ θ + pt u ξ θ)", "pt u ξ θ",
     "no term (λ/ω)u: false at ε = l = ω = 1, θ = 0, f = 0, u = 1, where the sides are 1 and 0."),
    ("aff", ") b 0", ") (2 * b) 0", "2b in place of b: false at b = 1."),
    ("lin_E1", "(Real.exp (l * θ / ω) * LinE1 ω l σ c u v w ξ θ)", "(LinE1 ω l σ c u v w ξ θ)",
     "no factor e^{λτ}: false at l = ω = θ = 1, u = 1, y = σ = c = v = w = 0, ξ = 1, where LinE1 = 1."),
    ("lin_E2", "LinE2 ω l y c u v w", "LinE2 ω (2 * l) y c u v w",
     "2λ in place of λ: false at l = ω = 1, θ = 0, v = 1, y = σ = c = u = w = 0, ξ = 1, where the sides are 1 and "
     "2."),
    ("lin_E3", "LinE3 y c u w ξ θ", "LinE3 y c w u ξ θ",
     "u and w swapped: false at w = ξ, y = c = u = 0, l = 0, (ξ, θ) = (1, 0), where the sides are 1 and 0."),
    ("minus_eta", "Teps ω (fun θ => -P θ) ε t", "Teps ω P ε t",
     "η in place of −η: false at P = 1, ε = ω = 1, t = −1, where the sides are −2 and 0."),
]
GROUPS = (SYM, C2, MODE, FAM, LIN)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Lambda2Linear.lean` (row 10 (c) of
proof/FORMAL.md, Proposition 5 (i)–(ii) of the math paper: the heat symmetries, the family t + εη, the linearized
inner equations and the λ = 2 mode; the controls are not copied). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135r.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135r.py`, which copies each true theorem and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Lambda2Linear\n\nopen DSS.L2Operator (ps pt)\nopen DSS.L2Forcing (U2 line_s line_t near_s "
       "near_t)\nopen DSS.HeatForm\nopen Real Set Filter Topology\n\nnoncomputable section\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end\n\nend DSS.Lambda2Linear\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135r.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
