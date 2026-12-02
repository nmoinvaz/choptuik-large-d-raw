"""Write review/MustFail1135z.lean: each theorem of DSS/LemmaB51Kappa.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/kappa/mkmustfail1135z.py N_ERRORS
The points named in the docstrings are checked by scratch1135/kappa/check_kappa.py (part 3, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/LemmaB51Kappa.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


P0 = "n = 100, s = 1, ξ = 1 + i"
G0 = "q = 1 + cos, Π = sin, p = cos, a = ω = 1"
MUTS = [
    ("sq_sub_one_ne", "x ^ 2 - 1 ≠ 0", "x ^ 2 - 4 ≠ 0", "4 in place of 1: false at x = 2."),
    ("fast_y", "(1 - (1 - x) / (1 + x)) = yfac x", "(1 + (1 - x) / (1 + x)) = yfac x",
     "A + B in place of A − B: false at x = 2, where the left side is −4/3 and yfac 2 = −8/3."),
    ("fast_sigma", "(1 + (1 - x) / (1 + x))) = sfac n x", "(1 - (1 - x) / (1 + x))) = sfac n x",
     "A − B in place of A + B: false at n = 1, x = 2, where the left side is −8/3 and sfac 1 2 = −4/3."),
    ("yfac_eq", "yfac x = -2 * (1 - m⁻¹)⁻¹", "yfac x = 2 * (1 - m⁻¹)⁻¹",
     "2 in place of −2: false at x = 2, m = 4, where yfac 2 = −8/3."),
    ("yfac_hasSum", "-2 * m⁻¹ ^ k", "-2 * m⁻¹ ^ (k + 1)",
     "The series from k = 1: false at x = 2, m = 4, where it sums to −2/3 and yfac 2 = −8/3."),
    ("yfac_sub_le", "≤ 4 * ‖m⁻¹‖ ^ 2", "≤ 4 * ‖m⁻¹‖ ^ 3",
     "|m|⁻³ in place of |m|⁻²: false at x = 2, m = 4, where the left side is 1/6 and the right 1/16."),
    ("log_eq_of_exp_eq", "< 2 * Real.pi", "< 3 * Real.pi",
     "3π in place of 2π: false at u = 1, v = 2πi, where log 1 = 0."),
    ("ne_zero_of_re_pos", "(hre : 0 < ξ.re)", "(hre : 0 ≤ ξ.re)", "Re ξ ≥ 0 in place of Re ξ > 0: false at ξ = 0."),
    ("log_sq", "(hre : 0 < ξ.re)", "(hre : 0 ≤ ξ.re)",
     "Re ξ ≥ 0 in place of Re ξ > 0: false at ξ = −i, where log((−i)²) = iπ and 2 log(−i) = −iπ."),
    ("norm_t", "= 1 / (n * ‖ξ‖ ^ 2)", "= 1 / (n * ‖ξ‖)", "|ξ| in place of |ξ|²: false at n = 1, ξ = 2."),
    ("sqrt_mul_sq", "= n * ξ ^ 2", "= n * ξ", "ξ in place of ξ²: false at n = 1, ξ = 2."),
    ("log_one_sub_sq", "- s * Real.pi * I +", "+ s * Real.pi * I +",
     "+isπ in place of −isπ: false at %s, where the two sides differ by 2πi." % P0),
    ("label_eq", "+ I * s * Real.pi * ω -", "- I * s * Real.pi * ω -",
     "−isπω in place of +isπω: false at %s, ω = 1, θ = 0." % P0),
    ("gravity_eq", "exp (-(s * (Real.pi * a * I)))", "exp (s * (Real.pi * a * I))",
     "e^{isπa} in place of e^{−isπa}: false at %s, a = 1/2, where the ratio of the two sides is e^{iπ} = −1." % P0),
    ("gauge_integral", "- (Pi (θ₀ + ω * Real.log (1 - x ^ 2)) - Pi θ₀)",
     "+ (Pi (θ₀ + ω * Real.log (1 - x ^ 2)) - Pi θ₀)",
     "Π with a plus sign: false at %s, θ₀ = 0, x = 1/2, since sin ln(3/4) ≠ 0." % G0),
    ("gauge_exp", "/ Real.exp (Pi θ₀)", "* Real.exp (Pi θ₀)",
     "e^{Π(θ₀)} in place of e^{−Π(θ₀)}: false at %s, θ₀ = π/2, x = 1/2, where the ratio of the two sides is e²." % G0),
    ("amp_split", "* ((x : ℂ) / (1 - x))", "* ((x : ℂ) / (1 + x))",
     "x/(1 + x) in place of x/(1 − x): false at %s, μ = θ = 0, x = 1/2." % G0),
    ("Yout_eq", "= Gy n a μ ω θ (Pi θ) x", "= Gy n (a + 1) μ ω θ (Pi θ) x",
     "a + 1 in place of a: false at n = 1, %s, μ = θ = 0, x = 1/2, where the ratio of the two sides is 1 − x² = 3/4." % G0),
    ("Sout_eq", "= Gs n a μ ω θ (Pi θ) x", "= Gs n (a + 1) μ ω θ (Pi θ) x",
     "a + 1 in place of a: false at n = 1, %s, μ = θ = 0, x = 1/2." % G0),
    ("sq_ne_one_of_mem_V", "z ^ 2 - 1 ≠ 0", "z ^ 2 + 1 ≠ 0", "z² + 1 in place of z² − 1: false at z = i ∈ V."),
    ("Gy_differentiableOn", "(Gy n a μ ω θ P) V", "(Gy n a μ ω θ P) univ",
     "ℂ in place of V: false at n = 0, a = μ = ω = θ = P = 0, where Gy = yfac has a pole at x = 1."),
    ("Gs_differentiableOn", "(Gs n a μ ω θ P) V", "(Gs n a μ ω θ P) univ",
     "ℂ in place of V: false at n = 1, a = μ = ω = θ = P = 0, where Gs x = 2(1 − x²)^{−1/2} on 0 < x < 1, unbounded "
     "near x = 1."),
    ("eqOn_of_real", "(hc : IsPreconnected U)", "(hc : True)",
     "U not connected: false at U = D(0, 1) ∪ D(5i, 1), f = 0 and g = 0 on D(0, 1), 1 on D(5i, 1)."),
    ("continuation_Gy", "EqOn g (Gy n a μ ω θ (Pi θ)) U", "EqOn g (Gy n (a + 1) μ ω θ (Pi θ)) U",
     "a + 1 in place of a: false at n = 1, %s, μ = θ = 0, U = D(1/2, 1/4), g = Gy 1 1 0 1 0 0, at x = 1/2." % G0),
    ("continuation_Gs", "EqOn g (Gs n a μ ω θ (Pi θ)) U", "EqOn g (Gs n (a + 1) μ ω θ (Pi θ)) U",
     "a + 1 in place of a: false at n = 1, %s, μ = θ = 0, U = D(1/2, 1/4), g = Gs 1 1 0 1 0 0, at x = 1/2." % G0),
    ("Phi_sign", "= wC x + s * (Real.pi / 2) * I", "= wC x - s * (Real.pi / 2) * I",
     "−sπ/2 in place of +sπ/2: false at s = 1, x = 2 + i."),
    ("kappa_core", "* kappa s n a μ ω * (1 + r)", "* kappa (-s) n a μ ω * (1 + r)",
     "κ of the other side: false at %s, a = 0, μ = ω = 1, θ = P = 0, where κ^{−1}/κ^{1} = e^{2π} and the bound is "
     "below 0.03." % P0),
    ("sfac_eq", "(ξ ^ 2) ^ (-(1 / 2) : ℂ) * yfac", "(ξ ^ 2) ^ ((1 / 2) : ℂ) * yfac",
     "z^{1/2} in place of z^{−1/2}: false at n = 1, ξ = 2, where sfac 1 2 = −4/3 and 2 yfac 2 = −16/3."),
    ("kappa_sigma", "* (ξ ^ 2) ^ (-(1 / 2) : ℂ) * (1 + r)", "* (ξ ^ 2) ^ ((1 / 2) : ℂ) * (1 + r)",
     "z^{1/2} in place of z^{−1/2}: false at %s, a = 0, μ = ω = 1, θ = P = 0, where the ratio of the two is z = 2i." % P0),
    ("kappa_small", "≤ (1 + 6 * C)", "≤ (1 + 5 * C)",
     "5|c| in place of 6|c|: false at n = 1, ξ = 1, C = 1, where the left side is 7."),
    ("kappa_ne_zero", "kappa s n a μ ω ≠ 0", "kappa s n a μ ω ≠ -2",
     "−2 in place of 0: false at s = 1, n = 4, a = μ = ω = 0, where κ = −2 e^{−2πi} = −2."),
    ("Yin_ne_zero", "(hξ : ξ ≠ 0)", "(hξ : ξ ≠ 1)",
     "ξ ≠ 1 in place of ξ ≠ 0: false at ξ = 0, a = 1, where (ξ²)^a = 0."),
    ("lemmaB51_34", "* kappa s n a μ ω * (1 + r)", "* kappa (-s) n a μ ω * (1 + r)",
     "κ of the other side: false at %s, %s, μ = 1, θ = 0, U = V, g = Gy, where κ^{−1}/κ^{1} = e^{2π}." % (P0, G0)),
    ("lemmaB51_34_sigma", "* kappa s n a μ ω * (ξ ^ 2)", "* kappa (-s) n a μ ω * (ξ ^ 2)",
     "κ of the other side: false at %s, %s, μ = 1, θ = 0, U = V, g = Gs, where κ^{−1}/κ^{1} = e^{2π}." % (P0, G0)),
    ("one_add_I_ne_zero", "(1 + I : ℂ) ≠ 0", "(1 + I : ℂ) ≠ 1 + I", "1 + i in place of 0: false."),
    ("bound_num", "R ≤ 1 / 2", "R ≤ 1 / 100",
     "1/100 in place of 1/2: false at C = 2 and R = 1/400 + 3/100 · 401/400, about 0.033."),
    ("ratio_of_two", "1 + r₀ = u * (1 + r)", "1 + r₀ = u * (1 - r)",
     "1 − r in place of 1 + r: false at Y = k = u = r₀ = r = 1."),
    ("norm_one_add_I_sq", "‖(1 + I : ℂ)‖ ^ 2 = 2", "‖(1 + I : ℂ)‖ ^ 2 = 1", "1 in place of 2: false."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/LemmaB51Kappa.lean` "
                     "(row 13 of proof/FORMAL.md: Lemma B5.1 (3)–(4) and κ; the controls are not copied). "
                     "This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135z.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names; D(c, r) is the open disc. Made by the scratch script `mkmustfail1135z.py`, which copies each true
theorem and changes only its statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.LemmaB51\n\nopen Complex Filter Topology Set intervalIntegral MeasureTheory\n\n"
           "noncomputable section\n\n")
out += [mutate(src, *m) for m in MUTS]
out.append("end\n\nend DSS.LemmaB51\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135z.lean", "w", encoding="utf-8").write(text)
print("MustFail1135z:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
