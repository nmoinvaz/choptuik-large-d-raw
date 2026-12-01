"""Write review/MustFail1135d.lean: each theorem of DSS/Proposition2Connection.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135d.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Proposition2Connection.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    m = re.search(r":= by\b|:=\n|:= fun\b", b)
    return b[:m.start()], b[m.start():]


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


M = [
    ("Sol.mono", "(hIJ : I ⊆ J)", "(hIJ : J ⊆ I)",
     "Restriction to a larger set: false at a = b = c = 0, J = ∅, I = (0, 1), y = t, y' = 1, y'' = 0, where "
     "Gauss's operator is −t."),
    ("wr_deriv", "= -(c - (a + b + 1) * t) * wr", "= (c - (a + b + 1) * t) * wr",
     "The Wronskian's equation with the sign changed: false at a = b = 0, c = 1, I = (0, 1), f = 1, g = log t, "
     "t = 1/2, where W = 1/t and t(1 − t)W' = −(1 − t)/t (−1 vs 1)."),
    ("ofReal_one_sub", "((1 - t : ℝ) : ℂ)", "((1 + t : ℝ) : ℂ)", "1 − t as 1 + t: false at t = 1."),
    ("one_sub_ne", "(ht : t < 1)", "(ht : t ≤ 1)", "1 − t ≠ 0 for t ≤ 1: false at t = 1."),
    ("span_of_wr", "(hW : ∀ t ∈ I, wr g g1 k k1 t ≠ 0)", "(hW : ∀ t ∈ I, wr g g1 k k1 t = 0)",
     "Cramer's rule where W = 0: false at a = 0, b = −1, c = 0, I = (0, 1), f = t, g = k = 1, as in "
     "`span_of_wr_control`."),
    ("hasDerivAt_dF", "(ddF a b c z) z", "(dF a b c z) z",
     "The derivative of dF as dF: false at a = b = c = 1, z = 0 (1 vs 2)."),
    ("norm_real_lt", "Ioo (0 : ℝ) 1", "Ioo (0 : ℝ) 2", "‖t‖ < 1 on (0, 2): false at t = 3/2."),
    ("norm_one_sub_lt", "Ioo (0 : ℝ) 1", "Ioo (-1 : ℝ) 1", "‖1 − t‖ < 1 on (−1, 1): false at t = −1/2."),
    ("hasDerivAt_one_sub", "(-1) t", "1 t", "The derivative of 1 − t as 1: false, it is −1."),
    ("sol_F", "(fun t => dF a b c t) (fun t => ddF a b c t)", "(fun t => dF a b c t) (fun t => dF a b c t)",
     "₂F₁ with y'' = y': false at a = b = c = 1, t = 1/2, where y' = (1 − t)⁻² and y'' = 2(1 − t)⁻³ (4 vs 16)."),
    ("sol_loc₁", "(loc₁ a b c) (loc₁' a b c)", "(loc₁ a b c) (fun t => 2 * loc₁' a b c t)",
     "loc₁ with its derivative doubled: false at a = b = c = 1, t = 1/2, where loc₁' = −(1/2) ₂F₁(2, 2; 3; 1/2) ≠ 0."),
    ("one_sub_cpow_succ", "* (1 - t)", "* (1 + t)", "The step of the power with 1 + t: false at x = 0, t = 1/2 (1/2 vs "
     "3/2)."),
    ("sol_loc₂", "(loc₂ a b c) (loc₂' a b c)", "(loc₂ a b c) (fun t => 2 * loc₂' a b c t)",
     "loc₂ with its derivative doubled: false at a = b = 1, c = 1/2, t = 1/2, where loc₂ = t^(1/2) (1 − t)^(−3/2) "
     "(₂F₁(a, b; b; z) = (1 − z)^(−a)) has a non-zero derivative."),
    ("wr_loc_eq", "= (1 - (t : ℂ)) ^ (-(a + b - c) - 1) *", "= (1 - (t : ℂ)) ^ (-(a + b - c)) *",
     "W(loc₁, loc₂) with the exponent −σ: false at a = b = 1, c = 3/2 and t near 1⁻, where W ≠ 0 "
     "(`wr_loc_ne_zero`), so V(t) ≠ 0, and the true right side is the mutated one times (1 − t)⁻¹ ≠ 1."),
    ("continuousAt_F_one_sub", "(1 - (t : ℂ))) 1", "(1 - (t : ℂ))) 0",
     "Continuity at t = 0: false at p = q = r = 1, where ₂F₁(1, 1; 1; 1 − t) = 1/t for 0 < t < 2."),
    ("continuousAt_dF_one_sub", "(1 - (t : ℂ))) 1", "(1 - (t : ℂ))) 0",
     "Continuity at t = 0: false at p = q = r = 1, where dF(1, 1, 1, 1 − t) = ₂F₁(2, 2; 2; 1 − t) = 1/t² for "
     "0 < t < 2."),
    ("wrV_continuousAt", "(wrV a b c) 1", "(wrV a b c) 0",
     "V continuous at t = 0: false at a = b = 1, c = 3/2, where V(t) = σ t^(−c) on (0, 1) (Abel's formula: W "
     "= σ t^(−c) (1 − t)^(−σ−1) solves `wr_deriv`'s equation with V(1) = σ) is unbounded as t → 0⁺."),
    ("wrV_one", "= a + b - c", "= a + b + c", "V(1) = a + b + c: false at a = b = 0, c = 1 (−1 vs 1)."),
    ("wr_loc_ne_zero", "(h0 : a + b - c ≠ 0)", "(h0 : a + b - c = 0)",
     "W ≠ 0 near 1 when σ = 0: false at a = b = 1, c = 2, where loc₁ = loc₂ (`wr_loc_control`)."),
    ("analyticAt_F_one_sub", "(1 - (u : ℂ))) 1", "(1 - (u : ℂ))) 0",
     "Analytic at u = 0: false at p = q = r = 1, where ₂F₁(1, 1; 1; 1 − u) = 1/u for 0 < u < 2."),
    ("not_pole_sigma", "(h0 : a + b - c ≠ 0)", "(h0 : a + b - c ≠ 1)",
     "σ off the poles when σ ≠ 1: false at a = b = 1, c = 2, k = 0 (σ = 0)."),
    ("connection", "/ (Gamma a * Gamma b) *", "/ (Gamma a * Gamma b) * 2 *",
     "The connection formula with the coefficient doubled: false at a = b = 1, c = 3/2 (`connection_control`)."),
    ("nd_of_im", "(hr : r.im ≠ 0)", "(hr : r.re ≠ 0)", "ND from Re r ≠ 0: false at p = q = I, r = −1."),
    ("nd_of_re", "(hr : 0 < r.re)", "(hr : 0 ≤ r.re)", "ND from Re r ≥ 0: false at p = q = 1, r = 0."),
    ("lightcone_connection", "Cns n s * ((1 - (t : ℂ))", "2 * Cns n s * ((1 - (t : ℂ))",
     "The coefficient 2 C(n, s): false at n = 0, s = I, where `lightcone_coeff_unique` gives 2 C(0, I) = "
     "C(0, I), while C(0, I) ≠ 0 (`Cns_ne_zero` at ω = μ = 1)."),
    ("lightcone_connection_y", "Cns n s * ((1 - (x : ℂ) ^ 2)", "2 * Cns n s * ((1 - (x : ℂ) ^ 2)",
     "The coefficient 2 C(n, s) for y: false at n = 0, s = I, since dividing by x and putting t = x² gives the "
     "mutated `lightcone_connection`."),
]

n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition2Connection.lean` (row 5
of proof/FORMAL.md, the connection formula; the controls are not copied). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135d.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135d.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Proposition2\n\nopen Complex Set Filter Topology Finset\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.Proposition2\n")
open("review/MustFail1135d.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\ntheorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
