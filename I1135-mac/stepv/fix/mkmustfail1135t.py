"""Write review/MustFail1135t.lean: each theorem of DSS/Proposition4.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/r8/mkmustfail1135t.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Proposition4.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n(?=\n|theorem |lemma |def |/--|/-!|set_option |end )").search(src, i + 1)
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


SING = [
    ("tau_re", "= Phi x", "= -Phi x", "−Φ in place of Φ: false at x = 1/2, where Φ = ln(1/2) − ½ ln(3/4) ≠ 0."),
    ("tau_im", "(l + 1 / 2)", "(l - 1 / 2)", "ℓ − ½ in place of ℓ + ½: false at ℓ = 0, where Im τ₀ = −π/2."),
    ("tau_zero", "- I * Real.pi / 2", "+ I * Real.pi / 2", "+iπ/2 in place of −iπ/2: false, Im τ₀ = −π/2."),
    ("tau_neg_one", "+ I * Real.pi / 2", "- I * Real.pi / 2", "−iπ/2 in place of +iπ/2: false, Im τ₋₁ = π/2."),
    ("exp_two_Phi", "(1 - x ^ 2)", "(1 + x ^ 2)", "1 + x² in place of 1 − x²: false at x = 1/2 (1/3 against 1/5)."),
    ("exp_neg_two_tau", "= -((1 - (x : ℂ) ^ 2) / (x : ℂ) ^ 2)", "= (1 - (x : ℂ) ^ 2) / (x : ℂ) ^ 2",
     "+(1 − z)/z in place of −(1 − z)/z: false at x = 1/2, where e^{−2τ_ℓ} = −3."),
    ("w_tau", "w x (tau x l) = 0", "w x (tau x l) = 1", "1 in place of 0: false, τ_ℓ is a zero of w."),
    ("w_eq_zero_iff", "t = tau x l", "t = tau x (2 * l)",
     "τ_{2ℓ} in place of τ_ℓ: false at t = τ₁, a zero of w whose imaginary part −3π/2 is no −π(2ℓ + ½)."),
    ("hasDerivAt_w", "(w x) (-2 *", "(w x) (2 *", "+2z e^{−2t} in place of −2z e^{−2t}: false at x = 1/2, t = 0."),
    ("deriv_w_tau", "HasDerivAt (w x) (2 * (1 - (x : ℂ) ^ 2))", "HasDerivAt (w x) (2 * (1 + (x : ℂ) ^ 2))",
     "2(1 + z) in place of 2(1 − z): false at x = 1/2, since the derivative is unique."),
    ("exp_two_tau", "/ ((x : ℂ) ^ 2 - 1)", "/ (1 - (x : ℂ) ^ 2)",
     "z/(1 − z) in place of z/(z − 1): false at x = 1/2 (1/3 against −1/3)."),
    ("one_sub_exp_eq_zero_iff", "t = I * Real.pi * m", "t = 2 * I * Real.pi * m",
     "2iπm in place of iπm: false at t = iπ, where e^{−2t} = 1."),
]
NEAR = [
    ("norm_tau_sq", "(l + 1 / 2)) ^ 2", "(l + 1)) ^ 2", "ℓ + 1 in place of ℓ + ½: false at ℓ = 0 (π²/4 against π²)."),
    ("norm_tau_neg_one", "‖tau x (-1)‖", "‖tau x (-2)‖",
     "τ₋₂ in place of τ₋₁: false, |τ₋₂|² = Φ² + 9π²/4 and |τ₀|² = Φ² + π²/4."),
    ("norm_tau_ge", "3 * Real.pi / 2 ≤", "2 * Real.pi ≤",
     "2π in place of 3π/2: false at x = 1/√2, ℓ = 1, where Φ = 0 and |τ₁| = 3π/2."),
    ("norm_tau0_lt_pi_iff", "Real.sqrt 3 / 2 * Real.pi", "Real.sqrt 2 / 2 * Real.pi",
     "√2/2 in place of √3/2: false at Φ(x) = 0.8π, where |τ₀|² = 0.89π² < π² and 0.8 > √2/2."),
    ("norm_tau0_gt_pi_iff", "Real.sqrt 3 / 2 * Real.pi", "Real.sqrt 2 / 2 * Real.pi",
     "√2/2 in place of √3/2: false at Φ(x) = 0.8π, where |τ₀| < π and 0.8 > √2/2."),
    ("norm_I_pi_int", "Real.pi * |(m : ℝ)|", "Real.pi * (m : ℝ)", "m in place of |m|: false at m = −1."),
    ("nearest_inside", "σ = tau x 0 ∨ σ = tau x (-1)", "σ = tau x 0",
     "τ₀ alone: false at x = 1/√2, σ = τ₋₁, which has |τ₋₁| = |τ₀| and τ₋₁ ≠ τ₀."),
    ("nearest_outside", "σ = I * Real.pi ∨ σ = -(I * Real.pi)", "σ = I * Real.pi",
     "iπ alone: false at σ = −iπ (m = −1), for any x with |Φ| > (√3/2)π."),
]
BRANCH = [
    ("hasDerivAt_one_sub_exp", ") (2 * Complex.exp", ") (-2 * Complex.exp",
     "−2e^{−2t} in place of 2e^{−2t}: false at t = 0, since the derivative is unique."),
    ("q_of_ne", "Complex.exp (-2 * t)) / t", "Complex.exp (2 * t)) / t",
     "e^{2t} in place of e^{−2t}: false at t = 1 (1 − e^{−2} against 1 − e²)."),
    ("q_zero", "q 0 = 2", "q 0 = 1", "1 in place of 2: false, q(0) = 2."),
    ("differentiable_q", "Differentiable ℂ q", "Differentiable ℂ (fun t => q t / t)",
     "q(t)/t in place of q: false at t = 0, where q(t)/t ~ 2/t is unbounded."),
    ("Hg_real", "Hg x s t = Complex.exp ((1 + s) * t", "Hg x s t = Complex.exp (s * t",
     "st in place of (1 + s)t: false at x = 1/2, s = 0, t = 1, where the sides differ by the factor e."),
    ("ray_signs", "(hu1 : u < 1)", "(hu1 : u < 3)",
     "u < 3 in place of u < 1: false at ℓ = 0, u = 1, where e^{−2τ₀} = −(1 − z)/z is real."),
    ("div_mem_slitPlane", "(h : 0 < a.im * b.im)", "(h : 0 ≤ a.im * b.im)",
     "0 ≤ in place of 0 <: false at a = −1, b = 1."),
    ("log_div_of_im", "(h : 0 < a.im * b.im)", "(h : 0 ≤ a.im * b.im)",
     "0 ≤ in place of 0 <: false at a = −1, b = −i, where Log(a/b) = −iπ/2 and Log a − Log b = 3iπ/2."),
    ("tau_im_ne_zero", "(tau x l).im ≠ 0", "(tau x l).re ≠ 0", "Re in place of Im: false at x = 1/√2, where Φ = 0."),
    ("tau_ne_zero", "tau x l ≠ 0", "tau x l ≠ tau x 0", "τ₀ in place of 0: false at ℓ = 0."),
    ("tau_arg_ne_pi", "≠ Real.pi", "≠ -(Real.pi / 2)", "−π/2 in place of π: false at x = 1/√2, ℓ = 0, where τ₀ = −iπ/2."),
    ("q_tau", "(((x ^ 2)⁻¹ : ℝ) : ℂ)", "((x ^ 2 : ℝ) : ℂ)",
     "z in place of 1/z: false at x = 1/2, where q(τ_ℓ) = 4/τ_ℓ."),
    ("q_ray_slit", "(hl : l = 0 ∨ l = -1)", "(hl : l = 0 ∨ l = 1)",
     "ℓ = 1 in place of ℓ = −1: false at x = 1/√2, ℓ = 1, u = 2/3, where uτ₁ = −iπ and q = 0."),
    ("w_ray_slit", "(hu1 : u < 1)", "(hu1 : u ≤ 1)", "u ≤ 1 in place of u < 1: false at u = 1, where w = 0."),
    ("differentiableAt_Hg", "(hw : w x t ∈ slitPlane)", "(hw : w x t ≠ 0)",
     "w ≠ 0 in place of w in the slit plane: false at x = 1/2, s = 0, t = τ₀ − 1/10, where w = (1 − z)(1 − e^{1/5}) "
     "< 0 and H = e^t w^{−1/2} jumps across the cut."),
    ("branch", "Hg x s 0 = (2 : ℂ) ^ (s / 2)", "Hg x s 0 = (2 : ℂ) ^ s", "2^s in place of 2^{s/2}: false at s = 2."),
    ("Hg_ray", "Complex.exp ((1 + s) * ((u : ℂ) * tau x l)", "Complex.exp (s * ((u : ℂ) * tau x l)",
     "s in place of 1 + s: false at x = 1/2, s = 0, u = 1/2, where the sides differ by e^{uτ}, of modulus e^{Φ/2} ≠ 1."),
    ("h_limit", "(((1 - u : ℝ) : ℂ) ^ ((1 + s) / 2))", "(((1 - u : ℝ) : ℂ) ^ ((2 + s) / 2))",
     "(1 − u)^{(2+s)/2} in place of (1 − u)^α: false, the limit is then 0 and h_ℓ ≠ 0."),
]
CONST = [
    ("log_neg_tau_zero", "+ Real.pi * I", "- Real.pi * I", "−iπ in place of +iπ: false, 2iπ ≠ 0."),
    ("log_neg_tau_neg_one", "- Real.pi * I", "+ Real.pi * I", "+iπ in place of −iπ: false, 2iπ ≠ 0."),
    ("K_identity", "^ (-1 - s)", "^ (1 - s)",
     "(1 − z)^{1−s} in place of (1 − z)^{−1−s}: false at x = 1/2, s = 0, where the sides differ by (3/4)²."),
    ("term_identity", "tau x l ^ (-(k + s + 1 / 2))", "tau x l ^ (-(k + s))",
     "τ^{−(k+s)} in place of τ^{−(k+s+½)}: false at s = k = 0, where the sides differ by τ_ℓ^{−1/2} ≠ 1."),
]
WEIGHT = [
    ("tau_zero_conj", "tau x 0 = (starRingEnd ℂ) (tau x (-1))", "tau x 0 = tau x (-1)",
     "no conjugate: false, Im τ₀ = −π/2 and Im τ₋₁ = π/2."),
    ("arg_tau_neg_one_mem", "(tau x (-1)).arg < Real.pi", "(tau x (-1)).arg < Real.pi / 2",
     "π/2 in place of π: false at x = 1/√2, where τ₋₁ = iπ/2."),
    ("arg_tau_zero", "= -(tau x (-1)).arg", "= (tau x (-1)).arg",
     "no minus sign: false, arg τ₋₁ ∈ (0, π) is not 0."),
    ("weight", "(Real.pi - (tau x (-1)).arg)", "(Real.pi / 2 - (tau x (-1)).arg)",
     "π/2 in place of π: false at s = i, k = 0, where the factors differ by e^π and both terms are non-zero."),
    ("weight_lt_one_iff", "↔ 0 < s.im", "↔ 0 ≤ s.im", "0 ≤ Im s in place of 0 < Im s: false at s = 0."),
]
GAMMA = [
    ("Gamma_add_nat_succ", "Finset.range (n + 1)", "Finset.range n",
     "range n in place of range (n + 1): false at a = n = 1 (Γ(3) = 2 against Γ(1) = 1)."),
    ("R_tendsto", "(𝓝 1)", "(𝓝 2)", "2 in place of 1: false at a = 1, since a limit is unique."),
    ("add_nat_ne_zero", "(ha : a.im ≠ 0)", "(ha : a.re ≠ 0)", "Re in place of Im: false at a = −1, m = 1."),
    ("gamma_ratio", "Complex.Gamma ((s + 1 / 2) + n + 1)", "Complex.Gamma ((s + 3 / 2) + n + 1)",
     "s + 3/2 in place of s + ½: false at s = i, where the ratio is then about 1/n and tends to 0."),
]
PRODUCT = [
    ("fact_ratio", "≤ j * k.factorial", "≤ k.factorial", "no factor j: false at j = k = 2 (4 against 2)."),
    ("pow_ratio", "((j : ℝ) + 1) ^ |p| * ((k : ℝ) + 1) ^ p", "((k : ℝ) + 1) ^ p",
     "no factor (j + 1)^|p|: false at p = −1, j = k = 1 (1 against 1/2)."),
    ("pow_le_nat", "((j : ℝ) + 1) ^ (⌈|p|⌉₊ + 1)", "((j : ℝ) + 1) ^ ⌈|p|⌉₊",
     "exponent ⌈|p|⌉ in place of ⌈|p|⌉ + 1: false at p = 0, j = 2 (2 against 1)."),
    ("product_bound", "(hρ : ρA < ρ)", "(hρ : ρA ≤ ρ)",
     "ρ_A ≤ ρ in place of ρ_A < ρ: false at ρ_A = ρ = 1, a_k = b_k = k!, p = 0, C = D = 1 (`control_product`)."),
    ("product_lemma", "(hρ : ρA < ρ)", "(hρ : ρA ≤ ρ)",
     "ρ_A ≤ ρ in place of ρ_A < ρ: false at ρ_A = ρ = 1, a_k = b_k = k!, p = 0, c = C = D = 1 (`control_product`)."),
]
INTERVAL = [
    ("abs_Phi_lt_iff", "1 / (1 + Real.exp (Real.sqrt 3 * Real.pi)) < x ^ 2",
     "1 / (1 + Real.exp (Real.sqrt 2 * Real.pi)) < x ^ 2",
     "√2π in place of √3π in the lower end: false at x = 0.09, where x² = 0.0081 lies between 1/(1 + e^{√3π}) "
     "and 1/(1 + e^{√2π}) > 1/87."),
    ("abs_Phi_lt_iff'", "↔ xm < x ∧ x < xp", "↔ xm < x ∧ x < 1",
     "x < 1 in place of x < x₊: false at x = 0.999 > x₊."),
    ("exp_sqrt3_pi_bounds", "Real.exp (Real.sqrt 3 * Real.pi) < 231", "Real.exp (Real.sqrt 3 * Real.pi) < 230.7",
     "230.7 in place of 231: false, e^{√3π} = 230.76."),
    ("xm_xp_bounds", "0.9978 < xp", "0.998 < xp", "the paper's 0.998 in place of 0.9978: false, x₊ = 0.99784."),
]
GAP = [
    ("Kc_ne_zero", "Kc s l ≠ 0", "‖Kc s l‖ ≠ 1", "‖K_ℓ‖ ≠ 1 in place of K_ℓ ≠ 0: false at s = −1/2, where ‖K_ℓ‖ = 1."),
    ("tau_cpow_ne_zero", "tau x l ^ w ≠ 0", "tau x l ^ w ≠ 1", "1 in place of 0: false at w = 0."),
    ("neg_one_term_not_small", "‖Kc s (-1) * tau x (-1) ^", "‖Kc s (-2) * tau x (-2) ^",
     "ℓ = −2 in place of ℓ = −1: false, since |τ₋₂| > |τ₀| makes that term geometrically small against the ℓ = 0 term."),
    ("term_conj", "(starRingEnd ℂ) (Kc s 0", "(Kc s 0",
     "no conjugate on the right: false at s = k = 0, where the sides are −2^{−1/2} times τ₋₁^{−1/2} and τ₀^{−1/2}, "
     "conjugates that are not real."),
]
GROUPS = (SING, NEAR, BRANCH, CONST, WEIGHT, GAMMA, PRODUCT, INTERVAL, GAP)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition4.lean` (row 8 of
proof/FORMAL.md, Proposition 4 of paper/math: the singularities, the nearest ones, the branch along the rays, the
constants K_ℓ, the ℓ = −1 weight, the Gamma ratio, Lemma product and the x-interval; the controls are not copied).
This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135t.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135t.py`, which copies each true theorem and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Proposition4\n\nopen Complex Filter Topology Set\n\nnoncomputable section\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end\n\nend DSS.Proposition4\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135t.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
