"""Write review/MustFail1135n.lean: each theorem and lemma of DSS/LemmaB51.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r13/mkmustfail1135n.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/LemmaB51.lean", encoding="utf-8").read()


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


PHASE = [
    ("wC_ofReal", "wC x = (w x : ℂ)", "wC x = -(w x : ℂ)",
     "−w in place of w: false at x = 2, where w = −½ ln(3/4) ≠ 0."),
    ("Phi_real", "Real.log x - Real.log (1 - x ^ 2) / 2", "Real.log x + Real.log (1 - x ^ 2) / 2",
     "+½ln(1 − x²) in place of −½ln(1 − x²): false at x = ½, where ln(3/4) ≠ 0."),
    ("im_one_sub_inv_sq", "2 * z.re * z.im", "z.re * z.im",
     "Without the factor 2: false at z = 1 + i, where 1 − z⁻² = 1 + i/2, ½ against ¼."),
    ("one_sub_sq_eq", "(c * z) ^ 2 * (1 - (z ^ 2)⁻¹)", "(c * z) ^ 2 * (1 + (z ^ 2)⁻¹)",
     "1 + z⁻² in place of 1 − z⁻²: false at z = 1, c = i, 0 against −2."),
    ("Phi_upper", "Phi z = wC z + Real.pi / 2 * I", "Phi z = wC z - Real.pi / 2 * I",
     "−iπ/2 in place of +iπ/2 on the upper quadrant: false at z = 1 + i, the two sides differ by iπ."),
    ("Phi_lower", "Phi z = wC z - Real.pi / 2 * I", "Phi z = wC z + Real.pi / 2 * I",
     "+iπ/2 in place of −iπ/2 on the lower quadrant: false at z = 1 − i, the two sides differ by iπ."),
    ("continuousAt_wC", "(hx : 1 < x)", "(hx : 0 < x)",
     "0 < x in place of 1 < x: false at x = ½, where 1 − z⁻² crosses the cut of log at −3."),
    ("Phi_up", "(𝓝 ((w x : ℂ) + Real.pi / 2 * I))", "(𝓝 ((w x : ℂ) - Real.pi / 2 * I))",
     "Upper edge value w − iπ/2: false at every x > 1 (`control_up_sign`)."),
    ("Phi_dn", "(𝓝 ((w x : ℂ) - Real.pi / 2 * I))", "(𝓝 ((w x : ℂ) + Real.pi / 2 * I))",
     "Lower edge value w + iπ/2: false at every x > 1, the limit being w − iπ/2."),
    ("exp_Phi_upper", "exp (-(n * (Real.pi / 2)) * I)", "exp ((n * (Real.pi / 2)) * I)",
     "e^(+inπ/2) in place of e^(−inπ/2): false at n = 1, z = 1 + i, −i against i times e^(−w) ≠ 0."),
    ("exp_Phi_lower", "exp (n * (Real.pi / 2) * I)", "exp (-n * (Real.pi / 2) * I)",
     "e^(−inπ/2) in place of e^(+inπ/2): false at n = 1, z = 1 − i, i against −i times e^(−w) ≠ 0."),
]
DOMAIN = [
    ("mem_V_of_im_ne", "(h : z.im ≠ 0)", "(h : z.re ≠ 0)",
     "Re z ≠ 0 in place of Im z ≠ 0: false at z = −1, which lies on the cut of log."),
    ("mem_V_of_real", "(h1 : z.re < 1)", "(h1 : z.re < 2)",
     "Re z < 2 in place of Re z < 1: false at z = 3/2, where 1 − z² = −5/4 lies on the cut."),
    ("V_real", "0 < z.re ∧ z.re < 1", "0 < z.re ∧ z.re < 1 / 2",
     "Re z < ½ in place of Re z < 1: false at z = 3/4, which lies in V."),
    ("Qup_subset_V", "Qup ⊆ V", "Qup ⊆ Qdn", "Qdn in place of V: false at z = 1 + i."),
    ("Qdn_subset_V", "Qdn ⊆ V", "Qdn ⊆ Qup", "Qup in place of V: false at z = 1 − i."),
    ("isOpen_V", "IsOpen V", "IsClosed V",
     "Closed in place of open: false, V is open, non-empty and not ℂ, and ℂ is connected."),
    ("starConvex_V", "((1 : ℂ) / 2)", "(2 : ℂ)",
     "Star-convex about 2: false, 2 ∉ V (1 − 4 lies on the cut) and a star centre of a non-empty set lies in it."),
    ("isPreconnected_V", "IsPreconnected V", "IsPreconnected (Qup ∪ Qdn)",
     "The two open quadrants in place of V: false, they are disjoint non-empty open sets."),
    ("Phi_differentiableOn", "DifferentiableOn ℂ Phi V", "DifferentiableOn ℂ Phi univ",
     "On all of ℂ in place of V: false at z = −1, where log z jumps by 2πi."),
]
CONT = [
    ("continuation_eq", "EqOn g Phi U", "EqOn g wC U",
     "w in place of Φ: false for U = V, g = Φ at z = ½, where Φ is real and w = −½(ln 3 + iπ)."),
    ("lemmaB51_1", "g z = wC z + Real.pi / 2 * I", "g z = wC z - Real.pi / 2 * I",
     "−iπ/2 on the upper quadrant: false for U = V, g = Φ at z = 1 + i."),
    ("V_admissible", "(((1 : ℝ) / 2 : ℝ) : ℂ) ∈ V", "(((3 : ℝ) / 2 : ℝ) : ℂ) ∈ V",
     "3/2 in place of ½ as the real base point: false, 1 − 9/4 lies on the cut."),
]
SERIES = [
    ("nw_of_sq", "(h : z ^ 2 = n * u)", "(h : z = n * u)",
     "x = nu in place of x² = nu: false at n = 1, u = z = 2, −½ln(3/4) against −½ln(1/2)."),
    ("nw_hasSum", "(h : 1 < ‖n * u‖)", "(h : 1 / 2 < ‖n * u‖)",
     "|nu| > ½ in place of |nu| > 1: false at n = 1, u = 3/4, where the terms (4/3)^(k+1)/(2(k+1)) grow."),
    ("nwTerm_head", "nwTerm n u 1 = 1 / (4 * n * u ^ 2)", "nwTerm n u 1 = 1 / (2 * n * u ^ 2)",
     "1/(2nu²) in place of 1/(4nu²): false at n = u = 1."),
    ("nw_sub_le", "1 / (2 * ‖n‖ * ‖u‖ ^ 2)", "1 / (4 * ‖n‖ * ‖u‖ ^ 2)",
     "1/(4|n||u|²) in place of 1/(2|n||u|²): false at n = 1, u = 2, where nw − 1/(2u) = 0.0966 > 1/16 "
     "(`nwR_sub_ge` and the next terms)."),
    ("exp_nw", "‖r‖ ≤ 1 / (‖n‖ * ‖u‖ ^ 2)", "‖r‖ ≤ 1 / (4 * ‖n‖ * ‖u‖ ^ 2)",
     "1/(4|n||u|²) in place of 1/(|n||u|²): false at n = 1, u = 2, where r = e^(−0.0966) − 1 and |r| = 0.092 > "
     "1/16."),
    ("nw_ofReal", "(h : 1 < n * u)", "(h : 0 < n * u)",
     "0 < nu in place of 1 < nu: false at n = 1, u = ½, where log(−1) = iπ but Real.log (−1) = 0."),
    ("nwR_sub_ge", "1 / (4 * n * u ^ 2) ≤", "1 / (2 * n * u ^ 2) ≤",
     "1/(2nu²) in place of 1/(4nu²): false at n = 1, u = 2, 1/8 against 0.0966."),
]
NEBOT = [
    ("Qup_neBot", "(hx : 0 < x)", "(hx : x < 0)",
     "x < 0 in place of 0 < x: false at x = −1, whose small discs miss the quadrant Re z > 0."),
    ("Qdn_neBot", "(hx : 0 < x)", "(hx : x < 0)",
     "x < 0 in place of 0 < x: false at x = −1, whose small discs miss the quadrant Re z > 0."),
]
GROUPS = (PHASE, DOMAIN, CONT, SERIES, NEBOT)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/LemmaB51.lean` (row 13 of
proof/FORMAL.md, Lemma B5.1 (1)–(2) of proof/C_selection.md §10.1; the controls are not copied). This file must
NOT compile. From `lean/`:

    lake env lean review/MustFail1135n.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135n.py`, which copies each true theorem and lemma and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "open Complex Filter Topology Set\n\nnoncomputable section\n\nnamespace DSS.LemmaB51\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end DSS.LemmaB51\n\nend\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135n.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
