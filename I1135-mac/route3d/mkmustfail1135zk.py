"""Write review/MustFail1135zk.lean .. zo.lean and review/Axioms1135zk.lean for the six families of route 3's hC
(Route3SupG, Route3SupMinus, Route3SupZero, Route3SupPlus, Route3SupCtl; #1135). Each break copies a true theorem's
proof script and changes only its statement (one replacement, asserted to occur once in the statement). Run from lean/:
python3 scratch1135/route3d/mkmustfail1135zk.py [ERRS.json]   (ERRS: {"zk": n, ...}, the error counts for the headers)"""
import json
import re
import sys

ERRS = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
MODS = ["G", "Minus", "Zero", "Plus", "Ctl"]
SRC = {m: open("DSS/Route3Sup%s.lean" % m, encoding="utf-8").read() for m in MODS}
W = "(38221 / 10000) (38222 / 10000)"
P4 = "(check_d.py, part 4)"
P3 = "(check_d.py, part 3)"


def blocks(m):
    """{theorem name: its text}, in file order, and the file's `open` lines"""
    L = SRC[m].split("\n")
    out = {}
    stop = ("theorem ", "/--", "def ", "end", "noncomputable", "/-!", "namespace", "open")
    for i, l in enumerate(L):
        if l.startswith("theorem "):
            j = i + 1
            while j < len(L) and L[j] != "" and not L[j].startswith(stop):
                j += 1
            out[re.match(r"theorem (\S+)", l).group(1)] = "\n".join(L[i:j])
    return out, [l for l in L if l.startswith("open ")]


B = {m: blocks(m) for m in MODS}

# family: (group, Fam name, n, failing row of the (n-4)-grid, c0, d, S, S', control (ν, j), F2 text, negated F2 text)
FAM = {
    "m2": ("Minus", "famM2", 28, 23, 16, 1, "56383 / 100000", "47 / 100", (1000, 10 ** 6), "-1 / 4", "1 / 4"),
    "m0": ("Minus", "famM0", 12, 0, 4, 2, "92291 / 100000", "9 / 10", (1000, 10 ** 6), "-(I * p) / 2", "I * p / 2"),
    "z1": ("Zero", "famZ1", 32, 28, 4, 2, "10454 / 10000", "101 / 100", (3, 10 ** 6), "-(I * p) / 2", "I * p / 2"),
    "z0": ("Zero", "famZ0", 20, 14, 4, 2, "95300 / 100000", "91 / 100", (3, 10 ** 6), "I * p / 2", "-(I * p) / 2"),
    "p2": ("Plus", "famP2", 16, 12, 16, 1, "11776 / 10000", "104 / 100", (3, 10 ** 6), "-1 / 4", "1 / 4"),
    "p1": ("Plus", "famP1", 60, 56, 4, 2, "26324 / 10000", "257 / 100", (3, 10 ** 6), "I * p / 2", "-(I * p) / 2"),
}
GRPS = {"Minus": ["m2", "m0"], "Zero": ["z1", "z0"], "Plus": ["p2", "p1"]}
# group: (theorem, old, new, point)
HC = {
    "Minus": ("hC_minus_all", "![56383 / 100000, 92291 / 100000]", "![56383 / 100000, 9 / 10]",
              "i = 1 (the family m0), ν = 1000, j = 10⁶, p = 1"),
    "Zero": ("hC_zero_all", "![11028 / 10000, 10454 / 10000, 95300 / 100000]",
             "![11028 / 10000, 101 / 100, 95300 / 100000]", "i = 1 (the family z1), ν = 3, j = 10⁶, p = 1"),
    "Plus": ("hC_plus_all", "![11776 / 10000, 26324 / 10000]", "![11776 / 10000, 257 / 100]",
             "i = 1 (the family p1), ν = 3, j = 10⁶, p = 1"),
}
TS = {"Minus": "tail_split_minus_WC", "Zero": "tail_split_zero_WC", "Plus": "tail_split_plus_WC"}


