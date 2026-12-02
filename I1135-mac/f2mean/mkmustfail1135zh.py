"""Write review/MustFail1135zh.lean: theorems of DSS/Proposition3Mean.lean (controls excepted) copied with one change
to their statements, under their own proof scripts. Run from lean/:
python3 scratch1135/f2mean/mkmustfail1135zh.py N_ERRORS
The points named in the docstrings are checked by scratch1135/f2mean/check_f2mean.py (part 5, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Proposition3Mean.lean"
STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |section |variable |open |@\[)")


def block(src, name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    kind, blk, i = block(src, name)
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


C = " (check_f2mean.py, part 5)"
MUTS = [
    ("integral_cos_int", "then 2 * π else 0", "then π else 0",
     "π in place of 2π: false at m = 0, where the integral is 2π" + C + "."),
    ("integral_sin_int", "sin (m * θ) = 0", "cos (m * θ) = 0",
     "cos in place of sin: false at m = 0, where ∫₀^{2π} cos 0θ = 2π" + C + "."),
    ("continuous_trm", "Continuous (trm a b k)", "Continuous fun θ => trm a b k θ / θ",
     "trm a b k θ / θ in place of trm a b k θ: discontinuous at θ = 0 for a = 1, b = 0, k = 0 (value 0 at 0, 1/θ "
     "near it)" + C + "."),
    ("integral_trm", "(hk : k ≠ 0)", "(hk : k ≠ 1)",
     "k ≠ 1 in place of k ≠ 0: false at k = 0, a = 1, where the integral is 2π" + C + "."),
    ("trm_mul", "(a * a' + b * b') / 2 * cos (((j - k", "(a * a' - b * b') / 2 * cos (((j - k",
     "a a′ − b b′ in place of a a′ + b b′ in the j − k cosine: false at j = k = 1, a = a′ = 0, b = b′ = 1, θ = π/2, "
     "1 against 0" + C + "."),
    ("integral_trm_mul", "then π * (a * a' + b * b')", "then 2 * π * (a * a' + b * b')",
     "2π in place of π: false at j = k = 1, a = a′ = 1, b = b′ = 0, where ∫₀^{2π} cos² θ = π" + C + "."),
    ("avgF2_trig", "b k ^ 2)) / 2", "b k ^ 2))",
     "no ½: false at S = {1}, c₀ = 0, a₁ = 1, b₁ = 0, where ⟨cos² θ⟩ = ½" + C + "."),
    ("avgF2_two_sines", "(a ^ 2 + b ^ 2) / 2", "(a ^ 2 + 9 * b ^ 2) / 2",
     "9b² in place of b²: false at a = 0, b = 1, where ⟨sin² 3θ⟩ = ½" + C + "."),
    ("avgF2_profile", "= 3.7234", "= 3.7",
     "3.7, the paper's rounding, in place of 3.7234: false, ⟨F²⟩ = (2.72² + 0.22²)/2 = 3.7234" + C + "."),
    ("profile_continuous", "sin (3 * θ)", "sin (3 / θ)",
     "sin(3/θ) in place of sin 3θ: discontinuous at θ = 0 (value 0 there, ±0.22 at θ = 3/(π/2 + 2πm) and "
     "3/(3π/2 + 2πm) for every m)" + C + "."),
    ("profile_periodic", "(2 * π)", "π",
     "period π in place of 2π: false at θ = π/2, where F(θ) = 2.5 and F(θ + π) = −2.5" + C + "."),
    ("light_cone_profile", "(1 - x ^ 2) ^ (3.7234 : ℝ)", "(1 - x ^ 2) ^ (3.7 : ℝ)",
     "exponent 3.7 in place of 3.7234: with the true statement, |0.0234 log(1 − x²)| would be bounded on (−1, 1), "
     "false as x → 1; at ω = 1, θ₀ = 0 the log of the factor minus 3.7 log(1 − x²) grows like 0.0234 log(1 − x²)"
     + C + "."),
    ("consequence_i_profile", "(n / 2 - 1 + 3.7234)", "(n / 2 - 1)",
     "the exponent without gravity, n/2 − 1, in place of n/2 − 1 + 3.7234: with the true statement, "
     "|3.7234 log(1 − x²)| would be bounded on (0, 1) wherever A₀ ≠ 0, false as x → 1 (A₀ = 1)" + C + "."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in "
                     "`DSS/Proposition3Mean.lean` (⟨F²⟩ of a trigonometric polynomial and Proposition 3 (i)'s "
                     "profile, FORMAL.md row 7; the controls are not copied). This file must NOT compile. "
                     "From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zh.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zh.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.Proposition3Cons\n\nopen Real DSS.Proposition3\n\nnoncomputable section\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
for m in sorted(MUTS, key=lambda m: pos[m[0]]):
    out.append(mutate(src, *m))
out.append("end\n\nend DSS.Proposition3Cons\n")
names = [x for x in re.findall(r"\n(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zh.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zh:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
