"""Write review/MustFail1135s.lean: each theorem of DSS/LemmaB6P.lean (controls excepted) copied with one change
to its statement, under its own proof script. Run from lean/: python3 scratch1135/r15/mkmustfail1135s.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/LemmaB6P.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n(?=\n|theorem |lemma |def |/--|/-!|set_option |end )").search(src, i + 1)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(name, old, new, doc):
    kind, blk = block(name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


PHASE = [
    ("hasDerivAt_PhiR", "(1 / (x * (1 - x ^ 2)))", "(1 / (x * (1 + x ^ 2)))",
     "1 + x² in place of 1 − x²: false at x = 1/2, where Φ′ = 8/3 and the changed value is 8/5."),
    ("ell_eq_PhiR", "(1 - (1 - t) ^ 2)", "(1 + (1 - t) ^ 2)",
     "1 + (1 − t)² in place of 1 − (1 − t)²: false at t = 1/2, where the sides are 4/5 and ℓ = 4/3."),
    ("psi_eq", "= -PhiR (1 - t)", "= PhiR (1 - t)",
     "+Φ in place of −Φ: false at t = 1/2, where ψ = (ln 3)/2 > 0 (`control_psi_sign`)."),
    ("hasDerivAt_psi", "(ell t / t)", "(ell t)", "ℓ in place of ℓ/t: false at t = 1/2, where ℓ/t = 8/3 and ℓ = 4/3."),
    ("ell_zero", "= 1 / 2", "= 1", "1 in place of 1/2: false (`control_ell_one`)."),
    ("ell_pos", "(h1 : t < 1)", "(h1 : t < 3)", "t < 3 in place of t < 1: false at t = 3/2, where ℓ = −4."),
    ("half_le_ell", "(h0 : 0 ≤ t)", "(h0 : -1 ≤ t)", "−1 ≤ t in place of 0 ≤ t: false at t = −1, where ℓ = 1/6."),
    ("ell_monotoneOn", "(Ico 0 1)", "(Ico 0 3)",
     "[0, 3) in place of [0, 1): false at 0 < 3/2, where ℓ = 1/2 and −4."),
    ("psi_strictMonoOn", "StrictMonoOn psi", "StrictAntiOn psi",
     "decreasing in place of increasing: false, since ψ′ = ℓ/t > 0 at t = 1/2."),
    ("exp_npsi", "= wt n 0 t", "= wt n 1 t", "k = 1 in place of 0: false at n = 0, t = 1/2, where the sides are 1 and 1/2."),
    ("wt_eq", "* s ^ k", "* s ^ (k + 1)",
     "s^(k+1) in place of s^k: false at n = k = 0, s = 1/2, where the sides are 1 and 1/2."),
    ("wt_add", "= s ^ j * wt n k s", "= s ^ (2 * j) * wt n k s",
     "s^(2j) in place of s^j: false at n = k = 0, j = 1, s = 1/2, where the sides are 1/2 and 1/4."),
    ("wt_zero", "(h : 0 < n / 2 + k)", "(h : 0 ≤ n / 2 + k)",
     "0 ≤ n/2 + k in place of 0 < n/2 + k: false at n = k = 0, where wt = 0⁰ = 1."),
    ("wt_nonneg", "(h1 : s < 1)", "(h1 : s < 3)",
     "s < 3 in place of s < 1: false at n = 1, k = 0, s = 3/2, where (1 − s)^n = −1/2 and wt = −√3."),
    ("continuousAt_wt", "(h : 0 ≤ n / 2 + k)", "(h : -1 ≤ n / 2 + k)",
     "−1 ≤ n/2 + k in place of 0 ≤ n/2 + k: false at n = 0, k = −1, s = 0, where wt = s⁻¹ away from 0 and 0 at 0."),
    ("continuousOn_wt", "(h : 0 ≤ n / 2 + k)", "(h : -1 ≤ n / 2 + k)",
     "−1 ≤ n/2 + k in place of 0 ≤ n/2 + k: false at n = 0, k = −1, t = 1/2, where wt = s⁻¹ on (0, 1/2] and 0 at 0."),
    ("tendsto_exp_npsi", "(hn : 0 < n)", "(hn : 0 ≤ n)",
     "0 ≤ n in place of 0 < n: false at n = 0, where e^{nψ} = 1."),
    ("hasDerivAt_exp_npsi", "(n * ell t / t * Real.exp (n * psi t))", "(n * ell t * Real.exp (n * psi t))",
     "nℓ in place of nℓ/t: false at n = 1, t = 1/2."),
    ("hasDerivAt_wt", "(k + 1 + n * ell s)", "(k + 1 + n / 2)",
     "n/2 in place of nℓ: false at n = 1, k = 0, s = 1/2, where ℓ = 4/3 and wt > 0."),
    ("continuousAt_ell", "(h1 : t < 1)", "(h1 : t < 3)",
     "t < 3 in place of t < 1: false at t = 1, where ℓ has a pole and Lean's ℓ(1) is 0."),
]
TRANSPORT = [
    ("hasDerivAt_ansatz", "E t • (U' (w t) + U t w')", "E t • U' (w t)",
     "no term E U w′: false at V = ℝ, E = 1, U = id, w(s) = s, where the derivative is 1."),
    ("transport_cancel", "↔ U t w' = (E t)⁻¹ • q", "↔ U t w' = q",
     "q in place of E⁻¹q: false at V = ℝ, n = 0, E = 2, U = id, T = 0, w(s) = s/2, q = 1, t = 1, where both "
     "sides of the old equivalence hold and U w′ = 1/2."),
]
LAPLACE = [
    ("laplace", "/ (n / 2 + k + 1)", "/ (n + k + 1)",
     "n in place of n/2: false at n = 2, k = 0, t = 1/10, where the integral is 0.01111 and the changed bound "
     "0.00782."),
    ("integral_wt_eq", "* s ^ k", "* s ^ (k + 1)",
     "s^(k+1) in place of s^k: false at n = k = 0, t = 1/2, where the sides are 1/8 and 1/2."),
    ("laplace_exp", "/ (n / 2 + k + 1)", "/ (n + k + 1)",
     "n in place of n/2: false at n = 2, k = 0, t = 1/10, where the integral is 0.01111 and the changed bound "
     "0.00782."),
    ("v_bound", "/ (n / 2 + 1)", "/ (n + 1)",
     "n in place of n/2: false at V = ℝ, f = e^{nψ}, γ = 1, n = 2, t = 1/10, where the integral is 0.01111 and the "
     "changed bound 0.00782."),
]
GRONWALL = [
    ("gronwall_history", "(hr0 : r 0 = 0)", "(hr0 : ‖r 0‖ ≤ 1)",
     "‖r(0)‖ ≤ 1 in place of r(0) = 0: false at V = ℝ, r = 1, A = 0, K = T = 1, t = 0 (`control_unpinned`)."),
    ("remainder_bound", "T ^ (k + 2)", "T ^ (k + 3)",
     "T^(k+3) in place of T^(k+2): false at V = ℝ, n = k = 0, k₀ = A = 1, T = 1/4, r = e^{t²/2} − 1, t = T, where "
     "r = e^{1/32} − 1 and the changed bound is e^{1/64} − 1."),
    ("exp_sub_one_le_mul_exp", "≤ x * Real.exp x", "≤ x", "x in place of x eˣ: false at x = 1, where e − 1 > 1."),
    ("lemmaB6P_remainder", "(hn : 1 ≤ n)", "(hn : 0 ≤ n)",
     "0 ≤ n in place of 1 ≤ n: false at V = ℝ, n = k = 0, k₀ = A = 1, T = 1/2, r = e^{t²/2} − 1, t = 1/2, where "
     "Lean's CA/0 is 0 and r > 0."),
    ("sup_bound_end", "/ (1 - K * T)", "/ (2 - K * T)",
     "2 − KT in place of 1 − KT: false at V = ℝ, K = A = 1, T = 1/2, r = 1 − 2t, t = 1/10, where r = 4/5 and the "
     "changed bound is 1/3."),
]
GROUPS = (PHASE, TRANSPORT, LAPLACE, GRONWALL)
n = sum(map(len, GROUPS))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/LemmaB6P.lean` (row 15 of
proof/FORMAL.md, Lemma B6′ of proof/C_selection.md §12: the phase, the transport, the Laplace bound and the Gronwall
bounds; the controls are not copied). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135s.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135s.py`, which copies each true theorem and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.LemmaB6P\n\nopen Real Filter Topology Set\n\nnoncomputable section\n\n"
       "variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]\n"]
for g in GROUPS:
    out += [mutate(*m) for m in g]
out.append("end\n\nend DSS.LemmaB6P\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135s.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in GROUPS for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