def rows_of(f):
    grp, F, n = FAM[f][:3]
    return ["%s_row%d" % (F, a) for a in range(n + 1)]


def fam_breaks(f):
    """[(theorem, old, new, docstring)] for the family f's theorems other than its rows"""
    grp, F, n, row, c0, d, S, Sp, (nu, j), f2, f2n = FAM[f]
    X = f
    PR, PI = "PR" + X, "PI" + X
    return [
        ("%s_cover" % F, "%s.cover %d " % (F, n), "%s.cover %d " % (F, n - 4),
         "%d × %d boxes in place of %d × %d: false, the row %d of that grid fails `Fam.ok` %s."
         % (n - 3, n - 3, n + 1, n + 1, row, P3)),
        ("F2_%s" % X, "= %s :=" % f2, "= %s :=" % f2n, "the sign of F₂ flipped: false at p = 1 %s." % P4),
        ("Cg_%s" % X, "1 1 (%s)" % f2, "1 1 (%s)" % f2n,
         "the single term's F₂ negated: false at w = ω, ν = 3, J = 10, p = 1 %s." % P4),
        ("Cg_mul_%s" % X, "+ I * %s (j : ℂ) nu w" % PI, "- I * %s (j : ℂ) nu w" % PI,
         "P_R − iP_I in place of P_R + iP_I: false at w = ω, ν = 3, j = 10, p = 1 %s." % P4),
        ("%s_cast" % PR, "= ((%s j nu w : ℝ) : ℂ)" % PR, "= ((%s j nu w : ℝ) : ℂ)" % PI,
         "P_I on the right: false at j = 3, ν = 1, w = 0, where P_I = 0 ≠ P_R %s." % P4),
        ("%s_cast" % PI, "= ((%s j nu w : ℝ) : ℂ)" % PI, "= ((%s j nu w : ℝ) : ℂ)" % PR,
         "P_R on the right: false at j = 3, ν = 1, w = 0, where P_I = 0 ≠ P_R %s." % P4),
        ("%s_scale" % PR, "%s j nu w = j ^ 3 *" % PR, "%s j nu w = j ^ 4 *" % PR,
         "j⁴ in place of j³: false at ν = 2, j = 3, w = 0 %s." % P4),
        ("%s_scale" % PI, "%s j nu w = j ^ 3 *" % PI, "%s j nu w = j ^ 4 *" % PI,
         "j⁴ in place of j³: false at ν = 2, j = 3, w = 1 %s." % P4),
        ("prod_scale_%s" % X, "= j ^ 10 *", "= j ^ 9 *", "j⁹ in place of j¹⁰: false at w = 0, ν = 1, j = 3 %s." % P4),
        ("evP_pos_%s" % X, "(hj : 2 < j)", "(hj : 0 < j)",
         "0 < j in place of 2 < j: false at ν = j = 1, w = 0, where the factor (2j − 2)² + (λw)² vanishes %s." % P4),
        ("norm_C_sq_%s" % X, "(%d * j ^ 4 * evP" % c0, "(%d * j ^ 3 * evP" % c0,
         "j³ in place of j⁴: false at w = ω, ν = 3, j = 10, p = 1 %s." % P4),
        ("C_%s_le" % X, "≤ %s * |p|" % S, "≤ %s * |p|" % Sp,
         "S′ = %s in place of S: false at ν = %d, j = %d, p = 1, the point of `control_S_%s` %s."
         % (Sp, nu, j, X, P4)),
    ]


def grp_breaks(g):
    t, old, new, pt = HC[g]
    return [(t, old, new, "S′ at one index: false at %s %s." % (pt, P4)),
            (TS[g], "* |p| * nu /", "* p * nu /",
             "p in place of |p|: false at ν = 3, j = 10, p = −1, where the right side is negative %s." % P4)]


