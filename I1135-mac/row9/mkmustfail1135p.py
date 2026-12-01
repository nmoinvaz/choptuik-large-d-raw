"""Write review/MustFail1135p.lean: each theorem of DSS/HeatForm.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r9/mkmustfail1135p.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/HeatForm.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n(?=\n|theorem |lemma |def |/--|/-!)").search(src, i + 1)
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


VARS = [
    ("rho_pos", "(hs : 0 < s)", "(hs : 0 ≤ s)", "0 ≤ s in place of 0 < s: false at s = 0, where ρ = 0."),
    ("rho_sq", "rho s ^ 2 = 2 * s", "rho s ^ 2 = s", "s in place of 2s: false at s = 1, 2 against 1."),
    ("rho_eq", "rho s = √2 * √s", "rho s = 2 * √s", "2 in place of √2: false at s = 1, √2 against 2."),
    ("xi_pos", "(ht : t < 0)", "(ht : t ≤ 0)", "t ≤ 0 in place of t < 0: false at s = 1, t = 0, where ξ = ρ/0 = 0."),
    ("hasDerivAt_rho", "(1 / rho s)", "(2 / rho s)", "2/ρ in place of 1/ρ: false at s = ½, 2 against 1."),
    ("hasDerivAt_xi_t", "(rho s / t ^ 2)", "(-rho s / t ^ 2)",
     "−ρ/t² in place of ρ/t²: false at s = ½, t = −1, −1 against 1."),
    ("hasDerivAt_xi_s", "(1 / (rho s * -t))", "(1 / (rho s * t))",
     "1/(ρt) in place of 1/(−ρt): false at s = ½, t = −1, −1 against 1."),
    ("hasDerivAt_th", "(-ω / t)", "(ω / t)", "ω/t in place of −ω/t: false at ω = 1, t = −1, −1 against 1."),
    ("fderiv_apply", "a * ps f ξ θ + b * pt f ξ θ", "a * pt f ξ θ + b * ps f ξ θ",
     "the partials swapped: false at f = ξ, a = 1, b = 0, 0 against 1."),
    ("hasDerivAt_comp_t", "+ -ω / t * pt f", "+ ω / t * pt f",
     "+ω/t in place of −ω/t: false at f = θ, ω = 1, t = −1, −1 against 1."),
    ("hasDerivAt_comp_s", "/ (rho s * -t))", "/ (rho s * t))",
     "1/(ρt) in place of 1/(−ρt): false at f = ξ, s = ½, t = −1, −1 against 1."),
    ("L_eq_rho_dt", "= L ω f", "= -L ω f",
     "−L in place of L: false at f = θ, ω = 1, s = ½, t = −1, where L f = ωξ = 1."),
    ("xi_dxi_eq", "2 * s * deriv", "s * deriv",
     "s∂_s in place of 2s∂_s: false at f = ξ, s = ½, t = −1, ½ against 1 (`control_s_scale`)."),
]
IDS = [
    ("pt_Yh", "t / √s", "t / s", "1/s in place of 1/√s: false at y = θ, ω = 1, s = 4, t = −1, ¼ against ½."),
    ("pt_Sh", "/ (√2 * s)", "/ (2 * s)", "2s in place of √2 s: false at σ = θ, ω = 1, s = 1, t = −1, ½ against 1/√2."),
    ("ps_Ch", "ps (Ch ω c) s t", "pt (Ch ω c) s t",
     "∂_t in place of ∂_s: false at c = ξ, s = 2, t = −1, where ∂_t ξ = 2 and ∂_s ξ = ½."),
    ("ps_Yh", "* (1 / (2 * √s))", "* (1 / √s)",
     "1/√s in place of 1/(2√s): false at y = 1, s = 1, t = −1, −1 against −½."),
    ("E1_eq", "= √2 * s * A1", "= s * A1",
     "s in place of √2 s: false at y = 0, σ = c = 1, s = 1, t = −1, where E1 = −1 and A1 = −1/√2."),
    ("E2_eq", "= 2 * s * √s * A2", "= 2 * s * A2",
     "2s in place of 2s√s: false at y = ξ, σ = 0, c = 1, ω = 1, s = ½, t = −1, where E2 = −ξ³/2 = −½ ≠ 0."),
    ("E3_eq", "= 2 * s * A3", "= s * A3",
     "s in place of 2s: false at y = 0, c = ξ, s = ½, t = −1, where E3 = 1 (`control_s_scale`)."),
    ("inner_iff_heat_at", "A3 (Yh ω y) (Ch ω c) s t = 0", "A3 (Yh ω y) (Ch ω c) s t = 1",
     "A3 = 1 in place of A3 = 0: false at y = σ = c = 0, where every residual is 0."),
]
MAP = [
    ("tq_neg", "tq ω θ < 0", "tq ω θ < -1", "−1 in place of 0: false at θ = 0, where t = −1."),
    ("sq_pos", "(hξ : 0 < ξ)", "(hξ : 0 ≤ ξ)", "0 ≤ ξ in place of 0 < ξ: false at ξ = 0, where s = 0."),
    ("th_tq", "(hω : ω ≠ 0)", "(hω : ω ≠ 1)",
     "ω ≠ 1 in place of ω ≠ 0: false at ω = 0, θ = 1, where θ(t) = 0 (`control_omega_zero`)."),
    ("xi_sq", "(hξ : 0 < ξ)", "(hξ : ξ ≠ 0)", "ξ ≠ 0 in place of 0 < ξ: false at ξ = −1, where ξ(s, t) = |ξ| = 1."),
    ("tq_th", "(ht : t < 0)", "(ht : t ≠ 0)", "t ≠ 0 in place of t < 0: false at ω = 1, t = 1, where θ = 0 and t(θ) = −1."),
    ("sq_xi", "(th ω t) = s", "(th ω t) = 2 * s", "2s in place of s: false at ω = 1, s = 1, t = −1."),
]
EQUIV = [
    ("inner_iff_heat", "(hω : ω ≠ 0)", "(hω : ω ≠ 1)",
     "ω ≠ 1 in place of ω ≠ 0: false at ω = 0, y = σ = 0, c = θξ (`control_omega_zero`)."),
    ("Yh_toY", "(hs : 0 < s)", "(hs : s ≠ 0)",
     "s ≠ 0 in place of 0 < s: false at Y = 1, ω = 1, s = −1, t = −1, where Y/√s = Y/0 = 0."),
    ("Sh_toS", "(hω : ω ≠ 0)", "(hω : ω ≠ 1)",
     "ω ≠ 1 in place of ω ≠ 0: false at ω = 0, S = t, s = 1, t = −2, where the composition gives −1/t² = −¼."),
    ("Ch_toC", "(ht : t < 0)", "(ht : t ≠ 0)",
     "t ≠ 0 in place of t < 0: false at C = t, ω = 1, s = 1, t = 1, where the composition gives C(s, −1) = −1."),
    ("diff_Psi", "tq ω p.2)", "tq ω |p.2|)", "t(|θ|) in place of t(θ): false at ω = 1, θ = 0, a corner of −e^{−|θ|}."),
    ("diff_sq", "=> sq ω p.1 p.2)", "=> √(sq ω p.1 p.2))",
     "√s in place of s: false at ξ = 0, where √s = |ξ|e^{−θ/ω}/√2."),
    ("diff_comp", "(hξ : 0 < ξ)", "(hξ : 0 ≤ ξ)", "0 ≤ ξ in place of 0 < ξ: false at F = √s, ξ = 0."),
    ("toY_diff", "(hY : DiffQ Y)", "(hY : True)",
     "no hypothesis on Y: false at Y = |s − 1|, ω = 1, ξ = √2, θ = 0, where s = 1."),
    ("toS_diff", "(hS : DiffQ S)", "(hS : True)",
     "no hypothesis on S: false at S = |s − 1|, ω = 1, ξ = √2, θ = 0, where s = 1."),
    ("toC_diff", "(hC : DiffQ C)", "(hC : True)",
     "no hypothesis on C: false at C = |s − 1|, ω = 1, ξ = √2, θ = 0, where s = 1."),
    ("ps_congr", "(hs : 0 < s)", "(hs : 0 ≤ s)",
     "0 ≤ s in place of 0 < s: false at f = max(s, 0), g = s, s = 0, t = −1, 0 against 1."),
    ("pt_congr", "(ht : t < 0)", "(ht : t ≤ 0)",
     "t ≤ 0 in place of t < 0: false at f = min(t, 0), g = t, s = 1, t = 0, 0 against 1."),
    ("heat_congr", "(hY : ∀ s t, 0 < s → t < 0 → Y s t = Y' s t)", "(hY : ∀ s t, 0 < s → t < -1 → Y s t = Y' s t)",
     "agreement only for t < −1: false at Y = S = C = S' = C' = 0, Y' = max(t + 1, 0), where A1 = 1 at t = −½."),
    ("heat_iff_inner", "(hω : ω ≠ 0)", "(hω : ω ≠ 1)",
     "ω ≠ 1 in place of ω ≠ 0: false at ω = 0, Y = S = 0, C = (t + 1)s, where the inner fields vanish and A3 = t + 1."),
    ("heat_eq", "(hC : ∀ x < 0, C s x ≠ 0)", "(hC : ∀ x < 0, C s x ≠ 1)",
     "C ≠ 1 in place of C ≠ 0: false at C = S = 0, Y = s, s = 1, t = −1, where Y_s = 1 against −Y³/4 = −¼."),
]
GROUPS = (VARS, IDS, MAP, EQUIV)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/HeatForm.lean` (row 9 of
proof/FORMAL.md, the heat form of the inner problem, GAMMA.md §3; the controls are not copied). This file must
NOT compile. From `lean/`:

    lake env lean review/MustFail1135p.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135p.py`, which copies each true theorem and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "open DSS.L2Operator (ps pt)\nopen DSS.L2Forcing (U2 line_s line_t)\nopen Real Set Filter Topology\n\nnoncomputable section\n\nnamespace DSS.HeatForm\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end DSS.HeatForm\n\nend\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135p.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
