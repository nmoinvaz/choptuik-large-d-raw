"""Write review/MustFail1135ze.lean: each theorem of DSS/Proposition4Euler.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/:
python3 scratch1135/euler/mkmustfail1135ze.py N_ERRORS
The points named in the docstrings are checked by scratch1135/euler/check_euler.py (part 5, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition4Euler.lean"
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


C = " (check_euler.py computes both)"
MUTS = [
    ("choose_eq", "Ring.choose (a + n - 1) n", "Ring.choose (a + n) n",
     "a + n in place of a + n − 1: false at a = 1, n = 1, 2 against 1."),
    ("binom_series", "(fun u => (1 - u) ^ (-a))", "(fun u => (1 - u) ^ a)",
     "(1 − u)^a in place of (1 − u)^{−a}: false at a = 1, u = 1/2, where the series sums to 2 and (1 − u)^a = 1/2."),
    ("binom_hasSum", "((1 - u) ^ (-a))", "((1 - u) ^ a)",
     "(1 − u)^a in place of (1 − u)^{−a}: false at a = 1, u = 1/2, 2 against 1/2."),
    ("summable_A", "(hr : r < 1)", "(hr : r ≤ 1)",
     "r ≤ 1 in place of r < 1: false at a = 1, r = 1, where every term is 1."),
    ("not_pole", "(hb : 0 < b.re)", "(hb : 0 ≤ b.re)", "0 ≤ Re b in place of 0 < Re b: false at b = 0, k = 0."),
    ("re_add_nat_pos", "(hb : 0 < b.re)", "(hb : 0 ≤ b.re)",
     "0 ≤ Re b in place of 0 < Re b: false at b = 0, n = 0."),
    ("Gamma_add_nat_eq", "(ascPochhammer ℂ n).eval b", "(ascPochhammer ℂ (n + 1)).eval b",
     "(b)_{n+1} in place of (b)_n: false at b = 2, n = 0, 1 against 2."),
    ("poch_ne_zero", "(hc : 0 < c.re)", "(hc : 0 ≤ c.re)",
     "0 ≤ Re c in place of 0 < Re c: false at c = 0, n = 1, where (0)_1 = 0."),
    ("beta_term", "Gamma b * Gamma (c - b) / Gamma c", "Gamma b * Gamma (c - b) * Gamma c",
     "Γ(b)Γ(c − b)Γ(c) in place of Γ(b)Γ(c − b)/Γ(c): false at b = 1, c = 3, n = 0 (any a, z), 1/2 against 2."),
    ("euler", "(hcb : 0 < (c - b).re)", "(hcb : 0 ≤ (c - b).re)",
     "0 ≤ Re(c − b) in place of 0 < Re(c − b): false at a = 0, b = c = 1, z = 0, 1 against 0 (`control_hcb`)."),
    ("exp_real_cpow", "Complex.exp (r * w)", "Complex.exp (r + w)",
     "r + w in place of rw: false at r = 0, w = 1, 1 against e."),
    ("image_f", "= Ioo 0 1", "= Ioc 0 1", "Ioc in place of Ioo: false, since 1 = 1 − e^{−2τ} has no solution."),
    ("hasDerivAt_f", "(2 * Real.exp (-2 * τ))", "(-2 * Real.exp (-2 * τ))",
     "−2e^{−2τ} in place of 2e^{−2τ}: false at every τ, since the derivative is unique and e^{−2τ} > 0."),
    ("injOn_f", "1 - Real.exp (-2 * τ)", "1 - Real.exp (-2 * |τ - 1|)",
     "|τ − 1| in place of τ: false at u = 1/2, v = 3/2, which have the same image."),
    ("subst_pt", "= 2 * tauI a b c z τ", "= tauI a b c z τ",
     "without the factor 2: false at a = 0, b = c = 1, z = 0, τ = 0, 2 against 1."),
    ("euler_tau", "= 2 * ∫ τ in Ioi (0 : ℝ), tauI a b c z τ", "= ∫ τ in Ioi (0 : ℝ), tauI a b c z τ",
     "without the factor 2: false at a = 0, b = 1, c = 2, z = 0, 1 against 1/2 (`control_two`)."),
    ("Q_eq_P", "((2 * ε : ℝ) : ℂ) ^ β", "((ε : ℝ) : ℂ) ^ β",
     "ε^β in place of (2ε)^β: false at β = 1, ε = 1/3 (κ = 2), 1/2 against 1/4."),
    ("tauI_kap", "= Complex.exp (-τ / ε) * G x s τ", "= Complex.exp (τ / ε) * G x s τ",
     "e^{τ/ε} in place of e^{−τ/ε}: false at x = 0, s = 0, ε = 1, τ = 1, 1 against e²."),
    ("G_eq_Hg", "(τ : ℂ) ^ (s / 2) * Hg x s τ", "(τ : ℂ) ^ (s / 2 + 1) * Hg x s τ",
     "τ^{s/2 + 1} in place of τ^{s/2}: false at x = 1/2, s = 0, τ = 2, where G ≠ 0, G against 2G" + C + "."),
    ("y_tau", "x * P ((2 + s) / 2) (kap ε) * (2 * ∫", "x * P ((2 + s) / 2) (kap ε) * (∫",
     "without the factor 2: false at x = 1/2, s = 0, ε = 1/2 (κ = 3/2 > Re β = 1), where y = artanh(1/2) ≠ 0"
     + C + "."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition4Euler.lean` "
                     "(Proposition 4's step (i), Euler's integral and its τ form, FORMAL.md row 8; the controls are "
                     "not copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135ze.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135ze.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("open Complex Filter Topology Set MeasureTheory\nopen scoped Nat\n\nnoncomputable section\n\n"
           "namespace DSS.Proposition4Euler\n\nopen DSS.Proposition4 (w Hg Hg_real)\nopen DSS.Proposition4Rate (kap Q)\n\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
out += [mutate(src, *m) for m in sorted(MUTS, key=lambda m: pos[m[0]])]
out.append("end DSS.Proposition4Euler\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135ze.lean", "w", encoding="utf-8").write(text)
print("MustFail1135ze:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
