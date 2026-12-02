"""Write review/MustFail1135zb.lean: each theorem of DSS/Proposition3Cons.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/:
python3 scratch1135/p3c/mkmustfail1135zb.py N_ERRORS
The points named in the docstrings are checked by scratch1135/p3c/check_p3c.py (part 4, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition3Cons.lean"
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


Z = "F = 0, ω = θ₀ = 0, A(x, θ) = x/(1 − x) (a solution of eq:transport, A₀ = 1)"
MUTS = [
    ("chr_zero", "chr w θ0 0 = θ0", "chr w θ0 0 = θ0 + w", "θ₀ + ω in place of θ₀: false at ω = 1."),
    ("chr_eq_iff", "θ0 = θ - w * Real.log (1 - x ^ 2)", "θ0 = θ + w * Real.log (1 - x ^ 2)",
     "θ + ω ln(1 − x²) in place of θ − ω ln(1 − x²): false at ω = 1, x = 1/2, θ = 0, θ₀ = −ln(3/4)."),
    ("tendsto_chr", "(𝓝 θ0)", "(𝓝 (θ0 + 1))", "θ₀ + 1 in place of θ₀: false for every ω, θ₀ (the limit is θ₀)."),
    ("uIcc_sub", "uIcc 0 x ⊆ Ioo (-1) 1", "uIcc 0 x ⊆ Ioo 0 1",
     "(0, 1) in place of (−1, 1): false at x = 1/2, since 0 ∈ [0, 1/2]."),
    ("kern_eq_comp", "-(1 / w) *", "(1 / w) *",
     "+1/ω in place of −1/ω: false at F = 1, ω = 1, θ₀ = 0, t = 1/2, 4/3 against −4/3."),
    ("int_kern_eq", "(∫ θ in chr w θ0 x..θ0, F θ ^ 2) / w", "(∫ θ in chr w θ0 x..θ0, F θ ^ 2) * w",
     "× ω in place of / ω: false at F = 1, ω = 2, θ₀ = 0, x = 1/2, −ln(3/4) against −4 ln(3/4)."),
    ("intervalIntegrable_sq", "(hF : Continuous F)", "(hF : ContinuousOn F (Ioi 0))",
     "F continuous on x > 0 only: false at F(x) = 1/x, a = 0, b = 1, where F² = 1/x² is not integrable on [0, 1]."),
    ("Hosc_periodic", "Function.Periodic (Hosc F) (2 * Real.pi)", "Function.Periodic (Hosc F) Real.pi",
     "Period π in place of 2π: false at F = 1 + sin, where H = 2 − 2 cos θ − sin(2θ)/4 and H(π) − H(0) = 4."),
    ("continuous_Hosc", "Continuous (Hosc F)", "Continuous (fun θ => (Hosc F θ)⁻¹)",
     "1/H in place of H: false at F = sin, where H = −sin(2θ)/4, so 1/H → −∞ as θ → 0⁺ while Lean's 1/H(0) is 0."),
    ("Hosc_bound", "(hp : Function.Periodic F (2 * Real.pi))", "(hp : True)",
     "Without F 2π-periodic: false at F(θ) = θ, where H = θ³/3 − 4π²θ/3 is unbounded."),
    ("int_kern_light_cone", "(∫ t in (0 : ℝ)..x, kern F w θ0 t) + avgF2 F * Real.log (1 - x ^ 2)",
     "(∫ t in (0 : ℝ)..x, kern F w θ0 t) - avgF2 F * Real.log (1 - x ^ 2)",
     "−⟨F²⟩ ln(1 − x²) in place of +⟨F²⟩ ln(1 − x²): false at F = 1, ω = 1, θ₀ = 0, x = 1/2, where H = 0 and the "
     "left side is −2 ln(3/4)."),
    ("light_cone_bound", "(hw : w ≠ 0)", "(hw : 0 ≤ w)",
     "ω ≥ 0 in place of ω ≠ 0: false at F = sin, ω = 0, θ₀ = 0, where the integral is 0 and ⟨F²⟩ ln(1 − x²)/1 = "
     "ln(1 − x²)/2 is unbounded."),
    ("g_eq", "g 0 w θ0 x = x / (1 - x)", "g 0 w θ0 x = x / (1 + x)",
     "x/(1 + x) in place of x/(1 − x): false at x = 1/2, 1 against 1/3."),
    ("kern_nonneg", "(ht : t ∈ Ico (0 : ℝ) 1)", "(ht : t ∈ Ico (0 : ℝ) 2)",
     "[0, 2) in place of [0, 1): false at F = 1, t = 3/2, where the kernel is 3/(1 − 9/4) = −12/5."),
    ("gravity_le_one", "Real.exp (-∫ t in (0 : ℝ)..x, kern F w θ0 t) ≤ 1",
     "Real.exp (-∫ t in (0 : ℝ)..x, kern F w θ0 t) < 1", "< 1 in place of ≤ 1: false at x = 0, where the factor is 1."),
    ("gravity_light_cone", "(1 - x ^ 2) ^ avgF2 F * Real.exp ψ", "(1 - x ^ 2) ^ (2 * avgF2 F) * Real.exp ψ",
     "(1 − x²)^(2⟨F²⟩) in place of (1 − x²)^⟨F²⟩: false at F = 1, ω = 1, θ₀ = 0, where the factor is (1 − x²) "
     "exactly, so ψ = −ln(1 − x²) is unbounded."),
    ("gravity_tendsto_zero", "(havg : 0 < avgF2 F)", "(havg : 0 ≤ avgF2 F)",
     "⟨F²⟩ ≥ 0 in place of ⟨F²⟩ > 0: false at F = 0, ω = 1, θ₀ = 0, where the factor is 1."),
    ("exp_nPhi", "x ^ (-n) * (1 - x ^ 2) ^ (n / 2)", "x ^ n * (1 - x ^ 2) ^ (n / 2)",
     "x^n in place of x^(−n): false at n = 1, x = 1/2, √3 against √3/4."),
    ("fastDiff_eq", "2 * a0 * x ^ (2 - n)", "a0 * x ^ (2 - n)",
     "A₀ in place of 2A₀: false at %s, a₀ = 1, n = 2, x = 1/2, where δp − δm = 2." % Z),
    ("centre_limit", "(𝓝 (2 * a0))", "(𝓝 a0)", "A₀ in place of 2A₀: false at %s, a₀ = 1, n = 3." % Z),
    ("a0_eq_zero_of_tendsto", "(𝓝 0)) : a0 = 0", "(𝓝 2)) : a0 = 0",
     "Limit 2 in place of 0: false at %s, a₀ = 1, n = 3, where the limit is 2 and a₀ ≠ 0." % Z),
    ("regular_of_bounded", "(hn : 2 < n)", "(hn : 2 ≤ n)",
     "n ≥ 2 in place of n > 2: false at %s, a₀ = 1, n = 2, where δp − δm = 2 is bounded." % Z),
    ("regular_of_tendsto_zero", "(hn : 2 ≤ n)", "(hn : 1 ≤ n)",
     "n ≥ 1 in place of n ≥ 2: false at %s, a₀ = 1, n = 1, where δp − δm = 2x/√(1 − x²) → 0." % Z),
    ("consequence_iii", "(hn : 2 < n)", "(hn : 2 ≤ n)",
     "n ≥ 2 in place of n > 2: false at %s, n = 2, where δp − δm = 2 on every characteristic and A ≠ 0." % Z),
    ("consequence_iii_vanish", "(hn : 2 ≤ n)", "(hn : 1 ≤ n)",
     "n ≥ 1 in place of n ≥ 2: false at %s, n = 1, where δp − δm = 2x/√(1 − x²) → 0 and A ≠ 0." % Z),
    ("consequence_i", "(1 - x ^ 2) ^ (n / 2 - 1 + avgF2 F)", "(1 - x ^ 2) ^ (n / 2 - 1)",
     "Without the shift ⟨F²⟩: false at F = 1, ω = 1, A₀ = 1, A(x, θ) = g(x) on the characteristic through "
     "θ − ln(1 − x²), where δp − δm = 2x^(2−n)(1 − x²)^(n/2) exactly, so ψ = ln(1 − x²) is unbounded."),
    ("integral_sin_sq_two_pi", "= Real.pi", "= 2 * Real.pi", "2π in place of π: ∫₀^{2π} sin² = π."),
    ("avgF2_sin", "= 1 / 2", "= 1", "1 in place of 1/2: ⟨sin²⟩ = 1/2."),
    ("avgF2_one", ") = 1", ") = 2", "2 in place of 1: ⟨1⟩ = 1."),
    ("exists_log_eq", "(ha : 0 < a)", "(ha : -1 < a)",
     "a > −1 in place of a > 0: false at a = −1/2, since ln(1 − x²) ≤ 0 < 1/2 on (−1, 1)."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition3Cons.lean` "
                     "(row 7 of proof/FORMAL.md: Proposition 3, consequences (i) and (iii); the controls are not "
                     "copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zb.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zb.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.Proposition3Cons\n\nopen Filter Topology Set intervalIntegral DSS.Proposition3\n\n"
           "noncomputable section\n\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
out += [mutate(src, *m) for m in sorted(MUTS, key=lambda m: pos[m[0]])]
out.append("end\n\nend DSS.Proposition3Cons\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zb.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zb:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
