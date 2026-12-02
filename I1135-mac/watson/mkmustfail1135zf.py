"""Write review/MustFail1135zf.lean: each theorem of DSS/Proposition4Watson.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/watson/mkmustfail1135zf.py N_ERRORS
The points named in the docstrings are checked by scratch1135/watson/check_watson.py (part 4, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition4Watson.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, _ = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    elif len(head) > 120:
        k = max(head.rfind(" (", 0, 120), head.rfind(" {", 0, 120))
        b = head[:k] + "\n    " + head[k + 1:] + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


C = " (check_watson.py, part 4)"
MUTS = [
    ("laplace_cpow", "= (ε : ℂ) ^ a * Gamma a", "= (ε : ℂ) ^ (a - 1) * Gamma a",
     "ε^{a−1} in place of ε^a: false at a = 1, ε = 2, 2 against 1 (`control_laplace`)."),
    ("cpow_ofReal_ne_zero", "(ε : ℂ) ^ a ≠ 0", "(ε : ℂ) ^ a ≠ 1",
     "≠ 1 in place of ≠ 0: false at a = 0, where ε^0 = 1."),
    ("integrableOn_laplace_cpow", "(ha : 0 < a.re)", "(ha : 0 ≤ a.re)",
     "0 ≤ Re a in place of 0 < Re a: false at a = 0, ε = 1, where e^{−τ}τ^{−1} is not integrable at 0" + C + "."),
    ("laplace_rpow", "= ε ^ a * Real.Gamma a", "= ε ^ (a - 1) * Real.Gamma a",
     "ε^{a−1} in place of ε^a: false at a = 1, ε = 2, 2 against 1."),
    ("integrableOn_laplace_rpow", "(ha : 0 < a)", "(ha : 0 ≤ a)",
     "0 ≤ a in place of 0 < a: false at a = 0, ε = 1, where e^{−τ}τ^{−1} is not integrable at 0" + C + "."),
    ("exp_neg_div_le", "(hδ : 0 < δ)", "(hδ : 0 ≤ δ)",
     "0 ≤ δ in place of 0 < δ: false at δ = 0, p = 1, where e^0 = 1 > ε for every ε < 1 (`control_delta`)."),
    ("norm_exp_div", "= Real.exp (-τ / ε)", "= Real.exp (τ / ε)",
     "e^{τ/ε} in place of e^{−τ/ε}: false at τ = ε = 1, e^{−1} against e."),
    ("partialSum_eq", "p.partialSum N y = psum p N y", "p.partialSum (N + 1) y = psum p N y",
     "N + 1 terms against N: false at the series of the constant 1 (H_0 = 1), N = 0, 1 against 0."),
    ("local_bound", "≤ c * ‖y‖ ^ N", "≤ c * ‖y‖ ^ (N + 1)",
     "‖y‖^{N+1} in place of ‖y‖^N: false at H = 1 with its series, N = 0, where 1 ≤ c‖y‖ fails for ‖y‖ < 1/c."),
    ("rem_bound", "‖ ≤ K * τ ^ ((N : ℝ) + β.re - 1)) ∧", "‖ ≤ K * τ ^ ((N : ℝ) + β.re)) ∧",
     "τ^{N + Re β} in place of τ^{N + Re β − 1} near 0: false at β = 1, H = G = 1 with its series, N = 0, where "
     "1 ≤ Kτ fails for τ < min(δ, 1/K)."),
    ("exp_split", "(hle : ε ≤ ε₀)", "(hle : ε₀ ≤ ε)",
     "ε₀ ≤ ε in place of ε ≤ ε₀: false at ε = 2, ε₀ = 1, δ = 0, τ = 1, e^{−1/2} against e^{−1}."),
    ("integrableOn_shift", "(hle : ε ≤ ε₀)", "(hle : ε₀ ≤ ε)",
     "ε₀ ≤ ε in place of ε ≤ ε₀: false at G = e^{τ/2}, ε₀ = 1, ε = 4, where e^{−τ/2} is integrable on τ > 0 and "
     "e^{τ/4} is not."),
    ("laplace_poly", "Gamma (m + β) *", "Gamma (m + β + 1) *",
     "Γ(m + β + 1) in place of Γ(m + β): false at β = 2, N = 1, H_0 = 1, ε = 1, 1 against 2" + C + "."),
    ("watson", "fun ε : ℝ => ε ^ ((N : ℝ) + β.re)", "fun ε : ℝ => ε ^ ((N : ℝ) + β.re + 1)",
     "O(ε^{N + Re β + 1}) in place of O(ε^{N + Re β}): false at β = 1, H = G = 1, ε₀ = 1, N = 0, where the "
     "integral is ε (`control_rate`)."),
    ("integrableOn_eul", "(hz : ‖z‖ < 1)", "(hz : ‖z‖ ≤ 1)",
     "‖z‖ ≤ 1 in place of ‖z‖ < 1: false at a = 1, b = 1, c = 2, z = 1, where the integrand is 1/(1 − t)" + C
     + "."),
    ("integrableOn_tauI", "(hcb : 0 < (c - b).re)", "(hcb : 0 ≤ (c - b).re)",
     "0 ≤ Re(c − b) in place of 0 < Re(c − b): false at a = 0, b = c = 1, z = 0, where the integrand is 1 on τ > 0"
     + C + "."),
    ("integrableOn_G", "(hκ : ((2 + s) / 2).re < kap ε)", "(hκ : ((2 + s) / 2).re ≤ kap ε)",
     "Re β ≤ κ in place of Re β < κ: false at x = 1/2, s = 0, ε = 1 (κ = 1 = Re β), where e^{−τ}G tends to "
     "(3/4)^{−1/2} as τ → ∞" + C + "."),
    ("re_beta", "= 1 + s.re / 2", "= 1 + s.re", "1 + Re s in place of 1 + Re s/2: false at s = 2, 2 against 3."),
    ("exists_eps0", "ε ≤ ε₀ →", "ε₀ ≤ ε →",
     "ε₀ ≤ ε in place of ε ≤ ε₀: false at s = 0, where ε = max(ε₀, 1) has κ ≤ 1 = Re β."),
    ("analyticAt_Hg", "AnalyticAt ℂ (Hg x s) 0", "AnalyticAt ℂ (fun t => Hg x s t / t) 0",
     "Hg/t in place of Hg: false at every 0 < x < 1 and s, since Hg x s 0 = 2^{s/2} ≠ 0 and Hg/t is unbounded "
     "near 0" + C + "."),
    ("step_ii", "2 * ∑ m ∈ Finset.range N", "∑ m ∈ Finset.range N",
     "without the factor 2 of the sum: false at x = 1/2, s = 0, N = 1, where the remainder is ε + O(ε²) "
     "(H_0 = 1)" + C + "."),
    ("y_watson", "(kap ε) * (2 * ∑", "(kap ε) * (∑",
     "without the factor 2 of the sum: false at x = 1/2, s = 0, N = 1, where the R it forces is ε + O(ε²)" + C
     + "."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in "
                     "`DSS/Proposition4Watson.lean` "
                     "(Proposition 4's step (ii), Watson's lemma, FORMAL.md row 8; the controls are not copied). "
                     "This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zf.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zf.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("open Complex Filter Topology Set MeasureTheory Asymptotics\n\nnoncomputable section\n\n"
           "namespace DSS.Proposition4Watson\n\nopen DSS.Proposition4 (w Hg q q_zero differentiableAt_Hg branch)\n"
           "open DSS.Proposition4Euler (eul tauI G G_eq_Hg y_tau P tauI_kap subst_pt image_f hasDerivAt_f injOn_f\n"
           "  binom_hasSum A summable_A)\nopen DSS.Proposition4Rate (kap)\n\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
out += [mutate(src, *m) for m in sorted(MUTS, key=lambda m: pos[m[0]])]
out.append("end DSS.Proposition4Watson\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zf.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zf:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
