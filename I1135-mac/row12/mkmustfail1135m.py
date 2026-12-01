"""Write review/MustFail1135m.lean: each theorem and lemma of DSS/LemmaB50.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r12/mkmustfail1135m.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/LemmaB50.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" := by")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(name, old, new, doc):
    kind, blk = block(name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


JETS = [
    ("eq_c", "= Ic ξ J + ν ^ 2 * Q1c J", "= Ic ξ J - ν ^ 2 * Q1c J",
     "−ν²cη in place of +ν²cη: false at ν = 1, c = η = 1 and every other jet 0, −1 + 1 against −1 − 1."),
    ("eq_b", "ν ^ 4 * Q2b J", "ν ^ 2 * Q2b J",
     "ν² in place of ν⁴: false at ν = 2, η = 1 and every other jet 0, where 𝓠₂ = −1, −16 against −4."),
    ("eq_y", "ν ^ 4 * Q2y J", "ν ^ 2 * Q2y J",
     "ν² in place of ν⁴: false at ν = 2, c = η = σ = 1 and every other jet 0, where 𝓠₂ = 1, 16 against 4."),
    ("eq_s", "Is ξ ω J + ν ^ 2 * Q1s J", "Is ξ ω J + ν * Q1s J",
     "ν in place of ν²: false at ν = 2, c = η = y = 1 and every other jet 0, where 𝓠₁ = 1, 4 against 2."),
    ("nu_of_n", "no (√n)⁻¹ = n", "no (√n)⁻¹ = 1 / n", "n = 1/n: false at n = 2."),
    ("leading_inner", "(Ic ξ J = 0 ↔ ξ * J.cξ = J.c * J.y ^ 2 / 2)", "(Ic ξ J = 0 ↔ ξ * J.cξ = J.c * J.y ^ 2)",
     "cy² in place of ½cy²: false at ξ = c = y = 1, η = ½, c_ξ = ½, where 𝓘_c = 0 and ξc_ξ = ½ against 1."),
]
FIELDS = [
    ("hasDerivAt_scaled", "(ν * deriv F ξ)", "(deriv F ξ)",
     "Without the factor ν: false for F = id, ν = 2, ξ = 1, where x ↦ 2x has derivative 2, against 1."),
    ("outer_jets", "pF ν Y S (ξ / ν) θ = po ν J", "pF ν Y S (ξ / ν) θ = mo ν J",
     "p = m: false for Y = 1, S = 0, ν = 1, ξ = θ = 0, ½ against −½."),
    ("lemmaB50", "outerC ν H C (ξ / ν) θ = Ic ξ J + ν ^ 2 * Q1c J", "outerC ν H C (ξ / ν) θ = Ic ξ J",
     "Without the correction ν²cη: false for H = C = 1 (constants), ν = 1, ξ = θ = 0, 0 against −1."),
]
MODEL = [
    ("eq_cM", "+ ν ^ 2 • Pe (c * e)", "+ ν • Pe (c * e)",
     "ν in place of ν²: false for A = ℝ, Pe = id, ν = 2, c = η = 1, ξ = c_ξ = 0, 3 against 1."),
    ("eq_bM", "ν ^ 4 • (-Pe (e * e)", "ν ^ 2 • (-Pe (e * e)",
     "ν² in place of ν⁴: false for A = ℝ, Pe = id, ν = 2, η = 1 and every other jet 0, −16 against −4."),
    ("eq_yM", "+ ν ^ 4 • Po (Pe (c * e) * s)", "+ ν ^ 2 • Po (Pe (c * e) * s)",
     "ν² in place of ν⁴: false for A = ℝ, Pe = Po = id, ν = 2, c = η = σ = 1 and every other jet 0, 15 against 3."),
    ("eq_sM", "ν ^ 2 • Po (Pe (c * e) * y)", "ν • Po (Pe (c * e) * y)",
     "ν in place of ν²: false for A = ℝ, Pe = Po = id, ν = 2, c = η = y = 1 and every other jet 0, 4 against 2."),
]
MODEL_ID = [
    ("model_id", "RcM LinearMap.id x n c cx b = Rc x n c cx b", "RcM LinearMap.id x n c cx b = Rc x (n + 1) c cx b",
     "n + 1 in place of n: false at c = 1, b = 2, x = c_x = n = 0, 1 against 0."),
]
n = sum(map(len, (JETS, FIELDS, MODEL, MODEL_ID)))
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/LemmaB50.lean` (row 12 of
proof/FORMAL.md, Lemma B5.0 of proof/C_selection.md §9; the controls are not copied). This file must NOT compile.
From `lean/`:

    lake env lean review/MustFail1135m.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135m.py`, which copies each true theorem and lemma and
changes only its statement; the sections repeat the module's `variable` lines.
-/
""" % (n, int(sys.argv[1])),
       "noncomputable section\n\nnamespace DSS.LemmaB50\n",
       "section Jets\n\nvariable {ν : ℝ} (ξ ω : ℝ) (J : Jet)\n"]
out += [mutate(*m) for m in JETS]
out.append("end Jets\n\nsection Fields\n\nvariable {ν : ℝ} {Y S H C : ℝ → ℝ → ℝ}\n")
out += [mutate(*m) for m in FIELDS]
out.append("end Fields\n\nsection Model\n\nvariable {A : Type*} [CommRing A] [Algebra ℝ A] (Pe Po : A →ₗ[ℝ] A)\n"
           "variable {ν : ℝ} (hν : ν ≠ 0) (ξ ω : ℝ) (y yξ yθ s sξ sθ e eξ c cξ : A)\ninclude hν\n")
out += [mutate(*m) for m in MODEL]
out.append("end Model\n\nsection ModelId\n")
out += [mutate(*m) for m in MODEL_ID]
out.append("end ModelId\n\nend DSS.LemmaB50\n\nend\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135m.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for L in (JETS, FIELDS, MODEL, MODEL_ID) for m in L}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
