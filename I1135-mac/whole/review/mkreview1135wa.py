"""Write the #1135 review files of row 21's last two links (FORMAL.md row 21): review/MustFail1135wa.lean
(Route3Linear) and wb (Route3Whole), each theorem copied with one change to its statement under its own proof script,
and review/Axioms1135wa.lean (`#print axioms` for every theorem of the two modules). Blocks are found by position, with
the qualified name from the namespace stack, and the files keep each module's namespace, open, section and variable
lines. Run from lean/:
    python3 scratch1135/whole/review/mkreview1135wa.py [--dev] [wa=E wb=E]
E is the error count a run of the file gave (written into its header); --dev writes scratch1135/whole/review/dev_*.lean
with `import DSS.Route3Whole` in place of `import DSS`, line for line the same."""
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvlib import parse, split  # noqa: E402

DEV = "--dev" in sys.argv
NERR = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
MODS = ["Route3Linear", "Route3Whole"]
L = "DSS.Route3Linear."
W = "DSS.Route3Whole."
ARB = "`check_whole_arb.py`"
EMPTY = "false on the empty input type ι = Fin 0, where both sides' sums are empty and the left side is 0"
OKF = "false at ι = Fin 1 with ok = false, where F² = 0 and the left side is 0"

MUTS = {
    # Route3Linear: scaling d_r by p^{g_r} scales every term of the model by p when ok n → n = 1.
    L + "lapG_mul": ("= a * b * lapG u v m", "= a * lapG u v m",
                     "without b: false at a = 1, b = 2, u = v = 1, m = 1, where lapG 1 1 1 = 1/8, 2/8 against 1/8."),
    L + "Xf_mul": ("fun l => c * Xf d w lam l", "fun l => c + Xf d w lam l",
                   "c + X in place of cX: false at c = 1, d = 0, where Xf 0 = 0, 0 against 1."),
    L + "pow3": ("* p ^ M.g c = p", "* p ^ M.g c = p ^ 2",
                 "p² in place of p: false at p = 2 with degrees (1, 0, 0) and ok n = (n = 1), 2 against 4."),
    L + "Ss_scale": ("= p * Ss M w nu j", "= p * Ss M w nu j + 1",
                     "+ 1 on the right: false at j = 0 for every M, where Ss_0 is an empty sum, 0 against 1."),
    L + "Sd_scale": ("= p * Sd M w nu j", "= p * Sd M w nu j + 1", "+ 1 on the right: %s, 0 against 1." % EMPTY),
    L + "d3_scale": ("= p * d3 M w nu j", "= p * d3 M w nu j + 1",
                     "+ 1 on the right: false at j = 0 for every M, where d̃_0 = 0, 0 against 1."),
    L + "F2_scale": ("= p * (M.F2 nu r * M.d r)", "= p * (M.F2 nu r * M.d r) + 1",
                     "+ 1 on the right: %s, 0 against 1." % OKF),
    L + "E_scale": ("= p * (E M w nu r * Xf (M.d r) w (M.lam r) j)", "= p * (E M w nu r * Xf (M.d r) w (M.lam r) j) + 1",
                    "+ 1 on the right: %s, so E = 0, 0 against 1." % OKF),
    L + "dpsi_scale": ("= p * dpsi M w nu j", "= p * dpsi M w nu j + 1", "+ 1 on the right: %s, 0 against 1." % EMPTY),
    L + "R_scale": ("= p * R M w nu j", "= p * R M w nu j + 1",
                    "+ 1 on the right: %s (d̃ = 0 there), 0 against 1." % EMPTY),
    L + "dR_scale": ("= p * dR M w nu j", "= p * dR M w nu j + 1",
                     "+ 1 on the right: %s (d̃ = 0 there), 0 against 1." % EMPTY),
    L + "M3_scale": ("scale (M3 mu 1) p", "scale (M3 mu 1) (2 * p)",
                     "2p in place of p: false at p = 1, where the third amplitude is 1 on the left and 2 on the right."),
    L + "ok_M3": (": n = 1", ": n = 2", "n = 2 in place of n = 1: false at n = 1, where ok 1 = true."),
    L + "dR_M3": ("= p * dR (M3 mu 1) w nu j", "= p * dR (M3 mu 1) w nu j + 1",
                  "+ 1 on the right: false at p = 1 for every μ, w, ν, j, x against x + 1."),
    L + "norm_dR_M3": ("= ‖p‖ * ‖dR (M3 mu 1) w nu j‖", "= ‖p‖ * ‖dR (M3 mu 1) w nu j‖ + 1",
                       "+ 1 on the right: false at p = 1 for every μ, w, ν, j, x against x + 1."),
    L + "dR_cube": ("c ^ 3 / 8", "c ^ 3 / 4", "c³/4 in place of c³/8: false at c = 1."),
    # Route3Whole: the tails for every complex p, the join and the whole sums.
    W + "join": ("C * nu / ((j0 : ℝ) - 1)", "C * nu / (j0 : ℝ)",
                 "1/j₀ in place of 1/(j₀ − 1): false at f j = 1/j² for j ≥ 2 (f 0 = f 1 = 0), C = ν = 1, j₀ = 2, "
                 "where the tail is π²/6 − 1 = 0.6449 > 1/2."),
    W + "Mh_minus": ("((nu : ℝ) - 2)", "((nu : ℝ) + 2)", "ν + 2 in place of ν − 2: false at every ν, the labels differ."),
    W + "Mh_zero": ("M3 (nu : ℝ) 1", "M3 ((nu : ℝ) + 1) 1", "ν + 1 in place of ν: false at every ν, the labels differ."),
    W + "Mh_plus": ("((nu : ℝ) + 2)", "((nu : ℝ) - 2)", "ν − 2 in place of ν + 2: false at every ν, the labels differ."),
    W + "tail_of": ("≤ C * ‖p‖ * nu", "≤ C * nu",
                    "without ‖p‖: false at μ = 1, ν = 3, j = 1, C = |ΔR_1|/3 (h1 at equality), p = 2, where "
                    "|ΔR_1| = 0.0105323 (%s), 0.0210646 against 0.0105323." % ARB),
    W + "tail_minus": ("(hj : max (2 * nu) 10 ≤ j)", "(hj : 0 ≤ j)",
                       "every j ≥ 0: false at ν = 3, j = 0, p = 1, where the right side is C·3/0 = 0 and "
                       "|ΔR_0| = 0.0857722 (%s)." % ARB),
    W + "tail_zero": ("(hj : max (2 * nu) 10 ≤ j)", "(hj : 0 ≤ j)",
                      "every j ≥ 0: false at ν = 3, j = 0, p = 1, where the right side is C·3/0 = 0 and "
                      "|ΔR_0| = 0.171544 (%s)." % ARB),
    W + "tail_plus": ("(hj : max (2 * nu) 10 ≤ j)", "(hj : 0 ≤ j)",
                      "every j ≥ 0: false at ν = 3, j = 0, p = 1, where the right side is C·3/0 = 0 and "
                      "|ΔR_0| = 0.0857722 (%s)." % ARB),
    W + "head_eq": ("= ‖p‖ * Hmu sh nu", "= ‖p‖ ^ 2 * Hmu sh nu",
                    "‖p‖² in place of ‖p‖: false at sh = −2, ν = 3, μ = 1 (`Mh_minus`), p = 2, where H > 1/10 "
                    "(`control_head_tenth`), 2H against 4H."),
    W + "whole_of": ("Λw * ‖p‖ * Real.exp", "Λw * Real.exp",
                     "without ‖p‖: false with `whole_minus`'s arguments at ν = 3, p = 1000, by `control_whole_p`."),
    W + "head_minus": ("11013 / 1000000 * ‖p‖", "11013 / 10000000 * ‖p‖",
                       "a tenth: false at ν = 3, p = 1, 0.0011013 e^2.208 < 1/10 < H (`control_head_tenth`)."),
    W + "head_zero": ("58818 / 1000000 * ‖p‖", "58818 / 10000000 * ‖p‖",
                      "a tenth: false at ν = 3, p = 1, where H = 0.535097 (%s) and 0.0058818 e^2.208 = 0.0535097."
                      % ARB),
    W + "head_plus": ("33073 / 10000 * ‖p‖", "33073 / 100000 * ‖p‖",
                      "a tenth: false at ν = 3, p = 1, where H = 30.0880 (%s) and 0.33073 e^2.208 = 3.00882." % ARB),
    W + "whole_minus": ("10534 / 10000 * ‖p‖", "10534 / 1000000 * ‖p‖",
                        "a hundredth: false at ν = 3, p = 1, where the sum is at least H > 1/10 "
                        "(`control_head_tenth`) and 0.010534 e^2.208 = 0.0958."),
    W + "whole_zero": ("21427 / 10000 * ‖p‖", "21427 / 1000000 * ‖p‖",
                       "a hundredth: false at ν = 3, p = 1, where the sum is at least H = 0.535097 (%s) and "
                       "0.021427 e^2.208 = 0.1949." % ARB),
    W + "whole_plus": ("174640 * ‖p‖", "174640 / 100000 * ‖p‖",
                       "10⁻⁵ of Λw: false at ν = 3, p = 1, where the sum is at least H = 30.0880 (%s) and "
                       "1.7464 e^2.208 = 15.888." % ARB),
    W + "exp_3_lt": ("< 27", "< 9", "9 in place of 27: false, e^2.208 = 9.0975."),
}
CTL = {L + "control_scale_filter", W + "control_whole_p", W + "control_head_p"}
OMIT = {L + "pow3": "omit [Fintype ι] in\n"}
FILES = [  # suffix, modules, path, what
    ("wa", ["Route3Linear"], "`DSS/Route3Linear.lean`", "the linearity of the model's ΔR_j in the amplitude p"),
    ("wb", ["Route3Whole"], "`DSS/Route3Whole.lean`", "the tails for every complex p, the join and the whole sums"),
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
                             "FORMAL.md row 21). This file must NOT compile. From `lean/`:" % (n, path, what), 120)
        head = ["import DSS.Route3Whole" if DEV else "import DSS", "", "/-!", para, "",
                "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors (a script can fail at "
                "several steps)" % (suf, nerr), "",
                textwrap.fill("It shows that those proof scripts do not close a false goal. Each mutated statement is "
                              "false at the point its docstring names. Made by the scratch script "
                              "`mkreview1135wa.py`, which copies each true theorem and changes only its statement; "
                              "the controls are not copied.", 120), "-/", ""]
        text = "\n".join(head) + "\n" + "\n".join(pieces)
        text = re.sub(r"\n{3,}", "\n\n", text)
        long = [l for l in text.split("\n") if len(l) > 120]
        assert not long, long
        out = ("scratch1135/whole/review/dev_MustFail1135%s.lean" if DEV else "review/MustFail1135%s.lean") % suf
        open(out, "w", encoding="utf-8").write(text)
        print("MustFail1135%s: %d mutations" % (suf, n))
    assert len(done) == len(set(done)) == len(MUTS), (len(done), len(MUTS))
    head = ["import DSS.Route3Whole" if DEV else "import DSS", "", "/-!",
            textwrap.fill("Axioms of the #1135 theorems of row 21's last two links (FORMAL.md row 21) and their "
                          "controls: every theorem of `DSS/Route3Linear.lean` and `DSS/Route3Whole.lean`. Run from "
                          "`lean/` after `lake build`:", 120), "",
            "    lake env lean review/Axioms1135wa.lean", "-/", ""]
    out = "scratch1135/whole/review/dev_Axioms1135wa.lean" if DEV else "review/Axioms1135wa.lean"
    open(out, "w", encoding="utf-8").write("\n".join(head) + "\n" + "".join("#print axioms %s\n" % q for q in allq))
    print("Axioms1135wa:", len(allq), "theorems;", sum(".control_" in q for q in allq), "controls")


if __name__ == "__main__":
    main()
