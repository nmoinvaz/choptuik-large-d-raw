"""Write the #1135 review files of Proposition 4 step (v) and eq:prop4 (FORMAL.md row 8): review/MustFail1135pa.lean,
MustFail1135pb.lean and MustFail1135pc.lean, each theorem of DSS/Proposition4Product.lean copied with one change to its
statement under its own proof script (sections 1-3; section 4 and section 5 up to `T_identity`; the rest of section 5),
and review/Axioms1135pa.lean (`#print axioms` for every theorem of the module). Blocks are found by position, with the
qualified name from the namespace stack, and each file keeps the module's namespace, open, section and variable lines.
Run from lean/:
    python3 scratch1135/stepv/review/mkreview1135pa.py [--dev] [pa=E] [pb=E] [pc=E]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/stepv/review/dev_*.lean
with `import DSS.Proposition4Product` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
MOD = "Proposition4Product"
G = "DSS.Proposition4Product."
MP = "`check_stepv_mp.py --part=points`"
X = "x = 1/2, s = i"  # admissible: |Φ(1/2)| = 0.549 < (√3/2)π (MP)

MUTS = {
    # section 1
    G + "Asymp.isBigO_one": ("fun _ => (1 : ℝ)", "fun ε : ℝ => ε",
                             "O(ε) in place of O(1): false at f = 1, u = (1, 0, 0, …), where 1 is not O(ε)."),
    G + "isBigO_poly": ("fun _ => (1 : ℝ)", "fun ε : ℝ => ε",
                        "O(ε) in place of O(1): false at p = 1, where 1 is not O(ε)."),
    G + "asymp_mul": ("PowerSeries.mk u * PowerSeries.mk v", "PowerSeries.mk u + PowerSeries.mk v",
                      "the sum of the series in place of their product: false at f = g = 1, u = v = (1, 0, 0, …), "
                      "N = 1, where fg − 2 = −1 is not O(ε)."),
    G + "Asymp.const_mul": ("fun j => c * u j", "fun j => c + u j",
                            "c + u_j in place of c u_j: false at f = 0, u = 0, c = 1, N = 1, where 0 − 1 is not "
                            "O(ε)."),
    G + "Asymp.congr": ("(h : f =ᶠ[𝓝[>] (0 : ℝ)] g)", "(h : f =ᶠ[𝓝[<] (0 : ℝ)] g)",
                        "agreement left of 0 in place of right of 0: false at f = 0, u = 0 and g the indicator of "
                        "(0, ∞), N = 1."),
    G + "asymp_of_hasFPowerSeriesAt": ("fun j => p.coeff j", "fun j => p.coeff (j + 1)",
                                       "the shifted coefficients: false at f(z) = z and its series, N = 1, where "
                                       "ε − 1 is not O(ε)."),
    G + "asymp_unique": (": u = v", ": u ≠ v", "≠ in place of =: false at f = 0, u = v = 0."),
    # section 2
    G + "dcoef_zero": ("dcoef β 0 = 1", "dcoef β 0 = 0", "0 in place of 1: false at every β."),
    G + "asymp_one_add_cpow": ("(dcoef β)", "(dcoef (β + 1))",
                               "β + 1 in place of β: false at β = 0, N = 2, where 1 − (1 + ε) = −ε is not O(ε²)."),
    G + "dcoef_bound": ("K * 2 ^ j", "K * (1 / 2) ^ j",
                        "1/2 in place of 2: false at β = −1, where ‖dcoef β j‖ = ‖(−1)^j‖ = 1 for every j."),
    # section 3
    G + "ccoef_zero": ("ccoef β 0 = 1", "ccoef β 0 = 0", "0 in place of 1: false at every β."),
    G + "wsum_le_of_geom": ("K * Real.exp (2 * r)", "K * Real.exp r",
                            "e^r in place of e^{2r}: false at d_j = 2^j, K = r = 1, n = 2, where the sum is "
                            "1 + 2 + 2 = 5 > e."),
    G + "wsum_le_of_gevrey": ("≤ D / (1 - r / R)", "≤ D",
                              "D in place of D/(1 − r/R): false at b_j = j!, D = R = 1, r = 1/2, n = 1, where the sum "
                              "is 3/2."),
    G + "ccoef_bound": ("(hr : 0 < r)", "(hr : 0 ≤ r)",
                        "r = 0 allowed: false at β = i, r = 0, j = 1, where D · 1!/0 = 0 in Lean and "
                        "c₁ = b₁ + d₁ = −β(β + 1) + β = −β² = 1."),
    # section 4
    G + "P_ne_zero": ("(hβ : β.im ≠ 0)", "(hβ : β.re ≠ 0)",
                      "Re β ≠ 0 in place of Im β ≠ 0: false at β = 1, ε = 1, where κ = 1 and Γ(κ − β) = Γ(0) = 0, "
                      "so P = 1/0 = 0 in Lean."),
    G + "y_asymp": ("Asymp (yfun x s) (ycoef x s p)", "Asymp (yfun x s) (fun k => 2 * ycoef x s p k)",
                    "2y_k in place of y_k: false at %s, since the series is unique (`asymp_unique`) and "
                    "y₀ = lim y(ε) = x ≠ 0 as ε → 0⁺, where κ → ∞ and ₂F₁ → 1 (%s)." % (X, MP)),
    G + "y_unique": ("u = ycoef x s p", "u = fun k => 2 * ycoef x s p k",
                     "2y_k in place of y_k: false at %s with u = y, where y₀ = x ≠ 0 (%s)." % (X, MP)),
    # section 5
    G + "all_of_eventually": ("(hg : ∀ k, 0 < g k)", "(hg : ∀ k, 0 ≤ g k)",
                              "g = 0 allowed: false at g = (0, 1, 1, …), u = (1, 0, 0, …), C = 0, where k = 0 asks "
                              "1 ≤ 0."),
    G + "all_of_eventually_one": ("(hg : ∀ k, 1 ≤ k → 0 < g k)", "(hg : ∀ k, 1 ≤ k → 0 ≤ g k)",
                                  "g = 0 allowed: false at g = (0, 0, 1, 1, …), u = (0, 1, 0, 0, …), C = 0, where "
                                  "k = 1 asks 1 ≤ 0."),
    G + "Mk_eq": ("T x s 0 k + T x s (-1) k", "T x s 0 k - T x s (-1) k",
                  "T₀ − T₋₁ in place of T₀ + T₋₁: false at %s, k = 0, where T₋₁ ≠ 0 (`T_ne_zero`)." % X),
    G + "Gamma_alpha_ne_zero": ("(hs : s.im ≠ 0)", "(hs : s.re ≠ 0)",
                                "Re s ≠ 0 in place of Im s ≠ 0: false at s = −1, where Γ(0) = 0 in Lean."),
    G + "Gamma_beta_ne_zero": ("(hs : s.im ≠ 0)", "(hs : s.re ≠ 0)",
                               "Re s ≠ 0 in place of Im s ≠ 0: false at s = −2, where Γ(0) = 0 in Lean."),
    G + "Gamma_gamma_ne_zero": ("(hs : s.im ≠ 0)", "(hs : s.re ≠ 0)",
                                "Re s ≠ 0 in place of Im s ≠ 0: false at s = −1/2, k = 0, where Γ(0) = 0 in Lean."),
    G + "Lc_ne_zero": ("(h1 : x < 1)", "(h1 : x ≤ 1)",
                       "x = 1 allowed: false at x = 1, s = i, where (1 − x²)^{−1−s} = 0^{−1−i} = 0 in Lean."),
    G + "T_ne_zero": ("(h1 : x < 1)", "(h1 : x ≤ 1)",
                      "x = 1 allowed: false at x = 1, s = i, every ℓ and k, where L = 0 (`Lc` has the factor "
                      "0^{−1−i} = 0)."),
    G + "K0_ne_zero": ("(h0 : 0 < x)", "(h0 : -1 < x)", "−1 < x in place of 0 < x: false at x = 0, s = i."),
    G + "T_identity": ("T x s l k * Proposition4Rate.ratio s k", "T x s l k * Proposition4Rate.ratio s (k + 1)",
                       "the ratio at k + 1: false at %s, ℓ = 0, k = 0, where T₀ ≠ 0 and ratio(s, 1)/ratio(s, 0) = "
                       "αβ/(s + ½) = (7 + i)/10 ≠ 1 (%s)." % (X, MP)),
    G + "norm_T_neg_one": ("Real.exp (-2 * s.im", "Real.exp (2 * s.im",
                           "W⁻¹ in place of W: false at %s, k = 0, where T₀ ≠ 0 and W ≠ 1 (`weight_ne_one`; W = 0.0847 "
                           "there, %s)." % (X, MP)),
    G + "weight_ne_one": ("(hs : s.im ≠ 0)", "(hs : s.re ≠ 0)",
                          "Re s ≠ 0 in place of Im s ≠ 0: false at s = 1, where W = e⁰ = 1."),
    G + "norm_Mk_ge": ("‖T x s 0 k‖ ≤ ‖Mk x s k‖", "‖T x s 0 k‖ < ‖Mk x s k‖",
                       "< in place of ≤: false at x = 1, s = i, where 0^{−1−i} = 0 in Lean makes both sides 0."),
    G + "norm_T_zero": ("/ ‖tau x 0‖ ^ k)", "/ ‖tau x 0‖ ^ (k + 1))",
                        "|τ₀|^{k+1} in place of |τ₀|^k: false at %s, k = 0, where T₀ ≠ 0 and |τ₀| = 1.664 (%s)."
                        % (X, MP)),
    G + "gamma_gfac": ("gfac ρ (s.re - 1 / 2) k", "gfac ρ (s.re + 1 / 2) k",
                       "Re s + ½ in place of Re s − ½: false at s = 0, ρ = 1, k = 1, where the right side gains the "
                       "factor (k + 1) = 2 and Γ(3/2) ≠ 0."),
    G + "R_eventually": ("1 / 2 ≤ ‖Proposition4.R", "2 ≤ ‖Proposition4.R",
                         "2 in place of ½: false at s = i, where it asks ‖R‖ = 2 eventually while R → 1 "
                         "(`Proposition4.R_tendsto`)."),
    G + "K0_acoef": ("T x s 0 k * (1 + δ₀ k)", "T x s 0 k * (1 + δ₁ k)",
                     "δ₁ in place of δ₀: false at %s, k = 0, δ₀ = 1, δ₁ = 0 and p with those coefficients, where the "
                     "sides differ by ratio(s, 0)T₀ ≠ 0." % X),
    G + "ycoef_eq": ("Finset.range (k + 1)", "Finset.range k",
                     "range k in place of range (k + 1): false at %s, k = 0 and p the constant series 1, where "
                     "y₀ = K₀c₀a₀ = K₀Γ(β) ≠ 0 against the empty sum." % X),
    G + "norm_le_one_add": ("(hk : 1 ≤ k)", "(hk : 0 < k)",
                            "k < 1 allowed: false at k = 1/2, c = 1, r = 3, where ‖r − 1‖ = 2 ≤ 2 and ‖r‖ = 3 > 2."),
    G + "upper_at": ("(1 + W) * ‖T0‖", "W * ‖T0‖",
                     "W in place of 1 + W: false at Ka = T0 = rt = k = 1 and T1 = d0 = d1 = cr = Cd = W = 0, where "
                     "1 ≤ 0 is asked."),
    G + "error_at": ("(2 * ‖K0‖ * E", "(‖K0‖ * E",
                     "without the factor 2: false at K0 = E = c0 = u = k = 1, g = 2, M = T0 = rt = 1, Sd = 2, Y = 3 "
                     "and T1 = d0 = d1 = cr = Cd = W = 0, where ‖Y − M‖ = 2 and the bound is 1."),
    G + "gfac_pos": ("(hρ : 0 < ρ)", "(hρ : 0 ≤ ρ)",
                     "ρ = 0 allowed: false at ρ = 0, k = 1, where 1! · 2^p/0 = 0 in Lean."),
    G + "eq_prop4": ("‖y k - Mk x s k‖ ≤ C * ‖Mk x s k‖ / k", "‖y k - T x s 0 k‖ ≤ C * ‖T x s 0 k‖ / k",
                     "T₀ in place of M_k: false by `control_drop_neg_one`, at %s." % X),
    G + "Mk_ne_zero": ("(h1 : x < 1)", "(h1 : x ≤ 1)",
                       "x = 1 allowed: false at x = 1, s = i, where 0^{−1−i} = 0 in Lean makes M_k = 0."),
    G + "two_bounds_absurd": ("(hθ : 0 < θ)", "(hθ : 0 ≤ θ)",
                              "θ = 0 allowed: false at θ = 0, y = M = V = 1, Λ = 1, C = C' = 0, where every "
                              "hypothesis holds."),
    G + "scaled_not_asymp": ("(hc : c ≠ 1)", "(hc : c ≠ -1)",
                             "c = 1 allowed: false at %s, c = 1, by `eq_prop4`." % X),
    G + "two_cpow_I_half_ne_one": ("(2 : ℂ) ^ (Complex.I / 2) ≠ 1", "(1 : ℂ) ^ (Complex.I / 2) ≠ 1",
                                   "1 in place of 2: false, 1^{i/2} = 1."),
}
CTL = {G + "control_drop_neg_one", G + "control_K_scale", G + "control_combine"}
FILES = [  # suffix, (first marker, next marker or None for the end), what
    ("pa", ("/-! ## 1.", "/-! ## 4."), "the asymptotic series at 0⁺, the factor (1 + ε)^β and the Gevrey bound of c"),
    ("pb", ("/-! ## 4.", "lemma T_identity"), "the series of y (step (v)) and the nonvanishing of step (vi)'s factors"),
    ("pc", ("lemma T_identity", None), "step (vi)'s terms and bounds, eq:prop4 and the lemmas of its controls"),
]
PATH = "`DSS/Proposition4Product.lean`"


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
        assert src.count(h0) == 1 and (h1 is None or src.count(h1) == 1), (h0, h1)
        lo, hi = src.index(h0), (len(src) if h1 is None else src.index(h1))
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
                             "FORMAL.md row 8). This file must NOT compile. "
                             "From `lean/`:" % (n, PATH, what), 120)
        head = ["import DSS.Proposition4Product" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135pa.py`, which copies each true theorem and changes only its statement; "
                              "the controls are not copied.", 120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.rstrip("\n") + "\n\nend\n"  # the module leaves its noncomputable section open
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        out = ("scratch1135/stepv/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations" % (suf, n))
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.Proposition4Product" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of Proposition 4 step (v) and eq:prop4 (FORMAL.md row 8), "
                          "and their controls: every theorem of %s. Run from `lean/` after `lake build`:" % PATH, 120),
            "", "    lake env lean review/Axioms1135pa.lean", "-/", ""]
    out = "scratch1135/stepv/review/dev_Axioms1135pa.lean" if DEV else "review/Axioms1135pa.lean"
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135pa:", len(allq), "theorems;", sum(".control_" in q for q in allq), "controls")


if __name__ == "__main__":
    main()
