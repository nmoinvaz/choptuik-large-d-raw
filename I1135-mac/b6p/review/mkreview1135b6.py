"""Write the #1135 review files of Lemma B6′ in full (FORMAL.md row 15): review/MustFail1135ba.lean
(DSS/LemmaB6PVolterra), bb (DSS/LemmaB6PTransport), bc (DSS/LemmaB6PPower) and bd (DSS/LemmaB6PSolve), each theorem
of its module copied with one change to its statement under its own proof script, and review/Axioms1135ba.lean
(`#print axioms` for every theorem of the four modules). Blocks are found by position, with the qualified name from
the namespace stack, and each file keeps its module's namespace, open, section and variable lines. Run from lean/:
    python3 scratch1135/b6p/review/mkreview1135b6.py [--dev] [ba=E] [bb=E] [bc=E] [bd=E]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/b6p/review/dev_*.lean
with `import DSS.LemmaB6PSolve` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
V = "DSS.LemmaB6PVolterra."
T = "DSS.LemmaB6PTransport."
P = "DSS.LemmaB6PPower."
S = "DSS.LemmaB6PSolve."
ONE = "ι = Unit, V = ℂ, P = 1"
FRO = "the system of `control_frobenius_order`"

MUTS = {
    # DSS/LemmaB6PVolterra.lean
    V + "bw_pos": ("0 < bw c₀ ρ t", "1 < bw c₀ ρ t", "1 < in place of 0 <: false at c₀ = 0, where bw = e⁰ = 1."),
    V + "bw_zero": ("bw c₀ ρ 0 = 1", "bw c₀ ρ 0 = 2",
                    "2 in place of 1: false at every c₀ and ρ < 1, where 0^(1−ρ) = 0 and bw = e⁰ = 1."),
    V + "one_le_bw": ("(hc₀ : 0 ≤ c₀)", "(hc₀ : -1 ≤ c₀)",
                      "c₀ = −1 allowed: false at c₀ = −1, ρ = 0, t = 1, where bw = e⁻² < 1."),
    V + "continuous_bw": ("(hρ : ρ < 1)", "(hρ : ρ < 2)",
                          "ρ < 2 in place of ρ < 1: false at c₀ = 1, ρ = 3/2, where bw(t) = exp(−4t^(−1/2)) → 0 as "
                          "t → 0⁺ while bw(0) = e⁰ = 1, since 0^(−1/2) = 0 in Lean."),
    V + "monotoneOn_bw": ("(hc₀ : 0 ≤ c₀)", "(hc₀ : -1 ≤ c₀)",
                          "c₀ = −1 allowed: false at c₀ = −1, ρ = 0, where bw(t) = e^(−2t) decreases."),
    V + "hasDerivAt_bw": ("(2 * c₀ * t ^ (-ρ) * bw", "(c₀ * t ^ (-ρ) * bw",
                          "without the factor 2: false at c₀ = 1, ρ = 0, t = 1, where (e^(2t))′ = 2e² ≠ e²."),
    V + "integral_bw": ("= (bw c₀ ρ t - 1) / 2", "= bw c₀ ρ t - 1",
                        "without the factor ½: false at c₀ = 1, ρ = 0, t = 1, where ∫₀¹ e^(2τ) dτ = (e² − 1)/2."),
    V + "volterra": ("‖x t‖ ≤ 2 * M * bw c₀ ρ t", "‖x t‖ ≤ 2 * M",
                     "the bound without its weight: false by `control_unweighted` (Φx(t) = 1 + ∫₀ᵗx on [0, 3], "
                     "c₀ = M = 1, ρ = 0, whose fixed point eᵗ reaches e³ > 2)."),
    V + "kernel_integrable": ("(hρ : ρ < 1)", "(hρ : ρ ≤ 1)",
                              "ρ = 1 allowed: false at E = ℝ, ρ = c₀ = C = t = T = 1, L(s) = s⁻¹ and y = 1, where "
                              "s⁻¹ is not integrable on (0, 1) (`control_rho_one`)."),
    V + "volterra_kernel": ("‖x t‖ ≤ 2 * ‖x₀‖ * bw c₀ ρ t)", "‖x t‖ ≤ 2 * ‖x₀‖)",
                            "the bound without its weight: false at E = ℝ, L = 1, c₀ = x₀ = 1, ρ = 0, T = 3, where "
                            "the one continuous solution of x = 1 + ∫₀ᵗx is eᵗ and e³ > 2."),
    # DSS/LemmaB6PTransport.lean
    T + "norm_kern": ("‖kern P T1 s‖ ≤ κ ^ 2 * B", "‖kern P T1 s‖ ≤ κ * B",
                      "κ in place of κ²: false at V = ℝ², 𝓣₀ = 0, a = ρ = 0, κ = 2, pw = diag(2, ½), "
                      "pwi = diag(½, 2), T1 = E₂₁, B = s = 1, where kern = 4E₂₁."),
    T + "continuousOn_pw": ("ContinuousOn P.pw (Ioi 0)", "ContinuousOn P.pw (Ici 0)",
                            "[0, ∞) in place of (0, ∞): false at V = ℝ, 𝓣₀ = 0, a = ρ = 0, κ = 1 and pw = pwi the "
                            "indicator of (0, ∞), which the family's fields allow, since they speak of t > 0 only."),
    T + "comp_eq_one_comm": ("[FiniteDimensional ℝ V] ", "",
                             "without finite dimension: false on ℓ²(ℕ) with f the left shift and g the right shift, "
                             "where fg = 1 and gf ≠ 1."),
    T + "norm_apply_le_of_norm_le_one": ("(hf : ‖f‖ ≤ 1)", "(hf : ‖f‖ ≤ 2)",
                                         "‖f‖ ≤ 2 allowed: false at X = Y = ℝ, f = 2, x = 1."),
    T + "norm_one_le": ("‖(1 : V →L[ℝ] V)‖ ≤ 1", "‖(1 : V →L[ℝ] V)‖ < 1",
                        "< in place of ≤: false at V = ℝ, where ‖1‖ = 1."),
    T + "transport": ("t ^ (1 - ρ) / (1 - ρ))", "t / (1 - ρ))",
                      "the order t in place of t^(1−ρ): false at V = ℝ², 𝓣₀ = diag(0, ½) with pw = diag(1, t^½), "
                      "a = 0, κ = 1, T1 = E₂₁, B = 1, T = ½ (%s), where the first column of every solution is "
                      "(c, 2ct + c′t^½) and t^(−𝓣₀)U → I forces c = 1, c′ = 0, leaving the entry 2t^½." % FRO),
    # DSS/LemmaB6PPower.lean
    P + "sum_smul_mul_sum_smul": ("(α i * β i) • P i", "(α i + β i) • P i",
                                  "αᵢ + βᵢ in place of αᵢβᵢ: false at %s, α = β = 1, where 1 ≠ 2." % ONE),
    P + "norm_epow": ("t ^ μ.re", "t ^ μ.im", "Im μ in place of Re μ: false at μ = 1, t = 2, where 2 ≠ 2⁰."),
    P + "hasDerivAt_epow": ("(μ * ((t⁻¹ : ℝ) : ℂ))", "(μ * ((t : ℝ) : ℂ))",
                            "t in place of t⁻¹: false at μ = 1, t = 2, where epow 1 t = t has derivative 1, not 4."),
    P + "hasDerivAt_pw": ("(t⁻¹ • (gen μ P)", "(t • (gen μ P)",
                          "t in place of t⁻¹: false at %s, μ = 1, t = 2, where pw = t has derivative 1, not 4." % ONE),
    P + "pw_comp_pw": ("(epow (μ i) t * epow (ν i) t)", "(epow (μ i) t + epow (ν i) t)",
                       "the sum in place of the product: false at %s, μ = ν = 0, t = 1, where 1 ≠ 2." % ONE),
    P + "pw_neg_comp": ("(pw (-μ) P t).comp (pw μ P t) = 1", "(pw μ P t).comp (pw μ P t) = 1",
                        "t^Λ in place of t^(−Λ): false at %s, μ = 1, t = 2, where t² ≠ 1." % ONE),
    P + "comp_pw_neg": ("(pw μ P t).comp (pw (-μ) P t) = 1", "(pw μ P t).comp (pw μ P t) = 1",
                        "t^Λ in place of t^(−Λ): false at %s, μ = 1, t = 2, where t² ≠ 1." % ONE),
    P + "norm_pw_le": ("(hμ : ∀ i, a ≤ (μ i).re)", "(hμ : ∀ i, (μ i).re ≤ a)",
                       "the bound on Re μ reversed: false at %s, μ = 0, a = 1, t = ½, where ‖pw‖ = 1 > ½." % ONE),
    # DSS/LemmaB6PSolve.lean
    S + "intervalIntegrable_of_bound": ("(ht : 0 ≤ t)", "(ht : t ≤ 0)",
                                        "t ≤ 0 in place of 0 ≤ t: false at V = ℝ, t = −1, f(s) = s⁻¹, g = 0, where "
                                        "(0, −1] is empty and s⁻¹ is not integrable on [−1, 0]."),
    S + "integral_G": ("/ (n / 2 + a + 1))", "/ (n + a + 1))",
                       "n in place of n/2: false at V = W = ℝ, n = 2, a = 0, β = m = 1, G = e^(2ψ), y = 1, "
                       "τ = T = 1/10, where ℓ ≤ ℓ(1/10) < 0.585 on (0, τ] gives ∫₀^τ e^(2ψ) ≥ e^(2ψ(τ))τ/2.17 "
                       "> e^(2ψ(τ))τ/3 (`check_b6p_full.py --part=docs`)."),
    S + "norm_AG": ("α * β * T ^ (1 - ρ)", "α * β * T",
                    "T in place of T^(1−ρ): false at V = W = ℝ, n = a = 0, ρ = ½, α = β = m = 1, T = τ = ¼, "
                    "A(τ) = τ^(−½), G = 1, y = 1, where the left side is τ^½ = ½ > ¼."),
    S + "solve_r": ("‖r t‖ ≤ ‖k‖ * (Real.exp", "‖r t‖ ≤ ‖k‖ * 0 * (Real.exp",
                    "the bound times 0: false at V = W = ℝ, n = a = ρ = 0, α = β = k = 1, T = ½, A = G = 1, where "
                    "r = 0 would need r′(t) = ∫₀ᵗ1 = t ≠ 0."),
    S + "lemmaB6P_full": ("‖(pw (-μ) P t).comp (U t) - 1‖ ≤ C * t ^ (1 - ρ)", "‖(pw (-μ) P t).comp (U t) - 1‖ ≤ C * t",
                          "the order t in place of t^(1−ρ): false by `control_frobenius_order` at V = ℂ², μ = (0, ½), "
                          "P the coordinate projections, B = 1, T = ½, T1 = E₂₁ (%s), whose first column of U "
                          "solves it." % FRO),
    S + "frobenius_order_attained": ("|u₁ t - 1| ≤ C * t ^ (1 - ρ) ∧ |t ^ (-ρ) * u₂ t| ≤ C * t ^ (1 - ρ)",
                                     "|u₁ t - 1| ≤ C * t ∧ |t ^ (-ρ) * u₂ t| ≤ C * t",
                                     "the order t in place of t^(1−ρ): false at ρ = ½, T = 1 by "
                                     "`control_frobenius_order`."),
}
CTL = {V + "control_unweighted", V + "control_rho_one", S + "control_frobenius_order"}
FILES = [  # suffix, module, what
    ("ba", "LemmaB6PVolterra", "part (a): the weight bw and the linear Volterra equation"),
    ("bb", "LemmaB6PTransport", "part (b): the transport U = t^{𝓣₀}W"),
    ("bc", "LemmaB6PPower", "part (b): t^{𝓣₀} for a diagonalizable 𝓣₀"),
    ("bd", "LemmaB6PSolve", "part (c): the solution and its bounds, uniform in n"),
]


def wrap(b):
    out = []
    for ln in b.split("\n"):
        while len(ln) > 120:
            k = max(ln.rfind(" (", 0, 120), ln.rfind(" {", 0, 120), ln.rfind(" ≤ ", 0, 120), ln.rfind(" = ", 0, 120),
                    ln.rfind(" ∧ ", 0, 120))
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
    done, allq = [], []
    for suf, mod, what in FILES:
        src, thms, skel = parse(mod)
        qs = [t[4] for t in thms]
        assert len(qs) == len(set(qs)), "duplicate qualified names"
        allq += qs
        pieces, n = [], 0
        events = [(p, 0, line) for p, line in skel] + [(t[0], 1, t) for t in thms]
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
        path = "`DSS/%s.lean`" % mod
        para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in %s (Lemma B6′, "
                             "%s; FORMAL.md row 15). This file must NOT compile. From `lean/`:" % (n, path, what), 120)
        head = ["import DSS.LemmaB6PSolve" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135b6.py`, which copies each true theorem and changes only its statement; "
                              "the controls are not copied.", 120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.rstrip("\n") + "\n\nend\n"  # the module leaves its noncomputable section open
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        out = ("scratch1135/b6p/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations" % (suf, n))
    assert len(allq) == len(set(allq))
    assert set(MUTS) <= set(allq), set(MUTS) - set(allq)
    assert set(CTL) <= set(allq) and not set(MUTS) & CTL
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.LemmaB6PSolve" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of Lemma B6′ in full (FORMAL.md row 15), and their controls: "
                          "every theorem of `DSS/LemmaB6PVolterra.lean`, `DSS/LemmaB6PTransport.lean`, "
                          "`DSS/LemmaB6PPower.lean` and `DSS/LemmaB6PSolve.lean`. Run from `lean/` after "
                          "`lake build`:", 120),
            "", "    lake env lean review/Axioms1135ba.lean", "-/", ""]
    out = "scratch1135/b6p/review/dev_Axioms1135ba.lean" if DEV else "review/Axioms1135ba.lean"
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135ba:", len(allq), "theorems;", sum(".control_" in q for q in allq), "controls")


if __name__ == "__main__":
    main()
