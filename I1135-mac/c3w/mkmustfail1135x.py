"""Write review/MustFail1135x.lean: each theorem of DSS/DarbouxSigmaBw.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/c3w/mkmustfail1135x.py N_ERRORS
The points named in the docstrings are computed by scratch1135/c3w/witnesses_c3w.py (witnesses.log)."""
import re
import sys
import textwrap

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end )")


def block(src, name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    k = src.rfind("/--", 0, i) if src[:i].endswith("-/\n") else i  # the set_option may stand above the docstring
    m1 = re.search(r"\n(set_option [^\n]* in\n)$", src[:k])
    m = STOP.search(src, i + 1)
    return m1.group(1) if m1 else "", m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    opt, kind, blk = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.split(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    return "%s%s\n%s\n" % (opt, textwrap.fill("/-- %s -/" % doc, 120), b)


BW = [
    ("r_le_of", "≤ R ^ 2)", "≤ 2 * R ^ 2)",
     "2R² in place of R²: false at w = Ω = 0, m = 0, R = 1/√8, where r₀ = 1/2 > R and the closed form is 1/4 = 2R²."),
    ("C3_of", "≤ C / (j : ℝ) ^ 3", "≤ C / (j : ℝ) ^ 4",
     "j⁴ in place of j³: false at w = ω∞ with C3_100's Ω, R_m and C = 109.80, J = j = 1600, where j⁴‖r_j/T_{j+1}‖ = "
     "9063.98."),
    ("rest_sum_of", "(hJ : 2 ≤ J)", "(hJ : 1 ≤ J)",
     "J ≥ 1 in place of J ≥ 2: false at w = ω∞, J = 1, N = 11, C = sup_{j ≥ 1} j³‖r_j/T_{j+1}‖ (finite by `rest_le`), "
     "where the bound is C/0 = 0 and ‖r_10/T_11‖ = 2.95e-3."),
    ("rest_tsum_of", "((J : ℝ) - 1) ^ 2)", "((J : ℝ) - 1) ^ 3)",
     "(J − 1)³ in place of (J − 1)²: false at w = ω∞, J = 1600, C = 109.80 (hC by C3_100), where the terms "
     "1600 ≤ j ≤ 1700 alone sum to 1.23e-7 > 109.80/(2 · 1599³) = 1.34e-8."),
    ("abs_cw", "≤ c * OM0", "≤ c * (38 / 10)", "3.8 in place of 3.8221364: false at c = 1, since ω∞ = 3.8221359."),
    ("BHi_99", "(1 / 1600)", "(1 / 800)", "X = 1/800 in place of 1/1600: false, B's upper end is 105.885 there."),
    ("BHi_100", "BHi OM0 R0_100", "BHi OM101 R0_100",
     "Ω = 1.01 · 3.8221364 in place of 3.8221364 with ω∞'s R_m: false, B's upper end is 109.843 there."),
    ("BHi_101", "≤ 11432 / 100", "≤ 11431 / 100", "114.31 in place of 114.32: false, B's upper end is 114.3188."),
    ("BHi_100_200", "(1 / 200)", "(1 / 100)", "X = 1/100 in place of 1/200: false, B's upper end is 116.99 there."),
    ("C3_99", "(j : ℝ) ^ 3", "(j : ℝ) ^ 4",
     "j⁴ in place of j³: false at w = 0.99 ω∞, j = 1600, where j⁴‖r_j/T_{j+1}‖ = 9262.78."),
    ("C3_100", "≤ 10980 / 100 /", "≤ 5 / 1 /",
     "C = 5 in place of 109.80: false at w = ω∞, j = 1600, where j³‖r_j/T_{j+1}‖ = 5.665."),
    ("C3_101", "≤ 11432 / 100 /", "≤ 5 / 1 /",
     "C = 5 in place of 114.32: false at w = 1.01 ω∞, j = 1600, where j³‖r_j/T_{j+1}‖ = 5.2024."),
    ("C3_100_200", "(j : ℝ) ^ 3", "(j : ℝ) ^ 4",
     "j⁴ in place of j³: false at w = ω∞, j = 200, where j⁴‖r_j/T_{j+1}‖ = 158.91."),
    ("rest_tsum_99", "((J : ℝ) - 1) ^ 2)", "((J : ℝ) - 1) ^ 3)",
     "(J − 1)³ in place of (J − 1)²: false at J = 1600, where the terms 1600 ≤ j ≤ 1700 alone sum to 1.29e-7 > "
     "105.45/(2 · 1599³) = 1.29e-8."),
    ("rest_tsum_100", "≤ 10980 / 100 /", "≤ 1 / 100 /",
     "C = 0.01 in place of 109.80: false at J = 1600, where the terms 1600 ≤ j ≤ 1700 alone sum to 1.23e-7 > "
     "0.01/(2 · 1599²) = 1.96e-9."),
    ("rest_tsum_101", "≤ 11432 / 100 /", "≤ 1 / 100 /",
     "C = 0.01 in place of 114.32: false at J = 1600, where the terms 1600 ≤ j ≤ 1700 alone sum to 1.09e-7 > "
     "0.01/(2 · 1599²) = 1.96e-9."),
    ("rest_tsum_100_200", "((J : ℝ) - 1) ^ 2)", "((J : ℝ) - 1) ^ 3)",
     "(J − 1)³ in place of (J − 1)²: false at J = 200, where the terms 200 ≤ j ≤ 300 alone sum to 2.63e-5 > "
     "113.07/(2 · 199³) = 7.17e-6."),
]
SECTIONS = [("DSS/DarbouxSigmaBw.lean", "DSS.DarbouxSigmaBw", "Finset DSS.DarbouxSigma DSS.DarbouxSigmaB", "", BW)]
copied = set()
for path, *_ in SECTIONS:
    copied |= set(open(path, encoding="utf-8").read().split("\n"))
missing = []
nerr = int(sys.argv[1])
n = sum(len(s[4]) for s in SECTIONS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/DarbouxSigmaBw.lean` "
                     "(row 16 part B of proof/FORMAL.md, proof/D_entire.md §6.3 and §6.5: C₃ at 0.99, 1 and 1.01 ω∞; "
                     "the controls are not copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135x.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135x.py`, which copies each true theorem and
changes only its statement.
-/
""" % (para, nerr)]
for path, ns, opens, extra, groups in SECTIONS:
    src = open(path, encoding="utf-8").read()
    out.append("namespace %s\n\nopen %s\n\nnoncomputable section\n\n%s" % (ns, opens, extra))
    out += [mutate(src, *m) for m in groups]
    out.append("end\n\nend %s\n" % ns)
    names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
    done = {m[0] for m in groups}
    missing += [x for x in names if not x.startswith("control_") and x not in done]
    assert done <= set(names), done - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]  # proof lines are copied as they stand
assert not long, long
open("review/MustFail1135x.lean", "w", encoding="utf-8").write(text)
print("MustFail1135x:", n, "mutations")
print("not covered:", missing)
