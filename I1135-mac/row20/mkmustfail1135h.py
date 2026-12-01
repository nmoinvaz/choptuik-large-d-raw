"""Write review/MustFail1135h.lean: each theorem of DSS/Route3Weights.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135h.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Route3Weights.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    m = re.search(r" :=(?=[ \n])", b)
    return b[:m.start()], b[m.start():]


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


M = [
    ("alpha_add_ne", "≠ 0", "≠ 1 / 2", "α_λ + m ≠ ½: false at λω = 0, m = 0, where α_λ = ½."),
    ("beta_add_ne", "≠ 0", "≠ 1", "β_λ + m ≠ 1: false at λω = 0, m = 0, where β_λ = 1."),
    ("a_ne", "≠ 0", "≠ 1 / 2", "a^λ_m ≠ ½: false at λω = 0, m = 0, where a = ½ · 1/1."),
    ("T_ne", "≠ 0", "≠ 1", "T^λ_n ≠ 1: false at n = 0, the empty product."),
    ("rho_zero", "= 1", "= 2", "ρ_0 = 2: false, ρ_0 = T_0/T_0 = 1."),
    ("norm_rho_succ", "(‖a w lam l‖ / ‖a w nu l‖)", "(‖a w nu l‖ / ‖a w lam l‖)",
     "The step ratio inverted: false at ω = 1, λ = 3, ν = 1, l = 0, where |ρ_1| = |a^3_0|/|a^1_0| > 1."),
    ("B2_anti", "(h : |lam| ≤ |nu|)", "(h : |nu| ≤ |lam|)",
     "B2(i)'s decrease for |ν| ≤ |λ|: false at ω = 1, λ = 3, ν = 1, where |ρ_1| > 1 = |ρ_0|."),
    ("B2_le_one", "(h : |lam| ≤ |nu|)", "(h : |nu| ≤ |lam|)",
     "|ρ^λ_l| ≤ 1 for |ν| ≤ |λ|: false at ω = 1, λ = 3, ν = 1, l = 1."),
    ("B2_mono", "(h : |nu| ≤ |lam|)", "(h : |lam| ≤ |nu|)",
     "B2(ii)'s increase for |λ| ≤ |ν|: false at ω = 1, λ = 1, ν = 3, where |ρ_1| = |a^1_0|/|a^3_0| < 1."),
    ("Pn_GammaSeq", "(n.factorial : ℂ)", "((n + 1).factorial : ℂ)",
     "(n + 1)! in place of n!: false at s = 1, n = 1, where Π_2(1) GammaSeq(1, 1) = 2 · ½ = 1."),
    ("norm_Pn_ratio", "‖GammaSeq s n‖ / ‖GammaSeq s' n‖", "‖GammaSeq s' n‖ / ‖GammaSeq s n‖",
     "The GammaSeq ratio inverted: false at s = 1, s′ = 1 + i, n = 1, where the left side is √10/2."),
    ("tendsto_Pn_ratio", "(𝓝 (‖Gamma s‖ / ‖Gamma s'‖))", "(𝓝 (‖Gamma s'‖ / ‖Gamma s‖))",
     "The limit inverted: false at s = 1, s′ = 1 + i, where the limit is 1/|Γ(1 + i)| = 1.9173."),
    ("rho_eq", "(Pn (beta w lam) n / Pn (beta w nu) n)", "(Pn (beta w nu) n / Pn (beta w lam) n)",
     "The β factor inverted: false at ω = 1, λ = 3, ν = 1, n = 1, since β_3² ≠ β_1²."),
    ("B2_tendsto", "(𝓝 (Plim w lam nu))", "(𝓝 (Plim w nu lam))",
     "The limit with λ and ν exchanged: false at ω = 1, λ = 3, ν = 1, where the limit exceeds 1 and the claim is "
     "its inverse."),
    ("B2_le_Plim", "(h : |nu| ≤ |lam|)", "(h : |lam| ≤ |nu|)",
     "|ρ^λ_l| ≤ P for |λ| ≤ |ν|: false at ω = 1, λ = 1, ν = 3, l = 0, where ρ_0 = 1 and P < 1."),
    ("norm_Gamma_half_sq", "Real.pi / Real.cosh", "Real.pi / 2 / Real.cosh",
     "|Γ(½ + iy)|² = π/(2 cosh πy): false at y = 0, where |Γ(½)|² = π."),
    ("norm_Gamma_one_sq", "Real.pi * y / Real.sinh", "2 * Real.pi * y / Real.sinh",
     "|Γ(1 + iy)|² = 2πy/sinh πy: false at y = 1, where the true value is π/sinh π ≠ 0."),
    ("alpha_eq", "= 1 / 2 +", "= 1 +", "α_ν = 1 + iνω/2: false, Re α_ν = ½."),
    ("beta_eq", "= 1 +", "= 2 +", "β_ν = 2 + iνω/2: false, Re β_ν = 1."),
    ("norm_Gamma_ab_sq", "Real.pi ^ 2 * (nu * w) /", "Real.pi * (nu * w) /",
     "π in place of π²: false at ν = ω = 1."),
    ("Plim_sq", "nu * Real.sinh (Real.pi * ((nu + 2) * w)) / ((nu + 2) * Real.sinh",
     "(nu + 2) * Real.sinh (Real.pi * ((nu + 2) * w)) / (nu * Real.sinh",
     "The prefactor (ν + 2)/ν in place of ν/(ν + 2): false at ν = ω = 1, where it is 9 times the true value."),
    ("sinh_ratio_le", "(1 - Real.exp", "(1 + Real.exp",
     "1 + e^{−2A} in the denominator: false at A = 1, B = 0, where the left side is 1 and the right 0.88."),
    ("Plim_sq_le", "Real.exp (2 * Real.pi * w) /", "Real.exp (Real.pi * w) /",
     "e^{πω} in place of e^{2πω}: false at ω = ν = 1, where P_3² = 178.83 and the bound is 23.18."),
    ("pi_ω_eq", "2 * Real.pi ^ 2 / 1.64389375", "Real.pi ^ 2 / 1.64389375", "πω = π²/T_Δ: false, πω = 2π²/T_Δ."),
    ("pi_ω_le", "≤ 12.0075940445", "≤ 12.00759404", "πω ≤ 12.00759404: false, πω = 12.0075940444."),
    ("pi_ω_ge", "12 ≤", "12.01 ≤", "πω ≥ 12.01: false, πω = 12.0075940444."),
    ("exp_pi_ω_le", "≤ 163995.5", "≤ 163995.4", "e^{πω} ≤ 163995.4: false, e^{πω} = 163995.463."),
    ("exp_neg_le", "(hy : 72 ≤ y)", "(hy : 18 ≤ y)", "e^{−y} ≤ 10⁻⁸ for y ≥ 18: false at y = 18, e^{−18} = "
     "1.52×10⁻⁸."),
    ("P_le", "≤ Psup", "≤ 127000", "P_{ν+2} ≤ 127000: false at ν = 3, where P_5 = 127030.34."),
    ("weight_minus", "(hnu : 1 ≤ nu)", "(hnu : 0 ≤ nu)",
     "The bound 1 for ν ≥ 0: false at ω = 1, ν = 0, l = 1, where |ρ^{−2}_1| = |a^{−2}_0|/|a^0_0| > 1."),
    ("weight_plus", "≤ Psup * nu", "≤ 127000 * nu",
     "The weight 127000: false at ν = 3 for large j, since |ρ_j| increases to P_5 = 127030.34."),
    ("a_neg", "= (starRingEnd ℂ) (a w lam m)", "= a w lam m",
     "a^{−λ} = a^λ: false at ω = λ = 1, m = 0, where a^1_0 = (1 + 3i)/4 is not real."),
    ("T_neg", "= (starRingEnd ℂ) (T w lam n)", "= T w lam n",
     "T^{−λ} = T^λ: false at ω = λ = 1, n = 1, where T^1_1 = (1 + 3i)/4."),
    ("norm_T_pm", "(hp : |p| = 1)", "(hp : |p| = 3)",
     "|T^p_n| = t_n for |p| = 3: false at ω = 1, p = 3, n = 1, since |a^3_0| > |a^1_0|."),
    ("norm_T_rho", "‖rho w mu nu k‖ * ‖T w nu k‖", "‖rho w nu mu k‖ * ‖T w nu k‖",
     "ρ^ν over T^μ in place of ρ^μ over T^ν: false at ω = 1, μ = 3, ν = 1, k = 1, since |T^3_1| ≠ |T^1_1|."),
    ("B3_ratio", "(hnu : 1 ≤ |nu|)", "(hnu : 0 ≤ |nu|)",
     "The ratio bound for every ν: false at ω = 1, ν = 0, k = 0, N = 1 (`B3_control`)."),
    ("B3", "(hc : c ≤ N)", "(hc : N ≤ c)",
     "B3 for c ≥ N: false at ω = 1, ν = μ = 3, p = q = P = 1, i = k = N = 0, c = 1, where the left side is "
     "|a^3_0| > r_0."),
    ("B3_le", "(hmu : |mu| ≤ |nu|)", "(hmu : |nu| ≤ |mu|)",
     "P_μ = 1 for |ν| ≤ |μ|: false at ω = 1, ν = p = q = 1, μ = 3, i = k = 0, c = N = 1, where the left side is "
     "|ρ^3_1| > 1."),
    ("B3_plus", "≤ Plim w (nu + 2) nu *", "≤ 1 *",
     "P_{ν+2} replaced by 1: false at ω = 1, ν = p = q = 1, i = k = 0, c = N = 1, where the left side is "
     "|ρ^3_1| > 1."),
    ("B3_phys", "≤ Psup *", "≤ 127000 *",
     "The weight 127000: false at ν = 3, p = q = 1, i = k = 0 and c = N large, where the left side tends to P_5 = "
     "127030.34."),
    ("norm_a_sq", "/ ((m : ℝ) + 1) ^ 2", "/ ((m : ℝ) + 1)",
     "(m + 1) in place of (m + 1)²: false at ω = 0, m = 1, where |a_1|² = 9/4."),
    ("rho_one_gt", "‖rho 1 3 1 1‖", "‖rho 1 1 3 1‖", "|ρ^1_1| > 1 for ν = 3: false, it is at most 1 by B2(i)."),
]
n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Route3Weights.lean` (row 20 of
proof/FORMAL.md, P6 route 3's hand lemmas B2 and B3; the controls are not copied). This file must NOT compile. From
`lean/`:

    lake env lean review/MustFail1135h.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135h.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Route3\n\nopen Complex Finset Filter Topology\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.Route3\n")
open("review/MustFail1135h.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\n(?:@\[[^\]]*\] )?theorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