G_BREAKS = [
    ("cover_of_rows", "∀ a < n + 1,", "∀ a < n,",
     "the rows a < n only: false at `famZ1` with n = 28 and ω ∈ [3.8221, 3.8222], whose rows 0..27 pass and row 28 "
     "fails %s." % P3),
    ("near_mul", "(dp * dq * dr) (T1 w lq + T1 w lp)", "(2 * (dp * dq * dr)) (T1 w lq + T1 w lp)",
     "twice the product d_p d_q d_r: false at w = 0, ν = 1, λ_p = λ_q = λ_r = 0, d = 1, j = 3, where NP ≠ 0 %s." % P4),
    ("far_mul", "-(dp * dq * dr) / 8 *", "-(dp * dq * dr) / 4 *",
     "/4 in place of /8: false at w = 0, ν = 1, λ_r = 0, d = 1, j = 3 %s." % P4),
    ("single_mul", "F2 * dr / 2 *", "F2 * dr / 4 *",
     "/4 in place of /2: false at w = 1, ν = 1, λ_r = 0, F₂ = d_r = 1, j = 3 %s." % P4),
    ("sq_norm_Pr", "PF w nu lr j / 1024", "PF w nu lr j / 512",
     "/512 in place of /1024: false at w = 0, ν = λ = 0, j = 3, where PF > 0 %s." % P4),
    ("PF_pos", "(hj : 2 < j)", "(hj : 0 < j)", "0 < j in place of 2 < j: false at j = 1, w = 0 %s." % P4),
    ("norm_id", "K0 ^ 2 * (‖C‖", "K0 * (‖C‖",
     "K₀ in place of K₀²: false at K₀ = 2, C = Q = 1, p = 2, P_R = 1, P_I = 0 %s." % P4),
    ("bound_of", "‖C‖ ≤ S * |p| * nu ^ d", "‖C‖ ≤ S * p * nu ^ d",
     "S·p in place of S|p|: false at C = 0, p = −1, ν = j = c₀ = S = E = 1, N = 0, d = 1 %s." % P4),
]
CTL_BREAKS = [("cover_false_of_row", "f.cover n w0 w1 = false", "f.cover n w0 w1 = true",
               "`true` in the conclusion: false at `famP2`, n = 12, a = 12, whose row 12 fails %s." % P3)]
for f in FAM:
    CTL_BREAKS.append(("box_%s_bad" % f, "bad box_%s = true" % f, "bad box_%s = false" % f,
                       "`false` in place of `true`: false, the point box is bad with S′ = %s %s." % (FAM[f][7], P3)))


def row_breaks(f):
    return [(r, "= true :=", "= false :=", "`false` in place of `true`: false, the row passes %s." % P3)
            for r in rows_of(f)]


def wrong(m, name, old, new, doc):
    txt = B[m][0][name]
    k = txt.index(" :=")
    st, pf = txt[:k + 3], txt[k + 3:]
    assert st.count(old) == 1, (m, name, old, st.count(old))
    st = st.replace(old, new).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    assert "theorem wrong_%s " % name in st, name
    out = "/-- %s -/\n" % doc
    lines = [l for l in (st + pf).split("\n")]
    return out + "\n".join(lines)


def doc_wrap(s, width=120):
    """re-wrap a `/-- ... -/` docstring line that is too long"""
    out = []
    for l in s.split("\n"):
        if len(l) <= width or not l.startswith("/-- "):
            out.append(l)
            continue
        words, cur = l.split(" "), ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > width:
                out.append(cur)
                cur = w
            else:
                cur = cur + " " + w if cur else w
        out.append(cur)
    return "\n".join(out)


def section(m, items, ncs=True):
    ns = "DSS.Route3Sup%s" % m
    body = ["namespace %s" % ns, ""] + B[m][1] + [""] + (["noncomputable section", ""] if ncs else [])
    for name, old, new, doc in items:
        body += [doc_wrap(wrong(m, name, old, new, doc)), ""]
    body += (["end", ""] if ncs else []) + ["end %s" % ns, ""]
    return body


