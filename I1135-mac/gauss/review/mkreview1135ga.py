"""Write the #1135 review files of row 5's remainder (FORMAL.md row 5): review/MustFail1135ga.lean, each theorem of
DSS/Proposition2Gauss.lean copied with one change to its statement under its own proof script, and
review/Axioms1135ga.lean (`#print axioms` for every theorem of the module). Blocks are found by position, with the
qualified name from the namespace stack, and the file keeps the module's namespace, open, section and variable lines.
Run from lean/:
    python3 scratch1135/gauss/review/mkreview1135ga.py [--dev] [ga=E]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/gauss/review/dev_*.lean
with `import DSS.Proposition2Gauss` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
MODS = ["Proposition2Gauss"]
G = "DSS.Proposition2."
MP = "`check_gauss_mp.py --part=points`"

MUTS = {
    G + "idz_mul": ("= m * iteratedDeriv (m - 1) u 0", "= (m + 1) * iteratedDeriv (m - 1) u 0",
                    "m + 1 in place of m: false at m = 0, u = 1, where z u(z) is 0 at 0, 0 against 1."),
    G + "two_desc": ("then 2 else 0", "then 1 else 0", "1 in place of 2: false at i = 2, where 2!/0! · 0⁰ = 2."),
    G + "sqz_mul": ("= m * (m - 1) * iteratedDeriv", "= m * m * iteratedDeriv",
                    "m² in place of m(m − 1): false at m = 1, u = 1, where z² has derivative 0 at 0, 0 against 1."),
    G + "gauss_unique": ("(hc : ∀ m : ℕ, (m : ℂ) ≠ -c)", "(hc : ∀ m : ℕ, (m + 1 : ℂ) ≠ -c)",
                         "c = 0 allowed: false at a = b = 1, c = 0, h(z) = z/(1 − z)², which solves Gauss's equation "
                         "with h(0) = 0 and h(1/2) = 2 (%s)." % MP),
    G + "one_sub_slit": ("1 - w ∈ slitPlane", "w - 1 ∈ slitPlane", "w − 1 in place of 1 − w: false at w = 0, −1."),
    G + "one_sub_ne'": ("1 - w ≠ 0", "w ≠ 0", "w in place of 1 − w: false at w = 0."),
    G + "hasDerivAt_pw": ("(-s * (1 - w) ^ (s - 1))", "(s * (1 - w) ^ (s - 1))",
                          "without the sign: false at s = 1, w = 0, where 1 − x has derivative −1."),
    G + "hasDerivAt_eg": ("(eg1 a b c z) z", "(-eg1 a b c z) z",
                          "−eg1 in place of eg1: false at a = b = 1, c = 3, z = 0, where eg1 = −1 + 4/3 = 1/3 (%s)."
                          % MP),
    G + "hasDerivAt_eg1": ("(eg2 a b c z) z", "(eg2 a b c z + 1) z",
                           "+ 1 on the derivative: false at every point, derivatives are unique."),
    G + "gauss_eg": ("(eg2 a b c z) = 0", "(eg2 a b c z) = 1",
                     "1 in place of 0: false at every point of the disc, where the true statement makes the left side "
                     "0."),
    G + "euler": ("(1 - z) ^ (c - a - b) * ₂F₁ (c - a) (c - b) c z", "(1 - z) ^ (a + b - c) * ₂F₁ (c - a) (c - b) c z",
                  "exponent a + b − c: false by `euler_control`, at a = b = 1, c = 3."),
    G + "euler'": ("(1 - z) ^ (a + b - c) * ₂F₁ a b c z", "(1 - z) ^ (c - a - b) * ₂F₁ a b c z",
                   "exponent c − a − b: false at a = b = 1, c = 3, where the derivatives at 0 are (c − a)(c − b)/c = "
                   "4/3 and −1 + ab/c = −2/3."),
    G + "connection_full": ("Gamma (c - a - b) / (Gamma (c - a)", "Gamma (a + b - c) / (Gamma (c - a)",
                            "Γ(σ) in place of Γ(−σ): false by `connection_full_control`, at a = b = 1/2, c = 3/2."),
    G + "T_succ_seq": ("/ ((k : ℂ) + 1)", "/ (k : ℂ)",
                       "1/k in place of 1/(k + 1): false at a = b = c = 1, k = 1, where T_2 = 1, 1 against 2."),
    G + "summable_T_one": ("(hσ : 0 < (c - a - b).re)", "(hσ : 0 ≤ (c - a - b).re)",
                           "Re(c − a − b) = 0 allowed: false at a = b = 1, c = 2, where T_k = 1/(k + 1)."),
    G + "gauss_sum": ("Gamma (c - a - b) / (Gamma (c - a)", "Gamma (a + b - c) / (Gamma (c - a)",
                      "Γ(a + b − c) in place of Γ(c − a − b): false at a = b = 1/2, c = 3/2, where the sum is "
                      "Γ(3/2)Γ(1/2) = π/2 and the changed value Γ(3/2)Γ(−1/2) = −π (%s)." % MP),
    G + "eventually_not_pole": ("y ≠ -(m : ℂ)", "y ≠ (m : ℂ)",
                                "m in place of −m: false at x = 1, where y = 1 = m for m = 1 in every neighbourhood."),
    G + "norm_le_cs": ("‖c + j‖ ≤ ‖cs c ε + j‖", "‖c + j‖ < ‖cs c ε + j‖", "< in place of ≤: false at ε = 0."),
    G + "poch_norm_le_cs": ("‖ ≤ ‖", "‖ < ‖", "< in place of ≤: false at k = 0, where both sides are 1."),
    G + "nd_cs": ("(k : ℂ) ≠ -cs c ε", "(k : ℂ) ≠ cs c ε", "cs in place of −cs: false at c = 1, ε = 0, k = 1."),
    G + "norm_T_cs": ("‖T a b (cs c ε) k‖ ≤ ‖T a b c k‖", "‖T a b (cs c ε) k‖ < ‖T a b c k‖",
                      "< in place of ≤: false at k = 0, where both terms are 1."),
    G + "gauss_sum_int": ("Gamma (c - a - b) / (Gamma (c - a)", "Gamma (c - a - b + 1) / (Gamma (c - a)",
                          "Γ(c − a − b + 1) in place of Γ(c − a − b): false at a = b = 1, c = 4, n = 1, where the sum "
                          "is Σ 6/((k + 1)(k + 2)(k + 3)) = 3/2 and the changed value 3!·2!/(2!·2!) = 3 (%s)." % MP),
    G + "gauss_sum'": ("/ (Gamma (c - a) * Gamma (c - b))", "/ (Gamma a * Gamma b)",
                       "Γ(a)Γ(b) in place of Γ(c − a)Γ(c − b): false by `gauss_sum_control`, at a = 1, b = 2, c = 4."),
    G + "first_coeff_eq": ("(𝓝 1))", "(𝓝 0))",
                           "g → 0 in place of g → 1: false at f = g = s = 0, A = 0, A' = 1."),
}
CTL = {G + "euler_control", G + "connection_full_control", G + "gauss_sum_control"}
OMIT = {}
FILES = [  # suffix, modules, path, what
    ("ga", ["Proposition2Gauss"], "`DSS/Proposition2Gauss.lean`",
     "Euler's transformation, the first coefficient of the connection formula and Gauss's sum"),
]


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
    return "%s%s\n%s\n" % (OMIT.get(q, ""), textwrap.fill("/-- %s -/" % doc, 120), wrap(b))


def main():
    parsed = {m: parse(m) for m in MODS}
    allq = [t[4] for m in MODS for t in parsed[m][1]]
    assert len(allq) == len(set(allq)), "duplicate qualified names"
    assert set(MUTS) <= set(allq), set(MUTS) - set(allq)
    assert set(CTL) <= set(allq) and not set(MUTS) & CTL
    for q in OMIT:
        src, thms, _ = parsed[q.split(".")[1]]
        s = next(t[0] for t in thms if t[4] == q)
        assert OMIT[q] + "/--" in src[max(0, s - 400):s], q
    done = []
    for suf, mods, path, what in FILES:
        pieces = []
        n = 0
        for m in mods:
            src, thms, skel = parsed[m]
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
        para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in %s (%s; "
                             "FORMAL.md row 5). This file must NOT compile. From `lean/`:" % (n, path, what), 120)
        head = ["import DSS.Proposition2Gauss" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135ga.py`, which copies each true theorem and changes only its statement; "
                              "the controls are not copied.", 120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        out = ("scratch1135/gauss/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations" % (suf, n))
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.Proposition2Gauss" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of row 5's remainder (FORMAL.md row 5) and their "
                          "controls: every theorem of `DSS/Proposition2Gauss.lean`. Run from `lean/` after "
                          "`lake build`:", 120), "",
            "    lake env lean review/Axioms1135ga.lean", "-/", ""]
    out = "scratch1135/gauss/review/dev_Axioms1135ga.lean" if DEV else "review/Axioms1135ga.lean"
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135ga:", len(allq), "theorems;", sum(q.endswith("_control") for q in allq), "controls")


if __name__ == "__main__":
    main()
