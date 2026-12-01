"""Write review/MustFail1135g.lean: each theorem of DSS/Route3Cancel.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135g.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Route3Cancel.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    m = re.search(r":= by\b|:=\n|:= fun\b", b)
    return b[:m.start()], b[m.start():]


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


TOP = [
    ("tendsto_inv_ofReal", "(𝓝 0)", "(𝓝 1)", "1/j → 1: false, 1/j → 0 and ℂ is Hausdorff."),
    ("lin_ratio", "atTop (𝓝 1)", "atTop (𝓝 2)", "(j + a)/(j + b) → 2: false at a = b = 0, where the ratio is 1 "
     "for j ≠ 0."),
    ("lin_inv", "(𝓝 0)", "(𝓝 1)", "1/(j + a) → 1: false at a = 0, where 1/j → 0."),
    ("lin_ne", "0 < j + a.re", "0 < j - a.re", "j + a ≠ 0 when j − Re a > 0: false at j = 1, a = −1."),
    ("re_al", "= 1 / 2", "= 1", "Re α_λ = 1: false at every ω, λ, where Re α_λ = 1/2."),
    ("re_be", "= 1", "= 2", "Re β_λ = 2: false at every ω, λ, where Re β_λ = 1."),
    ("A_sub1", "/ J", "/ (J + 1)", "a^λ_{j−1} over j + 1: false at ω = 0, J = 2, where a_1 = 3/2 and the right "
     "side is 1."),
    ("A_sub2", "/ (J + -1)", "/ (J + 1)", "a^λ_{j−2} over j + 1: false at ω = 0, J = 3, where a_1 = 3/2 and the "
     "right side is 3/4."),
    ("facts", "(j : ℂ) + -1 ≠ 0", "(j : ℂ) + -3 ≠ 0", "j − 3 ≠ 0 for j > 2: false at j = 3."),
    ("lim_r0", "(𝓝 1)", "(𝓝 2)", "j/a^ν_j → 2: false, the limit is 1."),
    ("lim_cj", "(𝓝 (1 / 2))", "(𝓝 1)", "c_j → 1: false, the limit is 1/2."),
    ("lim_near1", "atTop (𝓝 1)", "atTop (𝓝 2)", "The i = 1 ratio times j → 2: false, the limit is 1."),
    ("lim_r1", "(𝓝 0)", "(𝓝 1)", "j T^λ_{j−1}/T^ν_{j+1} → 1: false, the limit is 0."),
    ("lim_near2", "(𝓝 0)", "(𝓝 1)", "The i = 2 ratio times j → 1: false, the limit is 0."),
    ("lim_psi", "(𝓝 2)", "(𝓝 1)", "j (1/(j + α) + 1/(j + β)) → 1: false, the limit is 2."),
    ("lim_demix", "(I * (lam - nu) * w)", "(I * (nu - lam) * w)", "The de-mixing limit with λ and ν swapped: "
     "false at λ = 1, ν = 0, ω = 1, where the limit is i."),
    ("lim_near", "/ 4)", "/ 8)", "The near-end limit −d_p d_q d_r/8: false at d = 1, where it is −1/4."),
    ("lim_far", "(𝓝 0)", "(𝓝 1)", "A far-end term times j → 1: false, the limit is 0."),
    ("lim_single", "(if nu - lr = 0 then kP else kE)", "(if nu - lr = 0 then kE else kP)",
     "κ_E on the ψ term: false at ν = λ_r = 0, κ_ψ = 1, κ_E = 0, F² = d = 1, where the limit is 1."),
]
INP = [
    ("sum3_comm", "= ∑ r, ∑ p, ∑ q, f p q r", "= 2 * ∑ r, ∑ p, ∑ q, f p q r",
     "The reordered sum doubled: false for one index and f = 1."),
    ("tendsto_ite", "(𝓝 (if c then L else 0))", "(𝓝 (if c then L else 1))",
     "The limit 1 when the condition fails: false for c false, where the function is 0."),
    ("sum_near_eq", "then -(M.F2 nu r * M.d r) else 0", "then M.F2 nu r * M.d r else 0",
     "The near-end limits sum to +F² d₀: false for `bg`, ν = 1, r = 0, family 1, where F² = 1/2, d₀ = −i and the "
     "sum is i/2."),
    ("tendsto_jC", "then kP else kE) - 1)", "then kP else kE) - 2)",
     "κ_r − 2 in the limit: false for `bg`, ν = 1, family −1, κ = 1, where the limit is 0 and the claim is −i/4."),
    ("cancel", "M.C w nu 1 1 fam j", "M.C w nu 2 1 fam j",
     "Cancellation with κ_E = 2: false for `bg`, ν = 1, family −1, where the limit is −i/4."),
    ("cancel_nat", "M.C w nu 1 1 fam j", "M.C w nu 2 1 fam j",
     "Cancellation along the integers with κ_E = 2: false for `bg`, ν = 1, family −1, where the limit is −i/4."),
]
CASES = [
    ("cancel_h1", "bg.C w 1 1 1 fam j", "bg.C w 1 2 1 fam j",
     "h1 with κ_E = 2: false at family −1, where the limit is −i/4."),
    ("cancel_h3", "bg.C w 3 1 1 fam j", "bg.C w 3 2 1 fam j",
     "h3 with κ_E = 2: false at family 1, where the limit is i/4."),
    ("cancel_nu", ".C w nu 1 1 fam j", ".C w nu 2 1 fam j",
     "The ν case with κ_E = 2: false at ν = 0, ω = 1, b₊ = p₋ = 1 and the other amplitudes 0, family −2, where "
     "the limit is b₊² p₋/4 = 1/4."),
    ("h1_demix", "(𝓝 (-I / 8))", "(𝓝 (I / 8))", "h1 de-mixing value i/8: false, the limit is −i/8."),
    ("h1_psi", "(𝓝 (-I / 4))", "(𝓝 (I / 4))", "h1 ψ value i/4: false, the limit is −i/4."),
    ("h3_demix", "(𝓝 (I / 8))", "(𝓝 (-I / 8))", "h3 de-mixing value −i/8: false, the limit is i/8."),
    ("h1_symF", "bg.C w 1 1 1 1 J", "bg.C w 1 1 2 1 J",
     "F with κ_ψ = 2: false at ω = 0, J = 0, where the two sides differ by the ψ term −3i/4."),
    ("h1_symG", "bg.C w 1 1 1 (-1) J", "bg.C w 1 2 1 (-1) J",
     "G with κ_E = 2: false at ω = 1, J = 0, where the two sides differ by (a⁻¹₀/a¹₀ − 1)/8 ≠ 0."),
]
M = TOP + INP + CASES
n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Route3Cancel.lean` (row 19 of
proof/FORMAL.md, P6 route 3's O(1/j) cancellations; the controls are not copied). This file must NOT compile. From
`lean/`:

    lake env lean review/MustFail1135g.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135g.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Route3Cancel\n\nopen Complex Filter Topology Finset\n\nnoncomputable section\n"]
out += [mutate(*m) for m in TOP]
out.append("namespace Inputs\n\nvariable {ι : Type*} [Fintype ι] (M : Inputs ι) (w nu : ℝ)\n")
out += [mutate(*m) for m in INP]
out.append("end Inputs\n")
out += [mutate(*m) for m in CASES]
out.append("end\n\nend DSS.Route3Cancel\n")
open("review/MustFail1135g.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\n(?:@\[[^\]]*\] )?theorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
