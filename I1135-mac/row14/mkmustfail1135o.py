"""Write review/MustFail1135o.lean: each theorem and lemma of DSS/LemmaB8.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r14/mkmustfail1135o.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/LemmaB8.lean", encoding="utf-8").read()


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


POLAR = [
    ("pol_re", "r * Real.cos φ", "r * Real.sin φ", "sin in place of cos: false at r = 1, φ = 0, 1 against 0."),
    ("pol_im", "r * Real.sin φ", "r * Real.cos φ", "cos in place of sin: false at r = 1, φ = 0, 0 against 1."),
    ("norm_pol", "(hr : 0 ≤ r)", "(hr : r ≤ 0)", "r ≤ 0 in place of 0 ≤ r: false at r = −1, φ = 0, 1 against −1."),
    ("arg_pol", "(h2 : φ ≤ Real.pi)", "(h2 : φ ≤ 2 * Real.pi)",
     "φ ≤ 2π in place of φ ≤ π: false at r = 1, φ = 3π/2, where arg(−i) = −π/2."),
    ("pol_norm_arg", "pol ‖x‖ (arg x) = x", "pol ‖x‖ (2 * arg x) = x",
     "2 arg x in place of arg x: false at x = i, where e^{iπ} = −1."),
    ("Q_eq", "‖1 - pol r φ ^ 2‖ ^ 2", "‖1 + pol r φ ^ 2‖ ^ 2",
     "1 + z² in place of 1 − z²: false at r = 1, φ = 0, 4 against Q = 0."),
    ("re_Phi", "Real.log ‖1 - z ^ 2‖ / 2", "Real.log ‖1 - z ^ 2‖ / 4",
     "¼ ln|1 − z²| in place of ½ ln|1 − z²|: false at z = 2, where ln 3 ≠ 0."),
    ("re_Phi_pol", "= F r φ", "= F r (2 * φ)",
     "F(r, 2φ) in place of F(r, φ): false at r = 2, φ = π/4, where Q = 17 against 25."),
    ("re_Phi_conj", "(Phi (conj z)).re = (Phi z).re", "(Phi (conj z)).im = (Phi z).im",
     "Im in place of Re: false at z = i, where Im Φ(±i) = ±π/2."),
    ("Q_pos", "(h2 : pol r φ ≠ -1)", "(h2 : pol r φ ≠ 2)",
     "pol ≠ 2 in place of pol ≠ −1: false at r = 1, φ = π, where pol = −1 and Q = 0."),
    ("one_le_Q", "(hc : Real.cos (2 * φ) ≤ 0)", "(hc : Real.cos (2 * φ) ≤ 1)",
     "cos 2φ ≤ 1 in place of cos 2φ ≤ 0: false at t = 1, φ = 0, where Q = 0."),
    ("ray_mono", "(hc : Real.cos (2 * α) ≤ 0)", "(hc : Real.cos (2 * α) ≤ 1)",
     "cos 2α ≤ 1 in place of cos 2α ≤ 0: false at α = π/6, t₁ = 2, t₂ = 4 (`control_ray_below`)."),
    ("arc_anti", ": F r ψ₁ ≤ F r ψ₂", ": F r ψ₂ ≤ F r ψ₁",
     "Re Φ falling clockwise: false at r = 2, ψ₂ = 0, ψ₁ = π/4, Q = 9 against 17 (`control_arc_ccw`)."),
]
PATH = [
    ("alpha_gt", "Real.pi / 4 < alpha κ", "Real.pi / 3 < alpha κ",
     "π/3 in place of π/4: false at κ = π/8, where α = 5π/16 < π/3."),
    ("alpha_lt", "alpha κ < Real.pi / 2", "alpha κ < Real.pi / 3",
     "π/3 in place of π/2: false at κ = π/5, where α = 7π/20 > π/3."),
    ("cos_two_alpha", "Real.cos (2 * alpha κ) < 0", "Real.cos (alpha κ) < 0",
     "cos α in place of cos 2α: false at every κ, since 0 < α < π/2."),
    ("sin_sq_alpha", "1 / 2 < Real.sin (alpha κ) ^ 2", "1 / 2 < Real.cos (alpha κ) ^ 2",
     "cos² in place of sin²: false at every κ, since α > π/4."),
    ("norm_pol_sub_one_sq", "r ^ 2 - 2 * r * Real.cos φ + 1", "r ^ 2 + 2 * r * Real.cos φ + 1",
     "+2r cos φ in place of −2r cos φ: false at r = 1, φ = 0, 0 against 4."),
    ("Sig_ne_one", "(hδ : 0 < δ)", "(hδ : 0 ≤ δ)",
     "0 ≤ δ in place of 0 < δ: false at δ = 0, κ = π/8, R = 1, x = 1 ∈ Σ⁺."),
    ("Sig_ne_neg_one", "(hκ : κ ∈ Ioo 0 (Real.pi / 4))", "(hκ : κ ∈ Ioo 0 (2 * Real.pi))",
     "κ < 2π in place of κ < π/4: false at κ = 3π/2, δ = 1, R = 1, where α = π and x = −1 ∈ Σ⁺."),
    ("Sig_ne_zero", "x ≠ 0", "x ≠ 1", "x ≠ 1 in place of x ≠ 0: false at δ = 0, κ = π/8, R = 1, x = 1."),
    ("Q_pos_of_mem", "(hδ : 0 < δ)", "(hδ : 0 ≤ δ)",
     "0 ≤ δ in place of 0 < δ: false at δ = 0, κ = π/8, R = 1, r = 1, φ = 0, where Q = 0."),
    ("ray_mem", "(hδ : δ ∈ Ioo 0 (1 / 4))", "(hδ : δ ∈ Ioo 0 4)",
     "δ < 4 in place of δ < ¼: false at κ = π/8, δ = 3, R = 3, x = 3, t = 1, where |e^{iα} − 1| < 1.12 < 3/2."),
    ("arc_mem", "(h1 : ψ ≤ alpha κ)", "(h1 : ψ ≤ Real.pi)",
     "ψ ≤ π in place of ψ ≤ α: false at κ = π/8, δ = 1/10, R = 1, x = ½, ψ = π, where arg(−½) = π > α."),
    ("Ppath_zero", "Ppath κ x 0 = 0", "Ppath κ x 0 = x", "x in place of 0: false at x = 1."),
    ("Ppath_end", "Ppath κ x (plen κ x) = x", "Ppath κ x ‖x‖ = x",
     "‖x‖ in place of the length: false at κ = π/8, x = 1, where P_x(1) = e^{iα}."),
    ("Ppath_continuous", "Continuous (Ppath κ x)", "Continuous (fun τ => arg (Ppath κ x τ))",
     "arg P_x in place of P_x: false at κ = π/8, x = 1, where arg jumps from arg 0 = 0 to α at τ = 0."),
    ("Ppath_mem", "(h0 : 0 < τ)", "(h0 : 0 ≤ τ)",
     "0 ≤ τ in place of 0 < τ: false at τ = 0, κ = π/8, δ = 1/10, R = 1, x = ½, where P_x(0) = 0 ∉ Σ⁺."),
    ("lemmaB81", "(Ioc 0 (plen κ x))", "(Icc 0 (plen κ x))",
     "Icc in place of Ioc: false at κ = π/8, δ = 1/10, R = 1, x = ½, where Re Φ(0) = 0 in Mathlib (log 0 = 0) and "
     "Re Φ(P_x(τ)) < 0 for small τ > 0."),
    ("lemmaB81_log", "(Ioc 0 (plen κ x))", "(Icc 0 (plen κ x))",
     "Icc in place of Ioc: false at κ = π/8, δ = 1/10, R = 1, x = ½, where log 0 = 0 and Re log(τe^{iα}) = ln τ "
     "< 0."),
    ("kernel_le_one", "(hn : 0 ≤ n)", "(hn : n ≤ 0)",
     "n ≤ 0 in place of 0 ≤ n: false at n = −1, κ = π/8, δ = 1/10, R = 1, x = ½, τ = 1/10, where Re Φ(P_x(τ)) < "
     "Re Φ(x) gives a kernel above 1."),
    ("bkernel_le_one", "(hn : 0 ≤ n)", "(hn : n ≤ 0)",
     "n ≤ 0 in place of 0 ≤ n: false at n = −1, κ = π/8, δ = 1/10, R = 1, x = ½, τ = 1/10, where the kernel is "
     "5."),
]
ANTI = [
    ("normSq_one_sub", "normSq u + 1 - 2 * u.re", "normSq u + 1 + 2 * u.re",
     "+2 Re u in place of −2 Re u: false at u = 1, 0 against 4."),
    ("re_Phi_log_ratio", "/ normSq (1 - z ^ 2)) / 4", "/ normSq (1 - z ^ 2)) / 2",
     "½ in place of ¼: false at z = 2, ½ ln(4/3) against ln(4/3)."),
    ("re_Phi_eq_zero_iff", "(z ^ 2).re = 1 / 2", "(z ^ 2).re = 1",
     "Re z² = 1 in place of ½: false at z = 1/√2, where Re Φ = 0."),
    ("re_Phi_neg_iff", "(z ^ 2).re < 1 / 2", "(z ^ 2).re < 1",
     "Re z² < 1 in place of ½: false at z = 9/10, where Re Φ = ln 0.9 − ½ ln 0.19 > 0."),
    ("re_sq_pol", "r ^ 2 * Real.cos (2 * φ)", "r ^ 2 * Real.cos φ",
     "cos φ in place of cos 2φ: false at r = 1, φ = π/2, −1 against 0."),
    ("antiStokes_polar", "φ = curve r", "φ = 2 * curve r",
     "2c(r) in place of c(r): false at r = 1, φ = π/6, where Re(e^{iπ/3}) = ½ and 2c(1) = π/3."),
    ("antiStokes_Sig", "1 ≤ 2 * ‖x‖ ^ 2", "1 ≤ ‖x‖ ^ 2",
     "1 ≤ |x|² in place of 1 ≤ 2|x|²: false at κ = π/8, δ = 1/10, R = 1, x = 1/√2, where Re Φ = 0 and c = 0."),
    ("curve_start", "curve (1 / √2) = 0", "curve 1 = 0", "c(1) in place of c(1/√2): false, c(1) = π/6."),
    ("curve_nonneg", "0 ≤ curve r", "0 < curve r", "0 < c(r): false at r = 1/√2, where c = 0."),
    ("curve_lt", "curve r < Real.pi / 4", "curve r < Real.pi / 6",
     "π/6 in place of π/4: false at r = 10, where c ≈ 0.783."),
    ("two_sq_ge", "(hr : 1 / √2 ≤ r)", "(hr : 1 / 2 ≤ r)", "½ ≤ r in place of 1/√2 ≤ r: false at r = ½."),
    ("curve_strictMonoOn", "(Ici (1 / √2))", "(Ici (1 / 2))",
     "[½, ∞) in place of [1/√2, ∞): false, c = 0 on [½, 1/√2]."),
    ("curve_continuousOn", "(Ioi 0)", "(Ici 0)",
     "[0, ∞) in place of (0, ∞): false at r = 0, where c(0) = π/4 in Mathlib (1/0 = 0) and c = 0 on (0, ½]."),
    ("curve_tendsto", "(𝓝 (Real.pi / 4))", "(𝓝 (Real.pi / 2))", "π/2 in place of π/4: false, the limit is π/4."),
    ("norm_sub_one_sq_of_re", "2 / 25 ≤ ‖z - 1‖ ^ 2", "1 / 10 ≤ ‖z - 1‖ ^ 2",
     "1/10 in place of 2/25: false at z = 1/√2, where |z − 1|² = 3/2 − √2 ≈ 0.086."),
    ("curve_mem", "(h1 : 1 / √2 ≤ r)", "(h1 : 1 / 2 ≤ r)",
     "½ ≤ r in place of 1/√2 ≤ r: false at κ = π/8, δ = 1/10, R = 1, r = ½, where Re Φ(½) = ln ½ − ½ ln ¾ < 0."),
    ("one_le_two_sq_iff", "↔ 1 / √2 ≤ r", "↔ 1 / 2 ≤ r", "½ in place of 1/√2: false at r = ½."),
    ("lemmaB82_antiStokes", "x = pol r (curve r)", "x = pol r (2 * curve r)",
     "2c(r) in place of c(r): false at κ = π/8, δ = 1/10, R = 1, x = e^{iπ/6}, where Re Φ = 0."),
]
STOKES = [
    ("re_pos_of_Sig", "(hκ : κ ∈ Ioo 0 (Real.pi / 4))", "(hκ : κ ∈ Ioo 0 (2 * Real.pi))",
     "κ < 2π in place of κ < π/4: false at κ = π, δ = 1/10, R = 1, x = e^{3iπ/4}."),
    ("im_wC", "-arg (1 - (z ^ 2)⁻¹) / 2", "arg (1 - (z ^ 2)⁻¹) / 2",
     "+arg in place of −arg: false at z = 1 + i, where 1 − z⁻² = 1 + i/2."),
    ("chi_upper", "wC z = Phi z - Real.pi / 2 * I", "wC z = Phi z + Real.pi / 2 * I",
     "Φ + iπ/2 in place of Φ − iπ/2: false at z = 1 + i."),
    ("chi_seg", "(h1 : X < 1)", "(h1 : X < 2)",
     "X < 2 in place of X < 1: false at X = 3/2, where w is real and Φ − iπ/2 has Im −π."),
    ("chi_edge", "(𝓝 (wC x))", "(𝓝 (wC x + Real.pi * I))",
     "w + iπ in place of w: false at every x > 1, the limit being w(x)."),
    ("chi_continuousOn", "(hδ : 0 < δ)", "(hδ : 0 ≤ δ)",
     "0 ≤ δ in place of 0 < δ: false at δ = 0, κ = π/8, R = 1, where 1 ∈ Σ⁺, w(1) = 0 and |w| → ∞ at 1."),
    ("w_pos", "(hX : 1 < X)", "(hX : 0 < X)", "0 < X in place of 1 < X: false at X = ½, where w = −½ ln 3."),
    ("lemmaB82_stokes", "x.im = 0 ∧ 1 < x.re", "x.im = 0",
     "Without 1 < Re x: false at κ = π/8, δ = 1/10, R = 1, x = ½, where Im w = −π/2."),
    ("lemmaB82_stokes_pos", "(hX : 1 < X)", "(hX : 0 < X)",
     "0 < X in place of 1 < X: false at X = ½, where w = −½ ln 3 < 0."),
    ("wC_I", "((-Real.log 2 / 2 : ℝ) : ℂ)", "((Real.log 2 / 2 : ℝ) : ℂ)",
     "+½ ln 2 in place of −½ ln 2: false, ln 2 ≠ 0."),
    ("real_mem", "(h0 : 0 < X)", "(h0 : 0 ≤ X)",
     "0 ≤ X in place of 0 < X: false at X = 0, κ = π/8, δ = 1/10, R = 1, since 0 ∉ Σ⁺."),
    ("pol_sq", "pol (r ^ 2) (2 * ψ)", "pol (r ^ 2) ψ", "ψ in place of 2ψ: false at r = 1, ψ = π/2, −1 against i."),
    ("udir_mem", "(hψ : ψ ∈ Ioc (Real.pi / 4) (alpha κ))", "(hψ : ψ ∈ Ioc (Real.pi / 4) (Real.pi / 2))",
     "ψ ≤ π/2 in place of ψ ≤ α: false at κ = π/8, δ = 1/10, R = 1, r = 1, ψ = π/2, n = 1, where arg i > α."),
]
GROUPS = (POLAR, PATH, ANTI, STOKES)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/LemmaB8.lean` (row 14 of
proof/FORMAL.md, Lemmas B8.1–B8.2 of proof/C_selection.md §11; the controls are not copied). This file must
NOT compile. From `lean/`:

    lake env lean review/MustFail1135o.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135o.py`, which copies each true theorem and lemma and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "open Complex ComplexConjugate Filter Topology Set\nopen DSS.LemmaB51 (Phi wC w Qup Phi_upper Phi_up Phi_real wC_ofReal im_one_sub_inv_sq)\n\nnoncomputable section\n\nnamespace DSS.LemmaB8\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end DSS.LemmaB8\n\nend\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135o.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
