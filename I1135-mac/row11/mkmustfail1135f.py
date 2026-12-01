"""Write review/MustFail1135f.lean: each theorem of DSS/FastEigenvalues.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135f.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/FastEigenvalues.lean", encoding="utf-8").read()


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


M = [
    ("rhs_eqs", "x * rhs n x Y 3 = (n - 1) * Y 3 * (Y 2 - 1)", "x * rhs n x Y 3 = n * Y 3 * (Y 2 - 1)",
     "x c_x = n c (b − 1): false at Y = (0, 0, 2, 1), x = 2, where x c_x = n − 1."),
    ("rhs_split", "n • F1 x Y + F0 x Y", "(n + 1) • F1 x Y + F0 x Y",
     "rhs = (n + 1) 𝓕₁ + 𝓕₀: false at Y = (0, 0, 2, 1), x = 2, where 𝓕₁'s c component is 1/2."),
    ("F1_eq_zero_iff", "Y 2 = 1 ∧ Y 0 + Y 1 = 0", "Y 2 = 1 ∧ Y 0 - Y 1 = 0",
     "𝓕₁ = 0 exactly where b = 1 and p − m = 0: false at Y = (1, −1, 1, 1), x = 2, where 𝓕₁ = 0 and p − m = 2."),
    ("quot_hasFDerivAt", "(d Y)⁻¹ • N' - (N Y / d Y ^ 2) • d'", "(d Y)⁻¹ • N' + (N Y / d Y ^ 2) • d'",
     "(N/d)′ with the sign of the d′ term changed: false at N = 1, d = Z₀ + 1, Y = 0, where the derivative of "
     "1/(Z₀ + 1) is v ↦ −v₀, not v ↦ v₀."),
    ("hasFDerivAt_F1", "![p, -p, 1, c]", "![p, p, 1, c]",
     "The derivative at (p, p, 1, c): false at x = 2, p = c = 1, where ∂𝓕₁,₁/∂b = −c m/(x (x + c)) = −1/6 and "
     "`jac`'s entry (1, 2) is 1/6."),
    ("charpoly_shape", "(X - C (A - B))", "(X - C (A + B))",
     "The root A + B: false at A = 0, B = 1, P = Q = L = K = 0, where the polynomial is X³ (X + 1)."),
    ("charpoly_jac", "(X + C (1 / x))", "(X - C (1 / x))",
     "The eigenvalue +1/x: false at x = 2, p = 0, c = 1, where −1/2 is a root and 1/2 is not."),
    ("jac_right", "diagonal ![lamU x c, -1 / x, 0, 0]", "diagonal ![lamU x c, 1 / x, 0, 0]",
     "Eigenvalue 1/x for (−cp, −cp, x, −cx): false at x = 2, p = 0, c = 1, where entry (2, 1) is −1 on the left "
     "and 1 on the right."),
    ("det_R", "= 2 * c * x", "= c * x", "det R = c x: false at x = c = 1, p = 0, where det R = 2."),
    ("jac_left", "diagonal ![lamU x c, -1 / x, 0, 0]", "diagonal ![lamU x c, 1 / x, 0, 0]",
     "Eigenvalue 1/x for the left vector (0, 0, 1, 0): false at x = 2, p = 0, c = 1, where entry (1, 2) is −1/2 on "
     "the left and 1/2 on the right."),
    ("det_L", "= -(2 * c * x)", "= 2 * c * x", "det L = 2 c x: false at x = c = 1, p = 0, where det L = −2."),
    ("hasDerivAt_Phi", "(-lamU x 1)", "(lamU x 1)",
     "Φ′ = λ_u: false at x = 1/2, where λ_u = −8/3 and Φ′ = 8/3."),
]

n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/FastEigenvalues.lean` (row 11 of
proof/FORMAL.md, Lemma B2(M); the controls are not copied). This file must NOT compile. From `lean/`:

    lake env lean review/MustFail1135f.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135f.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.FastEigenvalues\n\nopen Matrix Polynomial\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.FastEigenvalues\n")
open("review/MustFail1135f.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\ntheorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
