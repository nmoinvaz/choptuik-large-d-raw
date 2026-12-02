"""Write review/MustFail1135zc.lean: each theorem of DSS/Route3Split.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/:
python3 scratch1135/split/mkmustfail1135zc.py N_ERRORS
The points named in the docstrings are checked by scratch1135/split/split_check.py (part 5, witnesses)."""
import re
import sys
import textwrap

PATH = "DSS/Route3Split.lean"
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


O = "one input of label 0 with d₀ = 1 and degree 0, every product kept"
P = "the inputs M3 μ p at ν = μ = 3, p = 1, ω = 1"
TW = ("|p| → p: false at ν = 3, j = 10, p = −1 with Lean's ω, where hC and hW hold (split_check.py computes both) "
      "and the right side is negative.")
MUTS = [
    ("al_eq", "Route3Cancel.al w lam = alpha w lam", "Route3Cancel.al w lam = beta w lam",
     "β in place of α: false at ω = λ = 0, 1/2 against 1."),
    ("be_eq", "= beta w lam", "= alpha w lam", "α in place of β: false at ω = λ = 0, 1 against 1/2."),
    ("A_eq", "(h : x = m)", "(h : x = m + 1)",
     "x = m + 1 in place of x = m: false at ω = λ = 0, m = 0, x = 1, 3/2 against 1/2."),
    ("cj_eq", "= cj w nu j", "= cj w nu (j + 1)",
     "c_{j+1} in place of c_j: false at ω = ν = 1, j = 0, (2 + i)/4 against (4 + i)/8."),
    ("T_zero'", "T w lam 0 = 1", "T w lam 0 = 0", "T_0 = 0 in place of 1: false for every ω, λ."),
    ("T_succ'", "T w lam n * a w lam n", "T w lam n * a w lam (n + 1)",
     "a_{n+1} in place of a_n: false at ω = λ = 0, n = 0, 1/2 against 3/2."),
    ("T1_eq", "= T w lam 1", "= T w lam 2", "T_2 in place of T_1: false at ω = λ = 0, 1/2 against 3/4."),
    ("lapG_one", "/ 8", "/ 16", "/16 in place of /8: false at u = v = 1, 1/8 against 1/16."),
    ("lapG_two", "/ 16", "/ 8", "/8 in place of /16: false at u = v = 1, 1/8 against 1/4."),
    ("lapG_succ", "(hj : 1 ≤ j)", "(hj : 0 ≤ j)",
     "j ≥ 0 in place of j ≥ 1: false at j = 0, u = v = 1, 1/8 against 1/4."),
    ("split_sums", "/ (8 * ((j : ℂ) + 1)) * z 0", "/ (8 * (j : ℂ)) * z 0",
     "8j in place of 8(j + 1) in the far-end term: false at c = 0, u = v = z = 1, j = 2, 3/8 against 5/12."),
    ("triple", "- bI (cj w nu j)", "+ bI (cj w nu j)",
     "+bI in place of −bI: false at ω = ν = λ = 0, d = 1, j = 2, where bI = 1/96."),
    ("cj_mul", "= a w nu j", "= a w nu (j + 1)",
     "a_{j+1} in place of a_j: false at ω = ν = 0, j = 0, 1/2 against 3/2."),
    ("d3_step", "Ss M w nu j + Sd M w nu j", "Ss M w nu j - Sd M w nu j",
     "−Sd in place of +Sd: false for " + O + ", at ω = ν = 0, j = 0, −1/4 against 1/4."),
    ("single_step", "1 1 (M.F2 nu r)", "1 2 (M.F2 nu r)",
     "κ_ψ = 2 in place of 1: false for " + O + ", at ω = ν = 0, j = 0, 3/8 against 3/4."),
    ("sum3_comb", "-(c * (∑ p", "-(c * c * (∑ p",
     "c² in place of c: false for one input with every triple admissible, c = 2, x = 1, f = 1, g = k = 0, h = −2 "
     "(H holds), −4 against −2."),
    ("split_terms", "+ rintM M w nu j", "- rintM M w nu j",
     "−r_j in place of +r_j: false for " + O + ", at ω = ν = 0, j = 2, where r_j = −1/180."),
    ("Cg_lam", "M.C w nu 1 1 fam J", "M.C w nu 1 2 fam J",
     "κ_ψ = 2 in place of 1: false for " + O + ", at ω = ν = λ = 0, J = 3, where the sides differ by 15/224."),
    ("sum4_comm", "∑ k ∈ S, G k p q r", "∑ k ∈ S, G k p p r",
     "G k p p r in place of G k p q r: false at ι = Fin 2, S = {0}, G k p q r = [p = 0 ∧ q = 1], 2 against 0."),
    ("regroup", "(hS : ∀ r, φ r ∈ S)", "(hS : True)",
     "without hS: false at S = ∅ for " + O + ", at ω = ν = 0, J = 3, ρ' = 1, where the left side is not 0."),
    ("split_family", "(hS : ∀ r, M.lam r ∈ S)", "(hS : True)",
     "without hS: false at S = ∅ for " + O + ", at ω = ν = 0, j = 2, where ΔR_j ≠ r_j."),
    ("split_index", "rho w (M.lam r) nu j", "rho w nu nu j",
     "ρ^ν in place of ρ^{λ_r}: false for " + P + ", j = 2."),
    ("adm_M3", "∈ trip nu mu", "∈ trip nu (mu + 2)",
     "μ + 2 in place of μ: false at ν = μ = 3, (0, 1, 2), admissible with labels 1 − 1 + 3 = 3."),
    ("rintM_M3", "= rint w nu mu p j", "= rint w nu mu (2 * p) j", "2p in place of p: false for " + P + ", j = 3."),
    ("split_M3", "rho w (-1) nu j", "rho w 1 nu j", "ρ^{+1} in place of ρ^{−1}: false for " + P + ", j = 2."),
    ("adm_minus", "a ≠ 1 ∧ b ≠ 1 ∧ c ≠ 1", "a ≠ 0 ∧ b ≠ 1 ∧ c ≠ 1",
     "a ≠ 0 in place of a ≠ 1: false at ν = 3, (0, 0, 2), admissible with labels 1 + 1 + 1 = 3."),
    ("adm_plus", "a ≠ 0 ∧", "a ≠ 1 ∧",
     "a ≠ 1 in place of a ≠ 0: false at ν = 3, (1, 1, 2), admissible with labels −1 − 1 + 5 = 3."),
    ("F2_minus", ".F2 nu 1 = 0", ".F2 nu 0 = 0", "input 0 in place of 1: false at ν = 3, p = 1, where F²₂ = −i/2."),
    ("F2_plus", ".F2 nu 0 = 0", ".F2 nu 1 = 0", "input 1 in place of 0: false at ν = 3, p = 1, where F²₄ = i/2."),
    ("single_F2_zero", "kP 0 dr J = 0", "kP 1 dr J = 0",
     "F² = 1 in place of 0: false at ω = ν = λ_r = 0, κ_E = κ_ψ = 1, d = 1, J = 0, where the term is 3/2."),
    ("Cg_minus", "id 1 J = 0", "id 0 J = 0", "input 0 in place of 1: false at ν = 3, p = 1, ω = 1, J = 10."),
    ("Cg_plus", "id 0 J = 0", "id 1 J = 0", "input 1 in place of 0: false at ν = 3, p = 1, ω = 1, J = 10."),
    ("rho_self", "= 1", "= 0", "ρ^ν = 0 in place of 1: false for every ω, ν, j."),
    ("weight_pm", "(hs : |s| = 1)", "(hs : |s| = 2)",
     "|s| = 2 in place of |s| = 1: false at ν = 3, j = 10, s = 2 with Lean's ω, where hW holds but 9‖ρ^2_10‖ > 3W "
     "(split_check.py computes both)."),
    ("tail_split_minus", "284492 / 10000 * |p|", "284492 / 10000 * p", TW),
    ("tail_split_zero", "568735 / 10000 * |p|", "568735 / 10000 * p", TW),
    ("tail_split_plus", "4766110 * |p|", "4766110 * p", TW),
]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
nerr = int(sys.argv[1])
n = len(MUTS)
para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Route3Split.lean` "
                     "(the split of route 3's one-step model, r_j = rint, P6_route3.md §10; the controls are not "
                     "copied). This file must NOT compile. From `lean/`:" % n, 120)
out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135zc.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zc.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, nerr)]
out.append("namespace DSS.Route3Split\n\nopen Complex Finset DSS.Route3 DSS.Route3Interior\n"
           "open DSS.Route3Cancel (near far single r0 r1 r2 T1 Inputs)\n\nnoncomputable section\n\n"
           "variable {ι : Type*} [Fintype ι]\n\n")
pos = {m[0]: block(src, m[0])[2] for m in MUTS}
out += [mutate(src, *m) for m in sorted(MUTS, key=lambda m: pos[m[0]])]
out.append("end\n\nend DSS.Route3Split\n")
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if not x.startswith("control_")]
done = [m[0] for m in MUTS]
assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
text = "\n".join(out)
long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
assert not long, long
open("review/MustFail1135zc.lean", "w", encoding="utf-8").write(text)
print("MustFail1135zc:", n, "mutations")
print("not covered:", [x for x in names if x not in done])
