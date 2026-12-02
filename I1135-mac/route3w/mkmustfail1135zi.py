"""Write review/MustFail1135zi.lean: theorems of DSS/Route3W.lean (controls excepted) copied with one change
to their statements, under their own proof scripts. Run from lean/:
python3 scratch1135/route3w/mkmustfail1135zi.py N_ERRORS
The points named in the docstrings are checked by scratch1135/route3w/check_w.py (part 4, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Route3W.lean"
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


C = " (check_w.py, part 4)"
SC = " (split_check.py, raw I1135-mac/split, part 5)"
MUTS = [
    ("fac_nonneg", "0 ≤ fac X c m", "fac X c m ≤ 0",
     "fac ≤ 0 in place of 0 ≤ fac: false at X = c = 1, m = 0, where fac = 1" + C + "."),
    ("G_nonneg", "0 ≤ G X c l", "G X c l ≤ 0",
     "G ≤ 0 in place of 0 ≤ G: false at l = 0, where G = 1" + C + "."),
    ("norm_rho_sq", "G ((w / 2) ^ 2) (nu ^ 2) l", "G ((w / 2) ^ 2) nu l",
     "c = ν in place of ν²: false at w = 2, ν = 2, l = 1, where ‖ρ‖² = 2/17 and G(1, 2, 1) = 10/27" + C + "."),
    ("ratio_anti", "(hc : 1 ≤ c)", "(hc : 0 ≤ c)",
     "c ≥ 0 in place of c ≥ 1: false at A = X = 1, Y = 2, c = 0, where 3 ≤ 2 is claimed" + C + "."),
    ("fac_anti", "fac Y c m ≤ fac X c m", "fac X c m ≤ fac Y c m",
     "the order reversed: false at X = 1, Y = 2, c = 4, m = 0, where fac X = 2/17 and fac Y = 1/11" + C + "."),
    ("G_anti", "G Y c l ≤ G X c l", "G X c l ≤ G Y c l",
     "the order reversed: false at X = 1, Y = 2, c = 4, l = 1, where G X = 2/17 and G Y = 1/11" + C + "."),
    ("half_ω", "Real.pi / 1.64389375", "Real.pi / 1.6438937",
     "1.6438937 in place of 1.64389375: false, since π ≠ 0" + C + "."),
    ("X_ge", "(36521 / 10000 : ℝ) ≤", "(36522 / 10000 : ℝ) ≤",
     "3.6522 in place of 3.6521: false, (ω/2)² = 3.6521807" + C + "."),
    ("X_le", "≤ (36522 / 10000 : ℝ)", "≤ (36521 / 10000 : ℝ)",
     "3.6521 in place of 3.6522: false, (ω/2)² = 3.6521807" + C + "."),
    ("W_three", "≤ Wsup ^ 2", "≤ Wsup ^ 2 * 99 / 100",
     "0.99 W² in place of W²: false, 9‖ρ^{+1}_{10}‖² = 0.99965 W² at ν = 3" + C + "."),
    ("W_four", "≤ Wsup ^ 2", "≤ Wsup ^ 2 / 1000",
     "W²/1000 in place of W²: false, 16‖ρ^{+1}_{10}‖² = 0.0011912 W² at ν = 4" + C + "."),
    ("fac_le_crude", "/ c ^ 2", "/ c ^ 3",
     "c³ in place of c²: false at X₀ = X = 1, c = 2, m = 0, where fac = 10/27 and the bound is 5/16" + C + "."),
    ("Kc_nonneg", "0 ≤ Kc", "Kc ≤ 0",
     "Kc ≤ 0 in place of 0 ≤ Kc: false, every factor is at least 1" + C + "."),
    ("Kc_le", "Kc / 5 ^ 38", "Kc / 4 ^ 38",
     "4³⁸ in place of 5³⁸: false, Kc/4³⁸ = 6.0 W²" + C + "."),
    ("W_five", "(hnu : 5 ≤ nu)", "(hnu : 2 ≤ nu)",
     "ν ≥ 2 in place of ν ≥ 5: false at ν = 2, where 4‖ρ^{+1}_{10}‖² = 1744 W²" + C + "."),
    ("W_le", "(hnu : 3 ≤ nu)", "(hnu : 2 ≤ nu)",
     "ν ≥ 2 in place of ν ≥ 3: false at ν = 2 (j₀ = 10), where 2‖ρ^{+1}_{10}‖ = 0.019750 = 41.8 W" + C + "."),
    ("weight_pm_W", "(hnu : 3 ≤ nu)", "(hnu : 2 ≤ nu)",
     "ν ≥ 2 in place of ν ≥ 3: false at ν = 2, j = 10, s = 1, where ‖ρ^{+1}_{10}‖ν² = 0.039500 > 2W" + C + "."),
    ("tail_split_minus_W", "284492 / 10000 * |p|", "284492 / 10000 * p",
     "|p| → p: false at ν = 3, j = 10, p = −1 with Lean's ω, where hC holds" + SC + " and the right side is "
     "negative."),
    ("tail_split_zero_W", "568735 / 10000 * |p|", "568735 / 10000 * p",
     "|p| → p: false at ν = 3, j = 10, p = −1 with Lean's ω, where hC holds" + SC + " and the right side is "
     "negative."),
    ("tail_split_plus_W", "4766110 * |p|", "4766110 * p",
     "|p| → p: false at ν = 3, j = 10, p = −1 with Lean's ω, where hC holds" + SC + " and the right side is "
     "negative."),
    ("not_le_of_G", "(hX₁ : (ω / 2) ^ 2 ≤ X₁)", "(hX₁ : X₁ ≤ (ω / 2) ^ 2)",
     "X₁ ≤ (ω/2)² in place of X₁ ≥ (ω/2)²: false at ν = 3, b = 1, X₁ = 0, l = 1, where b² = 1 < 9 = ν²G(0, 9, 1) "
     "and 3‖ρ^{+1}_1‖ = 0.3816 ≤ 1" + C + "."),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in "
                     "`DSS/Route3W.lean` (B6's weight W at j₀ on route 3, FORMAL.md row 21; the controls are "
                     "not copied). This file must NOT compile. "
                     "From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zi.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zi.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.Route3W\n\nopen Complex Finset DSS.Route3 DSS.Route3Split DSS.Route3Interior\n\nnoncomputable section\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
for m in sorted(MUTS, key=lambda m: pos[m[0]]):
    out.append(mutate(src, *m))
out.append("end\n\nend DSS.Route3W\n")
names = [x for x in re.findall(r"\n(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zi.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zi:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
