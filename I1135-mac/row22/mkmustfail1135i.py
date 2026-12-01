"""Write review/MustFail1135i.lean: each theorem of DSS/L2Operator.lean (controls excepted) copied with one
change to its statement, under its own proof script. Run from lean/: python3 scratch1135/mkmustfail1135i.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/L2Operator.lean", encoding="utf-8").read()


def block(name):
    i = src.index("theorem %s " % name)
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return src[i:m.start()]


def split(b):
    m = re.search(r" :=(?=[ \n])", b)
    return b[:m.start()], b[m.start():]


def mutate(name, old, new, doc):
    stmt, body = split(block(name))
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("theorem %s " % name, "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


M = [
    ("ds_sph", "= ps g s t", "= ps g s t + 1", "∂_s of a χ-independent field plus 1: false for every g."),
    ("dt_sph", "= sph (pt g)", "= sph (ps g)",
     "∂_t of a χ-independent field as its ∂_s: false for g(s, t) = t at any point, where ∂_t g = 1, ∂_s g = 0."),
    ("dχ_sph", "= 0", "= 1", "∂_χ of a χ-independent field equal to 1: false, it is 0."),
    ("ds_conj", "= Y χ * g s t + s * Y χ * ps g s t", "= s * Y χ * ps g s t",
     "∂_s(sYg) without the term Yg: false for Y = 1, g = 1."),
    ("dt_conj", "= conjF Y (pt g)", "= conjF Y (ps g)", "∂_t(sYg) = sY g_s: false for Y = 1, g(s, t) = t, s = 1."),
    ("dχ_conj", "= s * g s t * deriv Y χ", "= g s t * deriv Y χ",
     "∂_χ(sYg) without the factor s: false for Y = id, g = 1, s = 2."),
    ("rowW_sph", "= W0 c Φ γ ψ v₁ v₂ s t", "= W0 c Φ ψ γ v₁ v₂ s t",
     "The ℓ = 0 W row with γ and ψ exchanged: false for c = 1, Φ = 0, γ = 0, ψ(s, t) = s, where W = 1 and the claim "
     "is 0."),
    ("rowE_sph", "= E0 κ c Φ γ ψ v₁ v₂ s t", "= E0 κ c Φ ψ γ v₁ v₂ s t",
     "The ℓ = 0 E^t_t row with γ and ψ exchanged: false for c = 1, Φ = 0, γ(s, t) = s, ψ = 0, where E = −1 and the "
     "claim is 0."),
    ("rowW_conj", "+ ψ s t * bracket Y χ", "+ γ s t * bracket Y χ",
     "The W remainder carried by γ instead of ψ: false for Y = 1, γ = 0, ψ = 1, where b_Y = 1."),
    ("rowE_conj", "- γ s t * bracket Y χ / c s t", "+ γ s t * bracket Y χ / c s t",
     "The E^t_t remainder with the opposite sign: false for Y = 1, γ = 1, c = 1, where b_Y = 1."),
    ("deriv_cos_two", "= -(2 * sin (2 * χ))", "= -(sin (2 * χ))", "(cos 2χ)′ = −sin 2χ: false at χ = π/4."),
    ("bracket_cos_two", "bracket (fun x => cos (2 * x)) χ = 0", "bracket (fun x => cos x ^ 2) χ = 0",
     "b_Y = 0 for Y = cos²χ: false, b_Y = ½ (`bracket_cos_sq`)."),
    ("W_conj_l2", "= s * cos (2 * χ) * W0", "= cos (2 * χ) * W0",
     "The W conjugation without the factor s: false for s = 2, χ = π/8, ψ = 1, c = 1, Φ = 0."),
    ("E_conj_l2", "= s * cos (2 * χ) * E0", "= cos (2 * χ) * E0",
     "The E^t_t conjugation without the factor s: false for s = 2, χ = π/8, γ = 1, c = 1, Φ = 0, κ = 1."),
    ("W_conj_l2_warps", "= s * cos (2 * χ) * W0", "= s * cos χ * W0",
     "The W conjugation with cos χ for cos 2χ on the right: false for s = 1, χ = π/8, ψ = 1, c = 1, Φ = 0."),
    ("E_conj_l2_warps", "= s * cos (2 * χ) * E0", "= s * cos χ * E0",
     "The E^t_t conjugation with cos χ for cos 2χ on the right: false for s = 1, χ = π/8, γ = 1, c = 1, κ = 1."),
    ("deriv_cos_sq", "= -(2 * sin χ * cos χ)", "= -(sin χ * cos χ)", "(cos²χ)′ = −sin χ cos χ: false at χ = π/4."),
    ("bracket_cos_sq", "= 1 / 2", "= 1", "b_Y = 1 for Y = cos²χ: false, it is ½."),
    ("W_conj_cos_sq", "= ψ s t / 2", "= 0",
     "§8.3's control as a claim, the W conjugation with cos²χ: false for ψ = 1, the difference is ½."),
    ("E_conj_cos_sq", "= -(γ s t / (2 * c s t))", "= 0",
     "§8.3's control as a claim, the E^t_t conjugation with cos²χ: false for γ = 1, c = 1, the difference is −½."),
    ("sin_pi_div_four_ne", "sin (π / 4) ≠ 0", "sin (π / 4) ≠ √2 / 2", "sin(π/4) ≠ √2/2: false."),
    ("cos_pi_div_four_ne", "cos (π / 4) ≠ 0", "cos (π / 4) ≠ √2 / 2", "cos(π/4) ≠ √2/2: false."),
]
n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/L2Operator.lean` (row 22 of
proof/FORMAL.md, the ℓ = 2 operator as the ℓ = 0 operator conjugated by sY; the controls are not copied). This file
must NOT compile. From `lean/`:

    lake env lean review/MustFail1135i.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135i.py`, which copies each true theorem and changes only its
statement.
-/
""" % (n, int(sys.argv[1])),
       "namespace DSS.L2Operator\n\nopen Real\n\nnoncomputable section\n"]
out += [mutate(*m) for m in M]
out.append("end\n\nend DSS.L2Operator\n")
open("review/MustFail1135i.lean", "w", encoding="utf-8").write("\n".join(out))
names = re.findall(r"\n(?:@\[[^\]]*\] )?theorem (\S+)", src)
skip = {x for x in names if x.endswith("_control")}
missing = [x for x in names if x not in skip and x not in {m[0] for m in M}]
print(n, "mutations; not covered:", missing)
