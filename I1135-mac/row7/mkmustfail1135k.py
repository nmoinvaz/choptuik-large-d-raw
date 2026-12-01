"""Write review/MustFail1135k.lean: each theorem of DSS/Proposition3.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r7/mkmustfail1135k.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Proposition3.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    for m in re.finditer(r" :=(?=[ \n])", b):
        if b[:m.start()].count("{") == b[:m.start()].count("}"):
            return b[:m.start()], b[m.start():]
    raise ValueError(b)


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name,
                                                "theorem wrong_%s " % name.replace(".", "_"), 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


J0 = "J₀ (x = ½, ω = 1, Φ′ = 8/3, A = 1, Aₓ = 16/3, A_θ = 1, B = ⅓, Bₓ = 8/9, B_θ = ⅓, the rest 0)"
M = [
    ("hasDerivAt_line", "a + t * b) b 0", "a + t * b) (2 * b) 0", "Derivative 2b: false for b = 1."),
    ("hasDerivAt_E3", "(lin3 n x w u d) 0", "(lin4 n x w u d) 0",
     "lin4 as the derivative of E3: false for x = 1, u = 0, δ with pₓ = 1 and the rest 0, 1 against 0."),
    ("hasDerivAt_E4", "(lin4 n x w u d) 0", "(lin3 n x w u d) 0",
     "lin3 as the derivative of E4: false for x = 1, u = 0, δ with mₓ = 1 and the rest 0, 1 against 0."),
    ("lin3_smul", "= E * lin3 n x w u d", "= E ^ 2 * lin3 n x w u d",
     "E² in place of E: false for E = 2, x = 1, u = 0, δ with pₓ = 1 and the rest 0, 2 against 4."),
    ("lin4_smul", "= E * lin4 n x w u d", "= E ^ 2 * lin4 n x w u d",
     "E² in place of E: false for E = 2, x = 1, u = 0, δ with mₓ = 1 and the rest 0, 2 against 4."),
    ("hasDerivAt_Phi", "(1 / (x * (1 - x ^ 2))) x", "(1 / (x * (1 + x ^ 2))) x",
     "Φ′ = 1/(x(1 + x²)): false at x = ½, 8/3 against 8/5."),
    ("hasDerivAt_fast", "(-(n * Φ') * u x + u')", "(-(n * Φ') * u x - u')",
     "−u′ in place of u′: false for Φ = 0, u = id, n = 0 at x = 0, 1 against −1."),
    ("hasDerivAt_B", "- 2 * A x / (1 + x) ^ 2) x", "+ 2 * A x / (1 + x) ^ 2) x",
     "The term of A with the sign flipped: false for A = 1 at x = 1, −½ against ½."),
    ("expand3", "(hh : h ≠ 0) : h ^ 2 * res3 J h = T30 J +", "(hh : h ≠ 0) :\n    h ^ 2 * res3 J h = T40 J +",
     "T40 in place of T30: false for J with A = 1 and the rest 0, −½ against ½."),
    ("expand4", "(hh : h ≠ 0) : h ^ 2 * res4 J h = T40 J +", "(hh : h ≠ 0) :\n    h ^ 2 * res4 J h = T30 J +",
     "T30 in place of T40: false for J with A = 1 and the rest 0, ½ against −½."),
    ("orders_vanish", "↔ T0 = 0 ∧ T1 = 0", "↔ T0 = 0 ∧ T1 = 1",
     "T1 = 1 in place of T1 = 0: false for f = 0, Q = 0, T0 = T1 = 0, l = 𝓝[>] 0 and g = id, where f ∘ g → 0."),
    ("continuous_Q3", "Continuous (Q3 J)", "Continuous (fun h => Q3 J h + 1 / h)",
     "Q3 + 1/h continuous: false for every J, 1/h being unbounded near 0."),
    ("continuous_Q4", "Continuous (Q4 J)", "Continuous (fun h => Q4 J h + 1 / h)",
     "Q4 + 1/h continuous: false for every J, 1/h being unbounded near 0."),
    ("res3_tendsto_iff", "↔ T30 J = 0 ∧ T31 J = 0", "↔ T30 J = 0",
     "Only the order-n part: false for J with x = ½, Aₓ = 1 and the rest 0, l = 𝓝[>] 0 and g = id, where T30 = 0 "
     "and e^(nΦ)δE3 → T31 = −¼."),
    ("res4_tendsto_iff", "↔ T40 J = 0 ∧ T41 J = 0", "↔ T40 J = 0",
     "Only the order-n part: false for J with x = ½, Bₓ = 1 and the rest 0, l = 𝓝[>] 0 and g = id, where T40 = 0 "
     "and e^(nΦ)δE4 → T41 = ¾."),
    ("tendsto_h", "atTop (𝓝[>] 0)", "atTop (𝓝[<] 0)", "From below: false, (√n)⁻¹ > 0 for n > 0."),
    ("res3_sqrt", "= lin3 n J.x J.w", "= lin3 n J.x (J.w + 1)",
     "ω + 1 in place of ω: false for J with x = A_θ = 1 and the rest 0 at n = 1, 0 against 1."),
    ("res4_sqrt", "= lin4 n J.x J.w", "= lin4 n J.x (J.w + 1)",
     "ω + 1 in place of ω: false for J with x = B_θ = 1 and the rest 0 at n = 1, 0 against 1."),
    ("leading_iff", "↔ x * (1 - x ^ 2) * d = 1", "↔ x * (1 + x ^ 2) * d = 1",
     "x(1 + x²)Φ′ = 1: false at x = ½, Φ′ = 8/3, where (A, B) = (3, 1) solves the system and x(1 + x²)Φ′ = 5/3."),
    ("leading_B", "B = A * (1 - x) / (1 + x)", "B = A * (1 + x) / (1 - x)",
     "The ratio inverted: false at x = ½, Φ′ = 8/3, (A, B) = (3, 1), 1 against 9."),
    ("Phi_unique", "Ψ x = Phi x + k", "Ψ x = 2 * Phi x + k", "Ψ = 2Φ + k: false for Ψ = Φ, which is not constant."),
    ("Fast.dPhi_mul", "J.x * (1 - J.x ^ 2) * J.dPhi = 1", "J.x * (1 + J.x ^ 2) * J.dPhi = 1",
     "x(1 + x²)Φ′ = 1: false for %s, 5/3." % J0),
    ("Fast.with", "Fast { J with a1 := a1, b1 := b1 }", "Fast { J with A := a1, b1 := b1 }",
     "A replaced by a₁: false for J₀ and a₁ = 2, where B = ⅓ against 2/3."),
    ("transport_iff_defect", "↔ defect J = 0", "↔ defect J = 1", "Defect 1: false for J₀, where eq:transport holds."),
    ("transport_F", "- 2 * J.x ^ 2 * F ^ 2) * J.A", "+ 2 * J.x ^ 2 * F ^ 2) * J.A",
     "Gravity's term with the sign flipped: false at x = ½, F = 1, G₁ = ¾, A = 1, Aₓ = 8/3, A_θ = 0, where "
     "eq:transport holds, 1 against 2."),
    ("solv_identity", "= -(2 / (1 + J.x)) * defect J", "= (2 / (1 + J.x)) * defect J",
     "The opposite sign: false for J₀ with A_θ = B_θ = 0, where the defect is ½, −2/3 against 2/3."),
    ("solvable_iff", "T41 { J with a1 := a1, b1 := b1 } = 0) ↔", "T41 { J with a1 := a1, b1 := b1 } = 1) ↔",
     "T41 = 1 in place of 0: false for J₀, where eq:transport holds and the left null vector then forces "
     "(1 − x)T41 = 0."),
    ("proposition3", "atTop (𝓝 0))", "atTop (𝓝 1))",
     "e^(nΦ)δE4 → 1 in place of 0: false for J₀, where eq:transport holds and the limit would be T41 = 1 with "
     "T31 = 0."),
    ("hasDerivAt_chr", "(-(2 * w * x) / (1 - x ^ 2)) x", "((2 * w * x) / (1 - x ^ 2)) x",
     "The sign flipped: false for ω = 1 at x = ½, −4/3 against 4/3."),
    ("hasDerivAt_dx", "(dx A (x, θ)) x", "(dθ A (x, θ)) x", "∂_θ in place of ∂ₓ: false for A = Prod.fst, 1 against 0."),
    ("hasDerivAt_dθ", "(dθ A (x, θ)) θ", "(dx A (x, θ)) θ", "∂ₓ in place of ∂_θ: false for A = Prod.snd, 1 against 0."),
    ("hasDerivAt_along", "+ -(2 * w * x)", "+ (2 * w * x)",
     "The slope of the characteristic with the sign flipped: false for A = Prod.snd, ω = 1, θ₀ = 0 at x = ½, "
     "−4/3 against 4/3."),
    ("transport_iff_char", "= kc F w θ0 x * A", "= -kc F w θ0 x * A",
     "−k in place of k: false for F = 0, ω = 0, A = x/(1 − x), which solves eq:transport."),
    ("continuousOn_kern", "(Ioo (-1) 1)", "(Icc (-1) 1)",
     "On the closed interval: false for F = 1, ω = 0, where 2t/(1 − t²) is unbounded near t = 1."),
    ("hasDerivAt_int_kern", "(kern F w θ0 x) x", "(2 * kern F w θ0 x) x",
     "Twice the integrand: false for F = 1, ω = 0 at x = ½, 4/3 against 8/3."),
    ("g_ode", "(kc F w θ0 x * g F w θ0 x) x", "(-kc F w θ0 x * g F w θ0 x) x",
     "−k in place of k: false for F = 0 at x = ½, 4 against −4."),
    ("g_pos", "0 < g F w θ0 x", "1 < g F w θ0 x", "g > 1: false for F = 0 at x = ¼, where g = ⅓."),
    ("ode_multiples", "deriv a x = k x * a x", "deriv a x = 2 * k x * a x",
     "a′ = 2ka: false for s = (0, 1), k = 1, g = a = exp."),
    ("transport_iff_formula", "A0 θ0 * g F w θ0 x", "A0 θ0 * g F w θ0 x ^ 2",
     "g² in place of g: false for F = 0, ω = 0, A = x/(1 − x), which solves eq:transport."),
    ("fast_jet", "Fast (jet F w A T x θ)", "Fast { jet F w A T x θ with B := A (x, θ) }",
     "B = A: false for A = 1 and 0 < x < 1, where B must be (1 − x)/(1 + x)."),
    ("proposition3_full", "A0 θ0 * g F w θ0 x", "A0 θ0 * x",
     "A = A₀(θ₀)x: false for F = 0, ω = 0, A = x/(1 − x), which solves eq:transport (any T)."),
    ("fast_J0", ": Fast J0", ":\n    Fast { J0 with A := 2 }", "A = 2 in J₀: false, B = ⅓ against 2/3."),
]
n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Proposition3.lean` (row 7 of
proof/FORMAL.md, Proposition 3 of the math paper, the fast mode and its transport; the controls are not copied, the
jet J₀ of the controls is). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135k.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names; J₀ is the jet x = ½, ω = 1, Φ′ = 8/3, A = 1, Aₓ = 16/3, A_θ = 1, B = ⅓, Bₓ = 8/9, B_θ = ⅓, the
rest 0, which satisfies eq:transport with G₁ = 0. Made by the scratch script `mkmustfail1135k.py`, which copies each
true theorem and changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.Proposition3\n\nopen Filter Topology Set\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.Proposition3\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135k.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:@\[[^\]]*\] )?theorem (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for m in M}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
