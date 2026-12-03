"""Write the #1135 review files of Proposition 4 step (iv) (FORMAL.md row 8): review/MustFail1135bi.lean,
MustFail1135bj.lean and MustFail1135bk.lean, each theorem of DSS/Proposition4Binet.lean copied with one change to its
statement under its own proof script (sections 1-2, 3 and 4-5 of the module), and review/Axioms1135bi.lean
(`#print axioms` for every theorem of the module). Blocks are found by position, with the qualified name from the
namespace stack, and each file keeps the module's namespace, open, section and variable lines. Run from lean/:
    python3 scratch1135/binet/review/mkreview1135bi.py [--dev] [bi=E] [bj=E] [bk=E]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/binet/review/dev_*.lean
with `import DSS.Proposition4Binet` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
MOD = "Proposition4Binet"
G = "DSS.Proposition4Binet."
MP = "`check_binet_mp.py --part=points`"

MUTS = {
    # section 1
    G + "weight_le": ("r ^ j / (j.factorial : ℝ) ≤ r ^ i", "r ^ j / (j.factorial : ℝ) < r ^ i",
                      "< in place of ≤: false at r = 0, i = j = 0, where both sides are 1."),
    G + "norm_coeff_mul_le": ("∑ i ∈ Finset.range (j + 1), ‖", "∑ i ∈ Finset.range j, ‖",
                              "range j in place of range (j + 1): false at f = g = 1, j = 0, 1 against the empty "
                              "sum 0."),
    G + "wsum_nonneg": ("0 ≤ wsum r n f", "0 < wsum r n f", "< in place of ≤: false at f = 0."),
    G + "wsum_mul": ("wsum r n (f * g) ≤ wsum", "wsum r n (f * g) < wsum",
                     "< in place of ≤: false at f = g = 1, where both sides are 1 (`wsum_one`)."),
    G + "wsum_one": ("wsum r n 1 = 1", "wsum r n 1 = (n : ℝ) + 1",
                     "n + 1 in place of 1: false at r = 0, n = 1, where the sum is 1 + 0."),
    G + "wsum_pow": ("≤ wsum r n f ^ k", "≤ wsum r n f ^ (k + 1)",
                     "k + 1 in place of k: false at f = 0, k = 0, where f⁰ = 1 has weighted sum 1."),
    G + "term_le_wsum": ("≤ wsum r n f", "≤ wsum r (n - 1) f",
                         "n − 1 in place of n: false at n = 1, r = 1, f = X, 1 against 0."),
    G + "pexp_bound": ("(hr : 0 < r)", "(hr : 0 ≤ r)",
                       "r = 0 allowed: false at r = 0, C = R = 1, ℓ₁ = 1 and ℓ_j = 0 otherwise, n = 1, where "
                       "b₁ = 1 and the bound is e · 1!/0 = 0 in Lean."),
    # section 2
    G + "isBigO_cpow_nat": ("fun ε : ℝ => ε ^ N", "fun ε : ℝ => ε ^ (N + 1)",
                            "ε^(N + 1) in place of ε^N: false at N = 0, where 1 is not O(ε)."),
    G + "pow_isBigO_pow": ("(h : m ≤ k)", "(h : k ≤ m)", "k ≤ m in place of m ≤ k: false at k = 0, m = 1."),
    G + "tendsto_pow_nhdsGT": ("(hN : 0 < N)", "(hN : 0 ≤ N)", "N = 0 allowed: false at N = 0, where ε⁰ = 1."),
    G + "coeff_mk_pow_eq_zero": ("(h : d < k)", "(h : d ≤ k)",
                                 "d = k allowed: false at d = k = 1, ℓ₁ = 1 and ℓ_j = 0 otherwise, where the "
                                 "coefficient of X in X is 1."),
    G + "pexp_eq_sum": ("(h : d < N)", "(h : d ≤ N)",
                        "d = N allowed: false at d = N = 1, ℓ₁ = 1 and ℓ_j = 0 otherwise, where b₁ = 1 and the sum "
                        "over k < 1 is 0."),
    G + "coeff_trunc_pow": ("(h : d < N)", "(h : d ≤ N)",
                            "d = N allowed: false at d = N = 1, k = 1, f = X, where the truncation of X below "
                            "degree 1 is 0."),
    G + "eval_trunc": ("∑ j ∈ Finset.range N, ℓ j * x ^ j", "∑ j ∈ Finset.range (N + 1), ℓ j * x ^ j",
                       "range (N + 1) in place of range N: false at N = 0, ℓ₀ = 1, x = 0, 0 against 1."),
    G + "exp_asymp": ("pexp ℓ j * (ε : ℂ) ^ j", "ℓ j * (ε : ℂ) ^ j",
                      "ℓ in place of its exponential: false at L = 0, ℓ = 0, N = 1, where exp L − 0 = 1 is not "
                      "O(ε)."),
    # section 3
    G + "hasDerivAt_one_sub_exp_neg": ("(Complex.exp (-t)) t", "(-Complex.exp (-t)) t",
                                       "−e^{−t} in place of e^{−t}: false at every t, since derivatives are unique "
                                       "and e^{−t} ≠ 0."),
    G + "E_of_ne": ("(1 - Complex.exp (-t)) / t", "(1 - Complex.exp t) / t",
                    "e^t in place of e^{−t}: false at t = 1, 1 − e^{−1} against 1 − e."),
    G + "E_zero": ("E 0 = 1", "E 0 = -1", "−1 in place of 1: false, since the slope of 1 − e^{−t} at 0 is e⁰ = 1."),
    G + "differentiable_E": ("Differentiable ℂ E", "Differentiable ℂ (fun z : ℂ => (1 - Complex.exp (-z)) / z)",
                             "the quotient in place of its slope: false at 0, where the quotient is 0 by Lean's "
                             "x/0 = 0 and tends to 1."),
    G + "E_ne_zero": ("(hz : ‖z‖ < 2 * Real.pi)", "(hz : ‖z‖ ≤ 2 * Real.pi)",
                      "‖z‖ = 2π allowed: false at z = 2πi, where 1 − e^{−2πi} = 0."),
    G + "exp_neg_lt_one": ("(ht : 0 < t)", "(ht : 0 ≤ t)", "t = 0 allowed: false at t = 0."),
    G + "one_sub_exp_ofReal": ("((1 - Real.exp (-t) : ℝ) : ℂ)", "((1 - Real.exp t : ℝ) : ℂ)",
                               "e^t in place of e^{−t} on the right: false at t = 1."),
    G + "E_ofReal_ne_zero": ("E t ≠ 0", "E (t * Complex.I) ≠ 0", "ti in place of t: false at t = 2π, where E = 0."),
    G + "hasDerivAt_Nn": ("- β * Complex.exp (-t)) t", "+ β * Complex.exp (-t)) t",
                          "+ in place of −: false at β = 1, t = 0, where the derivative is 0 against 2."),
    G + "Nn_zero": ("Nn β 0 = 0", "Nn β 0 = β", "β in place of 0: false at β = 1."),
    G + "differentiable_Nn": ("Differentiable ℂ (Nn β)", "Differentiable ℂ (fun t => Nn β t / t ^ 2)",
                              "N(t)/t² in place of N: false at β = 1, t = 0, where the quotient is 0 by Lean's "
                              "x/0 = 0 and tends to (β² + β)/2 = 1."),
    G + "dslope_Nn_zero": ("dslope (Nn β) 0 0 = 0", "dslope (Nn β) 0 0 = β",
                           "β in place of 0: false at β = 1, where the slope is N′(0) = β − β = 0."),
    G + "M_of_ne": ("M β t = Nn β t / t ^ 2", "M β t = Nn β t / t",
                    "t in place of t²: false at β = 1, t = 2, where N(2) = e² − 2 + e^{−2} ≠ 0 (%s)." % MP),
    G + "differentiable_M": ("Differentiable ℂ (M β)", "Differentiable ℂ (fun t => M β t / t)",
                             "M(t)/t in place of M: false at β = 1, t = 0, where the quotient is 0 by Lean's x/0 = 0 "
                             "and M(0) = 1."),
    G + "Nn_sub": ("Nn β t - (β ^ 2 + β) / 2 * t ^ 2", "Nn β t - (β ^ 2 - β) / 2 * t ^ 2",
                   "β² − β in place of β² + β: false at β = t = 1, where the left side moves by βt² = 1."),
    G + "M_zero": ("M β 0 = (β ^ 2 + β) / 2", "M β 0 = (β ^ 2 - β) / 2",
                   "β² − β in place of β² + β: false at β = 1, 1 against 0."),
    G + "F_zero": ("F β 0 = (β ^ 2 + β) / 2", "F β 0 = β ^ 2 + β",
                   "without the factor 1/2: false at β = 1, 1 against 2."),
    G + "differentiableAt_F": ("(hz : E z ≠ 0)", "(hz : M β z ≠ 0)",
                               "M(z) ≠ 0 in place of E(z) ≠ 0: false at β = i, z = 2πi, where M ≠ 0 = E, so F = M/E "
                               "is not continuous there (the argument of `control_F_analytic`)."),
    G + "norm_exp_sub_one_sub_le": ("‖x‖ ^ 2 * Real.exp ‖x‖", "‖x‖ ^ 2 / 2",
                                    "‖x‖²/2 in place of ‖x‖²e^{‖x‖}: false at x = 10, where e¹⁰ − 11 > 50."),
    G + "norm_exp_sub_one_le'": ("‖x‖ * Real.exp ‖x‖", "‖x‖",
                                 "‖x‖ in place of ‖x‖e^{‖x‖}: false at x = 1, where e − 1 > 1."),
    G + "F_ofReal": ("(t * (1 - Real.exp (-t)) : ℝ)", "(t * (1 - Real.exp t) : ℝ)",
                     "e^t in place of e^{−t}: false at β = 1, t = 1, where N(1) ≠ 0 (%s)." % MP),
    G + "norm_F_le": ("‖F β t‖ ≤ (‖β‖ ^ 2 + ‖β‖) * Real.exp", "‖F β t‖ ≤ (‖β‖ ^ 2 + ‖β‖) / 4 * Real.exp",
                      "a quarter of the bound: false at β = 1, t = 1/100, where ‖F‖ > 1 and the bound is "
                      "e^{0.03}/2 (%s)." % MP),
    G + "continuousOn_F": ("F β t) (Ioi 0)", "F β (t * Complex.I)) (Ioi 0)",
                           "F(ti) in place of F(t): false at β = i, t = 2π, where M ≠ 0 = E."),
    G + "norm_cexp_neg_mul": ("= Real.exp (-κ * t)", "= Real.exp (κ * t)",
                              "e^{κt} in place of e^{−κt}: false at κ = t = 1."),
    G + "norm_exp_mul_F_le": ("≤ (‖β‖ ^ 2 + ‖β‖) * Real.exp (-(κ", "≤ (‖β‖ ^ 2 + ‖β‖) / 4 * Real.exp (-(κ",
                              "a quarter of the bound: false at β = 1, κ = 0, t = 1/100, as for `norm_F_le` (%s)."
                              % MP),
    G + "integrableOn_F": ("(hκ : ‖β‖ + 2 < κ)", "(hκ : ‖β‖ < κ + 2)",
                           "‖β‖ < κ + 2 in place of ‖β‖ + 2 < κ: false at β = 1, κ = 0, where F(t) grows like "
                           "e^t/t."),
    G + "differentiableOn_H": ("(hR : R < 2 * Real.pi)", "(hR : R ≤ 2 * Real.pi)",
                               "R = 2π allowed: false at β = i, R = 2π, whose closed disc holds 2πi, where M ≠ 0 = E."),
    # section 4
    G + "laplace_term": ("Complex.exp (-(κ : ℂ) * t) * (t : ℂ) ^ k", "Complex.exp (-(κ : ℂ) * t) * (t : ℂ) ^ (k + 1)",
                         "t^(k + 1) in place of t^k on the right: false at κ = 1, k = 0, t = 2."),
    G + "re_nat_add_one": ("0 < ((k : ℂ) + 1).re", "1 < ((k : ℂ) + 1).re", "1 in place of 0: false at k = 0."),
    G + "laplace_nat": ("/ (κ : ℂ) ^ (k + 1)", "/ (κ : ℂ) ^ k", "κ^k in place of κ^(k + 1): false at κ = 2, k = 0."),
    G + "integrableOn_laplace_nat": ("(hκ : 0 < κ)", "(hκ : 0 ≤ κ)",
                                     "κ = 0 allowed: false at κ = 0, k = 0, where the integrand is 1."),
    G + "laplace_nat_real": ("/ κ ^ (k + 1)", "/ κ ^ k", "κ^k in place of κ^(k + 1): false at κ = 2, k = 0."),
    G + "frullani": ("-Complex.log (1 - c / κ)", "Complex.log (1 - c / κ)",
                     "log in place of −log: false by `control_frullani_sign`, at c = 1, κ = 2."),
    G + "integrableOn_frullani": ("(hc : ‖c‖ < κ)", "(hc : ‖c‖ ≤ κ)",
                                  "‖c‖ = κ allowed: false at c = κ = 1, where the integrand is (1 − e^{−t})/t."),
    G + "norm_I_le": ("/ (κ - (‖β‖ + 2))", "/ κ ^ 2",
                      "κ² in place of κ − (‖β‖ + 2): false at β = 1, κ = 100, where I = 0.01005 and the bound is "
                      "2·10⁻⁴ (%s)." % MP),
    G + "I_sub": ("+ β * -Complex.log (1 - (-1) / κ)", "+ -Complex.log (1 - (-1) / κ)",
                  "without the factor β: false at β = 2, κ = 5, where the two sides differ by log(6/5) (%s)." % MP),
    G + "step_factor": (" * ((1 + 1 / κ : ℝ) : ℂ) ^ β", "",
                        "without the factor (1 + 1/κ)^β: false by `control_step_term`, at β = 1, κ = 4."),
    G + "g_eq": ("= Complex.exp (-I β κ)", "= Complex.exp (I β κ)",
                 "exp(I) in place of exp(−I): false at β = i, κ = 4, where g(4)² ≠ 1 (%s)." % MP),
    # section 5
    G + "hasFPowerSeriesOnBall_H": ("0 R) 0 R", "0 R) 0 (2 * R)",
                                    "radius 2R in place of R: false at β = i, R = 3π/2, since H would be analytic "
                                    "on the disc of radius 3π, which holds 2πi, where M ≠ 0 = E."),
    G + "hasFPowerSeriesAt_H": ("(hser β) 0", "(hser β) 1",
                                "at 1 in place of 0: false at β = 2, where H(0) = 3 is the constant term and "
                                "H(1) = 4.92 (%s)." % MP),
    G + "I_kap": ("((2 * ε : ℝ) : ℂ)", "((ε : ℝ) : ℂ)",
                  "ε in place of 2ε: false at β = 1, ε = 1/10, where the left side is I(5.5) = 0.2007 and the right "
                  "I(10.5) = 0.1001 (%s)." % MP),
    G + "watson_H": ("(ε : ℂ) ^ ((m : ℂ) + 1))", "(ε : ℂ) ^ (m : ℂ))",
                     "ε^m in place of ε^(m + 1): false at β = 1, N = 1, where the difference tends to −H(0) = −1."),
    G + "tendsto_two_mul": ("fun ε : ℝ => 2 * ε", "fun ε : ℝ => -2 * ε", "−2ε in place of 2ε: false, −2ε < 0."),
    G + "L_asymp_succ": ("ell β j * (ε : ℂ) ^ j", "ell β j * (2 * ε : ℂ) ^ j",
                         "2ε in place of ε: false at β = 1, N = 1, where ℓ₁ = −2 and the difference is 2ε + O(ε²)."),
    G + "L_asymp": ("ell β j * (ε : ℂ) ^ j", "ell β (j + 1) * (ε : ℂ) ^ j",
                    "ℓ_{j+1} in place of ℓ_j: false at β = 1, N = 1, where the difference tends to −ℓ₁ = 2."),
    G + "Q_eventually": ("Complex.exp (-I β (Proposition4Rate.kap ε))", "Complex.exp (I β (Proposition4Rate.kap ε))",
                         "exp(I) in place of exp(−I): false at β = i, where I(κ) = (β² + β)/(2κ) + O(κ⁻²) is small "
                         "and not 0, so exp(2I) ≠ 1."),
    G + "Q_asymp": ("bcoef β j", "ell β j",
                    "ℓ in place of its exponential b: false at β = i, N = 1, where Q tends to 1 and ℓ₀ = 0."),
    G + "bcoef_zero": ("bcoef β 0 = 1", "bcoef β 0 = 0", "0 in place of 1: false at every β."),
    G + "hser_coeff_zero": ("(β ^ 2 + β) / 2", "β ^ 2 + β",
                            "without the factor 1/2: false at β = 1, where H(0) = F(0) = 1."),
    G + "bcoef_one": ("bcoef β 1 = -(β * (β + 1))", "bcoef β 1 = -(β * (β + 1)) / 2",
                      "−β(β + 1)/2: false by `control_b1`, at β = i."),
    G + "norm_ell_le": ("/ ((R : ℝ) / 2) ^ j", "/ ((R : ℝ) * 2) ^ j",
                        "2R in place of R/2: false at β = i, R = 3π/2, since H_m = −ℓ_{m+1}/(2^{m+1}m!) would make "
                        "H's Taylor series converge on the disc of radius 6π, while H is unbounded near 2πi."),
    G + "bcoef_bound": ("(hr : 0 < r)", "(hr : 0 ≤ r)",
                        "r = 0 allowed: false at β = i, r = 0, where D · 1!/0 = 0 in Lean and b₁ = 1 − i "
                        "(`bcoef_one`)."),
    G + "binet": ("bcoef β 1 = -(β * (β + 1)) ∧", "bcoef β 1 = -(β * (β + 1)) / 2 ∧",
                  "−β(β + 1)/2: false by `control_b1`, at β = i."),
}
CTL = {G + "control_b1", G + "control_frullani_sign", G + "control_step_term", G + "control_F_analytic"}
FILES = [  # suffix, section headings (first, next), what
    ("bi", ("## 1.", "## 3."), "the formal exponential, its Gevrey bound and exp of an asymptotic series"),
    ("bj", ("## 3.", "## 4."), "Binet's density"),
    ("bk", ("## 4.", "## 6."), "Binet's representation, Watson's lemma for H and the series of Q with its bound"),
]
PATH = "`DSS/Proposition4Binet.lean`"


def wrap(b):
    out = []
    for ln in b.split("\n"):
        while len(ln) > 120:
            k = max(ln.rfind(" (", 0, 120), ln.rfind(" {", 0, 120), ln.rfind(" ≤ ", 0, 120), ln.rfind(" = ", 0, 120))
            assert k > 4, ln
            out.append(ln[:k])
            ln = "    " + ln[k + 1:]
        out.append(ln)
    return "\n".join(out)


def mutblock(src, thm, old, new, doc):
    s, e, kind, name, q = thm
    stmt, body = split(src[s:e])
    assert stmt.count(old) == 1, (q, old, stmt.count(old))
    pre, _, last = name.rpartition(".")
    wname = (pre + "." if pre else "") + "wrong_" + last
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem %s " % wname, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), wrap(b))


def main():
    src, thms, skel = parse(MOD)
    allq = [t[4] for t in thms]
    assert len(allq) == len(set(allq)), "duplicate qualified names"
    assert set(MUTS) <= set(allq), set(MUTS) - set(allq)
    assert set(CTL) <= set(allq) and not set(MUTS) & CTL
    done = []
    for suf, (h0, h1), what in FILES:
        lo, hi = src.index("/-! " + h0), src.index("/-! " + h1)
        pieces = []
        n = 0
        events = [(p, 0, line) for p, line in skel] + [(t[0], 1, t) for t in thms if lo <= t[0] < hi]
        for p, kind, x in sorted(events, key=lambda e: e[0]):
            if kind == 0:
                pieces.append(x + "\n")
            elif x[4] in MUTS:
                pieces.append(mutblock(src, x, *MUTS[x[4]]))
                done.append(x[4])
                n += 1
            elif x[4] not in CTL:
                raise SystemExit("no mutation for %s" % x[4])
        nerr = NERR.get(suf, "?")
        para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in %s (%s; "
                             "Proposition 4 step (iv), FORMAL.md row 8). This file must NOT compile. From `lean/`:"
                             % (n, PATH, what), 120)
        head = ["import DSS.Proposition4Binet" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135bi.py`, which copies each true theorem and changes only its statement; "
                              "the controls are not copied.", 120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.rstrip("\n") + "\n\nend\n"  # the module leaves its noncomputable section open
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        out = ("scratch1135/binet/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations" % (suf, n))
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.Proposition4Binet" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of Proposition 4 step (iv), Binet's series of the prefactor "
                          "(FORMAL.md row 8), and their controls: every theorem of %s. Run from `lean/` after "
                          "`lake build`:" % PATH, 120), "",
            "    lake env lean review/Axioms1135bi.lean", "-/", ""]
    out = "scratch1135/binet/review/dev_Axioms1135bi.lean" if DEV else "review/Axioms1135bi.lean"
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135bi:", len(allq), "theorems;", sum(q.endswith("_control") or ".control_" in q for q in allq),
          "controls")


if __name__ == "__main__":
    main()