def wrap(t, width=120):
    out, cur = [], ""
    for w in t.split(" "):
        if cur and len(cur) + 1 + len(w) > width:
            out.append(cur)
            cur = w
        else:
            cur = cur + " " + w if cur else w
    return out + [cur]


def header(suf, nb, what, src, extra=""):
    e = ERRS.get(suf, "?")
    para = ("#1135: %d mutated statements under the proof scripts of the true ones in %s (%s, FORMAL.md row 21; the "
            "controls are not copied). This file must NOT compile. From `lean/`:" % (nb, src, what))
    return ["import DSS", "", "/-!"] + wrap(para) + ["",
            "    lake env lean review/MustFail1135%s.lean      -- exit 1, with %s errors%s" % (
                suf, e, " (a script can fail at several steps)" if extra == "" else ""), "",
            "It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point "
            "its",
            "docstring names. Made by the scratch script `mkmustfail1135zk.py`, which copies each true theorem and "
            "changes only",
            "its statement.%s" % extra, "-/", ""]


FILES = {}
fb = {f: fam_breaks(f) for f in FAM}
zk = section("G", G_BREAKS) + section("Ctl", CTL_BREAKS, ncs=False) + section(
    "Minus", fb["m2"] + fb["m0"] + grp_breaks("Minus"))
nzk = len(G_BREAKS) + len(CTL_BREAKS) + 26
FILES["zk"] = header("zk", nzk, "route 3's hC, §10.2's sups for μ = ν − 2 and their lemmas",
                     "`DSS/Route3SupG.lean`, `DSS/Route3SupCtl.lean` and `DSS/Route3SupMinus.lean` other than its rows"
                     ) + zk
zl = section("Zero", fb["z1"] + fb["z0"] + grp_breaks("Zero")) + section("Plus", fb["p2"] + fb["p1"] + grp_breaks("Plus"))
FILES["zl"] = header("zl", 52, "route 3's hC, §10.2's sups for μ = ν and μ = ν + 2",
                     "`DSS/Route3SupZero.lean` and `DSS/Route3SupPlus.lean` other than their rows") + zl
for suf, g in (("zm", "Minus"), ("zn", "Zero"), ("zo", "Plus")):
    items = [b for f in GRPS[g] for b in row_breaks(f)]
    FILES[suf] = header(suf, len(items), "the rows of route 3's hC covers for the group %s" % g,
                        "the rows of `DSS/Route3Sup%s.lean`" % g,
                        " Each row's `decide +kernel` evaluates the row in full and finds it true.") + section(
        g, items, ncs=False)
for suf, lines in FILES.items():
    s = "\n".join(lines).rstrip("\n") + "\n"
    long = [l for l in s.split("\n") if len(l) > 120]
    open("review/MustFail1135%s.lean" % suf, "w", encoding="utf-8").write(s)
    print(suf, s.count("theorem wrong_"), "breaks; long lines:", len(long), long[:3])

# every theorem of the five modules, including the controls
names = ["DSS.Route3Sup%s.%s" % (m, t) for m in MODS for t in B[m][0]]
ax = ["import DSS", "", "/-!",
      "Axioms of the #1135 theorems for route 3's hC, §10.2's six remaining sups (FORMAL.md row 21), and their controls:",
      "every theorem of `DSS/Route3SupG.lean`, `DSS/Route3SupMinus.lean`, `DSS/Route3SupZero.lean`,",
      "`DSS/Route3SupPlus.lean` and `DSS/Route3SupCtl.lean` (%d). Run from `lean/` after `lake build`:" % len(names), "",
      "    lake env lean review/Axioms1135zk.lean", "-/", ""] + ["#print axioms %s" % n for n in names]
open("review/Axioms1135zk.lean", "w", encoding="utf-8").write("\n".join(ax) + "\n")
print("axioms:", len(names), "theorems;", {m: len(B[m][0]) for m in MODS})
