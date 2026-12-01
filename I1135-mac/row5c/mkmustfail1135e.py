"""Write review/MustFail1135e.lean: each theorem of DSS/Proposition2Selection.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135e.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Proposition2Selection.lean", encoding="utf-8").read()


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
    ("lwr_deriv", "= -P t * wr f f1 g g1 t", "= P t * wr f f1 g g1 t",
     "The Wronskian's equation with the sign changed: false at R = P = 1, Q = 0, I = ℝ, f = 1, g = e^(−t), t = 0, "
     "where W = −e^(−t) and R(f g'' − f'' g) = e^(−t) (1 vs −1)."),
    ("lspan_of_wr", "(hW : ∀ t ∈ I, wr g g1 k k1 t ≠ 0)", "(hW : ∀ t ∈ I, wr g g1 k k1 t = 0)",
     "Cramer's rule where W = 0: false at R = 1, P = Q = 0, I = ℝ, f = t, g = k = 1."),
    ("abel_const", "μ1 t * R t = μ t * P t", "μ1 t * R t = -μ t * P t",
     "Abel's identity with the factor's sign changed: false at R = P = 1, Q = 0, I = ℝ, f = 1, g = μ = e^(−t), "
     "where μ W = −e^(−2t) is not constant."),
    ("ysol_of_lop", "YSol n s y y1 y2", "YSol (n + 1) s y y1 y2",
     "The equation at n + 1: false at n = 2, s = 0, y = artanh x, which solves the equation at n = 2 "
     "(x²(1 − x²) y'' = 2x³ y'), while at n = 3 the left side gains x y' − y, 2/3 − artanh(1/2) ≠ 0 at x = 1/2."),
    ("R_ne", "Ioo (0 : ℝ) 1", "Ioo (0 : ℝ) 2", "x²(1 − x²) ≠ 0 on (0, 2): false at x = 1."),
    ("ysol_of_sol", "(((n : ℂ) + 1) / 2) (Ioo 0 1)", "(((n : ℂ) + 3) / 2) (Ioo 0 1)",
     "Gauss's equation at κ + 1: false at n = 2, s = 0, w = ₂F₁(1/2, 1; 5/2; t). Row 3's operator on x w(x²) is "
     "4x³ times Gauss's operator at κ on w, so w would solve Gauss's equation at κ and κ + 1, whose difference is w' "
     "= 0, while w'(0) = 1/5."),
    ("wr_Y", "= 2 * (x : ℂ) ^ 3 *", "= (x : ℂ) ^ 3 *",
     "The factor x³: false at w = 1, w' = 0, v = t, v' = 1, x = 1, where W(x, x³) = 2x³ and W(1, t) = 1."),
    ("one_sub_sq_ne", "(hx : x ^ 2 < 1)", "(hx : x ^ 2 ≤ 1)", "1 − x² ≠ 0 for x² ≤ 1: false at x = 1."),
    ("hasDerivAt_muY", "(hx : x ^ 2 < 1)", "(hx : x ^ 2 ≤ 1)",
     "The derivative of μ at x² ≤ 1: false at n = 2, s = −3/2, x = 1, where μ = (1 − x²)^(1/2) and |μ(x)| = "
     "|1 − x²|^(1/2) is not differentiable."),
    ("muY_identity", "(hn : 2 ≤ n)", "(hn : 1 ≤ n)",
     "μ'R = μP at n = 1: false at s = 0, x = 1/2, where n − 2 = 0 in ℕ makes μ = (1 − x²)^(3/2), and the identity "
     "reads −3x³ = −x − 2x³."),
    ("sq_lt_one_of_mem", "Ioo (0 : ℝ) 1", "Ioo (0 : ℝ) 2", "x² < 1 on (0, 2): false at x = 3/2."),
    ("muY_ne", "Ioo (0 : ℝ) 1", "Icc (0 : ℝ) 1", "μ ≠ 0 on [0, 1]: false at n = 3, x = 0."),
    ("abel_Y", "(hn : 2 ≤ n)", "(hn : 1 ≤ n)",
     "Abel's identity at n = 1: false for any two independent solutions, since the equation's Abel factor there is "
     "x⁻¹ (1 − x²)^(3/2 + s), so μ W = K x with K ≠ 0."),
    ("wr_ne_of_ne", "(h₀ : wr f f1 g g1 x₀ ≠ 0)", "(h₀ : wr f f1 g g1 x₀ = 0)",
     "W ≠ 0 everywhere from W(x₀) = 0: false at x = x₀ for any f, g, e.g. f = g = y_r."),
    ("nd_loc", "- ((n : ℂ) + 1) / 2 ≠ 0", "- ((n : ℂ) + 1) / 2 = 0",
     "σ = 0: false at n = 0, s = i, where σ = s + 1 − n/2 = 1 + i."),
    ("basis", "          x ≠ 0", "          x = 0",
     "The basis's Wronskian vanishing: false at n = 2, s = i, x = 1/2, where the true `basis` gives W ≠ 0."),
    ("multiple_of_wr", "(hf0 : ∃ x₀ ∈ Ioo (0 : ℝ) 1, f x₀ ≠ 0 ∨ f1 x₀ ≠ 0)", "(hf0 : ∃ x₀ ∈ Ioo (0 : ℝ) 1, f x₀ = 0 ∨ f1 x₀ = 0)",
     "f vanishing somewhere in place of f ≢ 0: false at f = f' = f'' = 0 (W(f, y) = 0 for every y), y = y_r, "
     "where y_r'(0⁺) = 1."),
    ("yr_eq", "= (x : ℂ) * ₂F₁", "= 2 * (x : ℂ) * ₂F₁",
     "y_r = 2x ₂F₁: false at n = 0, s = −1, x = 1/2, where α = 0 makes ₂F₁ = 1 (1/2 vs 1)."),
    ("ysol_yr", "YSol n s (yr n s)", "YSol (n + 1) s (yr n s)",
     "y_r solving the equation at n + 1: false at n = 2, s = i near x = 0⁺, where the left side gains x y_r' − y_r "
     "= 2x³ F'(x²), and F'(0) = αβ/κ ≠ 0."),
    ("continuousAt_yr", "yr' n s 0 = 1", "yr' n s 0 = 0", "y_r'(0) = 0: false, y_r'(0) = ₂F₁(0) = 1."),
    ("yr_ne", "Ioo (0 : ℝ) 1", "Ioo (0 : ℝ) 0", "A point of (0, 0): false, the interval is empty."),
    ("selection_of_tendsto", "(𝓝 0)", "(𝓝 1)",
     "μ W → 1: false at y = k/K for a solution k with μ W(y_r, k) = K ≠ 0 (`basis` and Abel's identity), where y is "
     "not a multiple of y_r, whose μ W(y_r, y_r) is 0."),
    ("muY_zero", "(hn : 3 ≤ n)", "(hn : 2 ≤ n)", "μ(0) = 0 at n = 2: false at s = 0, where μ(0) = 0⁰ 1² = 1."),
    ("tendsto_muY", "(𝓝 (muY n s 0))", "(𝓝 (muY n s 1))",
     "μ → μ(1) at 0⁺: false at n = 2, s = 0, where μ = (1 − x²)² (1 vs 0)."),
    ("selection", "(hn : 3 ≤ n)", "(hn : 2 ≤ n)",
     "Bounded y and y' select y_r at n = 2: false at y = (1 − x)^(−s), as in `selection_two_control`."),
    ("selection_zero", "(h0 : Tendsto y (𝓝[>] 0) (𝓝 0))", "(h0 : Tendsto y (𝓝[>] 0) (𝓝 1))",
     "y → 1 at 0⁺: false at n = 2, y = (1 − x)^(−s) (`ysol_two`), since every C y_r tends to 0."),
    ("selection_odd", "(hodd : ∀ x, y (-x) = -y x)", "(hodd : ∀ x, y (-x) = y x)",
     "Even y: false at n = 2, y = (1 − x)^(−s) + (1 + x)^(−s), which is even, continuous, solves the equation "
     "(x → −x maps solutions to solutions at n = 2) and tends to 2 at 0⁺, while every C y_r tends to 0."),
    ("ysol_two", "(fun x => s * (1 - (x : ℂ)) ^ (-s - 1))", "(fun x => s * (1 - (x : ℂ)) ^ (-s))",
     "(1 − x)^(−s) with the derivative s(1 − x)^(−s): false at s = 1, x = 1/2 (4 vs 2)."),
]

n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition2Selection.lean` (row 5
of proof/FORMAL.md, the selection at x = 0; the controls are not copied). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135e.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135e.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Proposition2\n\nopen Complex Set Filter Topology Finset\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.Proposition2\n")
open("review/MustFail1135e.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\ntheorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
