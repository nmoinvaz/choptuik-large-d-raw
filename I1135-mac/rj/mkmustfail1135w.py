"""Write review/MustFail1135w.lean: each theorem of DSS/Route3Interior.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/rj/mkmustfail1135w.py N_ERRORS
The points named in the docstrings are computed by scratch1135/rj/witnesses_rj.py (witnesses.log)."""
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


INTERIOR = [
    ("t_zero", "= 1", "= 2", "t₀ = 2 in place of 1: false for every w, since t₀ is the empty product 1."),
    ("t_prod_le_k", "t w l * t w (n - l) ≤ t w k * t w (n - k)", "t w k * t w (n - k) ≤ t w l * t w (n - l)",
     "the sides swapped: false at w = 0, k = 1, l = 2, n = 4 (t₁t₃ = 15/16 against t₂² = 9/16)."),
    ("lapse", "(2 + t w 1)", "(1 + t w 1)", "1 + t₁ in place of 2 + t₁: false at w = 0, n = 1 (1 against 3/4)."),
    ("t_le_ratio", "^ (k + 1)", "^ (k + 2)",
     "x^{k+2} in place of x^{k+1}: false at w = 0, j = 2, k = 0 (3/4 against 3/8)."),
    ("gam_pos", "0 < gam (t w 1)", "gam (t w 1) < 0",
     "the sides swapped: false for every w, since γ = 3(2 + t₁)/8 > 0."),
    ("iv_pos", "(hx1 : x ≤ 1 / 10)", "(hx1 : x ≤ 10)",
     "x ≤ 10 in place of x ≤ 1/10: false at x = 2, k = 1, where the product (1 + x/2)(1 − x/2) is 0 and Lean's 0⁻¹ "
     "is 0."),
    ("piece", "(L * B2)", "(L * B2) / 2",
     "a factor 1/2: false at w = 0, i = 1, l = 0, L = B₁ = B₂ = 1 (15/16 against 15/32)."),
    ("sumA", "^ 3 * PA", "^ 30 * PA", "x³⁰ in place of x³: false at w = 0, Ω = 0, j = 10 (13608 against 1.7e-23)."),
    ("piece'", "/ i * B2", "/ i * B2 / 4",
     "a factor 1/4: false at w = 0, i = 1, l = 0, B₁ = B₂ = 1 (15/16 against 15/64)."),
    ("sumB", "^ 3 * PB", "^ 30 * PB", "x³⁰ in place of x³: false at w = 0, j = 10 (6804 against 7.9e-24)."),
    ("sumC", "^ 3 * PC", "^ 30 * PC", "x³⁰ in place of x³: false at w = 0, j = 10 (2937 against 3.7e-24)."),
    ("norm_X_le", "^ deg i * t w l", "^ (deg i + 1) * t w l",
     "K^{deg i + 1} in place of K^{deg i}: false at p = 0, P = 1, ν = 1, N = 0, i = 0 (the background) and l = 0, "
     "where |X| = t₀ = 1 and K = 0."),
    ("norm_lapG_le", "/ m) / 3", "/ m) / 4",
     "1/4 in place of 1/3: false at w = 0, m = 2, u = v = t, k_u = k_v = 1 (1/16 against 15/256)."),
    ("norm_bI_le", "(hc : ‖c‖ ≤ cb)", "(hc : cb ≤ ‖c‖)",
     "the sides of hc swapped: false at w = 0, λ = ν = 0, j = 10, u = v = z = t, k_u = k_v = k_z = 1, c = 10⁶ and "
     "c̄ = 0 (4.06e9 against 3887)."),
    ("mem_trip", "deg τ.2.2 = 1", "deg τ.2.2 = 0",
     "degree 0 in place of 1: false at ν = μ = 3 and τ = (+1, −1, μ), a member of degree 1."),
    ("trip_minus", ", (2, 0, 0)}", "}", "(ν − 2, +1, +1) dropped: false for every ν, since it is a member."),
    ("trip_zero", ", (2, 1, 0)}", "}", "(ν, −1, +1) dropped: false for every ν, since it is a member."),
    ("trip_plus", "(2, 1, 1)}", "(1, 1, 1)}",
     "(−1, −1, −1), of degree 0, in place of (ν + 2, −1, −1): false for every ν."),
    ("card_trip_minus", "= 3", "= 4", "4 in place of 3: false for every ν, the set has three elements."),
    ("card_trip_zero", "= 6", "= 5", "5 in place of 6: false for every ν, the set has six elements."),
    ("card_trip_plus", "= 3", "= 2", "2 in place of 3: false for every ν, the set has three elements."),
    ("PA_le", "(hL : om * x ≤ L)", "(hL : L ≤ om * x)",
     "L ≤ Ωx in place of Ωx ≤ L: false at t₁ = t₂ = t₃ = 1, x = 1/10, Ω = 1, L = 0, where the right side minus PA is "
     "(L − Ωx)Q = −0.2557."),
    ("arith", "(hnu : 3 ≤ nu)", "(hnu : 1 ≤ nu)",
     "ν ≥ 1 in place of ν ≥ 3: false at ν = 1, ω = 0, j = 10 (0.001012 against 0.000337, `control_nu_one`)."),
    ("rint_le", "‖rho w mu nu l‖ ≤ P)", "‖rho w mu nu l‖ ≤ P + 1)",
     "P + 1 in place of P in hP: false at ω = 1, ν = μ = 3, j = 10, p = 1 and P = 0, where ρ = 1, the bound is 0 "
     "and |r_j| = 6.44e-4."),
    ("rint_minus", "CrTot 3 2", "CrTot 0 2",
     "CrTot 0 in place of CrTot 3: false at ν = 3, j = 10, p = 1, where the bound is 0 and |r_j| = 2.15e-6."),
    ("rint_zero", "CrTot 6 2", "CrTot 0 2",
     "CrTot 0 in place of CrTot 6: false at ν = 3, j = 10, p = 1, where the bound is 0 and |r_j| = 2.06e-3."),
    ("rint_plus", "CrTot 3 2", "CrTot 0 2",
     "CrTot 0 in place of CrTot 3: false at ν = 3, j = 10, p = 1, where the bound is 0 and |r_j| = 0.540."),
    ("tail_minus'", "≤ 284492 / 10000", "≤ 284492 / 100000",
     "0.284492 in place of 2.84492: false at ν = 3, j = 10, p = 1 with C₀ = 0.56383 ν/j² in the phase of r_j, "
     "ρ₀ = 1 and C₁ = ρ₁ = 0, where the norm is at least 0.56383 ν/j²."),
    ("tail_zero'", "≤ 568735 / 10000", "≤ 568735 / 1000000",
     "0.568735 in place of 56.8735: false at ν = 3, j = 10, p = 1 with C₀ = 1.1028 ν/j² in the phase of r_j, "
     "ρ₀ = 1 and the other C_i, ρ_i 0, where the norm is at least 1.1028 ν/j²."),
    ("tail_plus'", "≤ 4766110 *", "≤ 1 *",
     "1 in place of 4766110: false at ν = 3, j = 10, p = 1 with C₀ = 1.1776 ν/j² in the phase of r_j, ρ₀ = 1 and "
     "C₁ = ρ₁ = 0, where the norm is at least 1.1776 ν/j²."),
]
SECTIONS = [
    ("DSS/Route3Interior.lean", "DSS.Route3Interior", "Complex Finset DSS.Route3",
     'open DSS.DarbouxSigmaB (gam PA PB PC)\n\nlocal notation "iv" => DSS.Route3.invk\n', INTERIOR),
]
copied = set()
for path, *_ in SECTIONS:
    copied |= set(open(path, encoding="utf-8").read().split("\n"))
missing = []
n = sum(len(s[4]) for s in SECTIONS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Route3Interior.lean` "
                     "(route 3's interior r_j, notes/P6_route3.md §10.1, B3 and B5: the triples, the bound "
                     "|r_j| ≤ CrTot ν P |p|/j² and the hypothesis `hr` of the tail bounds; the controls are not "
                     "copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135w.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135w.py`, which copies each true theorem and
changes only its statement.
-/
""" % (para, int(sys.argv[1]))]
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
open("review/MustFail1135w.lean", "w", encoding="utf-8").write(text)
print("MustFail1135w:", n, "mutations")
print("not covered:", missing)
