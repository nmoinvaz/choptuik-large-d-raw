"""Write review/MustFail1135l.lean: each theorem and lemma of DSS/Lambda2Mode.lean (controls excepted) copied with
one change to its statement, under its own proof script. Run from lean/:
python3 scratch1135/r10/mkmustfail1135l.py N_ERRORS"""
import re
import sys
import textwrap

src = open("DSS/Lambda2Mode.lean", encoding="utf-8").read()


def block(name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start() + 1
    m = re.compile(r"\n\n(?=\S)").search(src, i)
    return m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" := by")
    if k >= 0:
        return b[:k], b[k:]
    for m in re.finditer(r" :=(?=[ \n])", b):
        if b[:m.start()].count("{") == b[:m.start()].count("}"):
            return b[:m.start()], b[m.start():]
    raise ValueError(b)


def mutate(name, old, new, doc):
    kind, blk = block(name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    return "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)


IND1 = "d = the indicator of 1 (y = ξ³)"
M = [
    ("exp_two_tau", "= 1 / T ^ 2", "= 1 / T", "1/T in place of 1/T²: false at T = 2, ¼ against ½."),
    ("sOf_pos", "0 < sOf T ξ", "1 < sOf T ξ", "s > 1: false at T = ξ = 1, where s = ½."),
    ("sqrt_two_sOf", "= T * ξ", "= T * ξ ^ 2", "Tξ² in place of Tξ: false at T = 1, ξ = 2, 2 against 4."),
    ("xiOf_sOf", "= ξ", "= 2 * ξ", "2ξ in place of ξ: false for every ξ > 0."),
    ("hasDerivAt_xiOf", "(1 / (T ^ 2 * ξ)) 0", "(1 / (T * ξ)) 0",
     "1/(Tξ) in place of 1/(T²ξ): false at T = 2, ξ = 1, ¼ against ½."),
    ("shift_y", "(ξ * u' - u ξ)", "(ξ * u' + u ξ)",
     "ξu′ + u in place of ξu′ − u: false for u = id, T = ξ = 1, 0 against 2."),
    ("shift_sigma", "(ξ * v' - 2 * v ξ)", "(ξ * v' - v ξ)",
     "ξv′ − v in place of ξv′ − 2v: false for v = id, T = ξ = 1, −1 against 0."),
    ("shift_c", "(ξ * w')) 0", "(ξ * w' - w ξ)) 0",
     "ξw′ − w in place of ξw′: false for w = 1, T = ξ = 1, 0 against −1."),
    ("norm_deriv_term_le", "r ^ e n / r", "r ^ e n / r ^ 2",
     "r² in place of r: false for b n = 1, e n = 1, r = x = 2, 1 against ½."),
    ("hasDerivAt_series", "(∑' n, b n * ((e n : ℝ) * x ^ (e n - 1))) x", "(∑' n, b n * x ^ (e n - 1)) x",
     "Without the factor e n: false for e n = n + 1, b the indicator of 1 (z²), r = 2, x = 1, 2 against 1."),
    ("summable_series", "Summable fun n => b n * x ^ e n", "Summable fun n => b n * (2 * x) ^ e n",
     "(2x)^(e n) in place of x^(e n): false for e n = n + 1, b n = 1/(n + 1)³, r = 1, x = ¾, where the terms "
     "(3/2)^(n+1)/(n + 1)³ are unbounded."),
    ("summable_series_deriv", "Summable fun n => b n * ((e n : ℝ) * x ^ (e n - 1))",
     "Summable fun n => b n * ((e n : ℝ) * x ^ (e n - 1)) + 1",
     "Plus 1: false for b = 0, the constant 1 not being summable."),
    ("mul_series_deriv", "= ∑' n, (e n : ℝ) * b n * x ^ e n", "= ∑' n, b n * x ^ e n",
     "Without the factor e n: false for e = 2, b the indicator of 0, x = 1, 2 against 1."),
    ("yser_eq", "2 * j + 1) j)", "2 * j) j)",
     "Even powers in place of odd: false for d the indicator of 0 at z = 2, 2 against 1."),
    ("cser_eq", "(fun m => 2 * m) m)", "(fun m => 2 * m + 1) m)",
     "Odd powers in place of even: false for g the indicator of 0 at z = 2, 1 against 2."),
    ("hyp_y", "(((fun j => 2 * j + 1) j : ℕ) : ℝ) * |d j|", "(((fun j => 2 * j + 1) j : ℕ) : ℝ) ^ 2 * |d j|",
     "(2j + 1)² in place of 2j + 1: false for d_j = 1/((2j + 1)(j + 1)²), r = 1, where the hypothesis's terms are "
     "1/(j + 1)² and the conclusion's (2j + 1)/(j + 1)²."),
    ("hyp_c", "(((fun m => 2 * m) m : ℕ) : ℝ) * |g m|", "(((fun m => 2 * m) m : ℕ) : ℝ) ^ 2 * |g m|",
     "(2m)² in place of 2m: false for g_m = 1/(2m(m + 1)²), r = 1, where the hypothesis's terms are 1/(m + 1)² "
     "and the conclusion's 2m/(m + 1)²."),
    ("hasDerivAt_yser", "((2 * (j : ℝ) + 1) * x ^ (2 * j))) x", "((2 * (j : ℝ)) * x ^ (2 * j))) x",
     "2j in place of 2j + 1: false for d the indicator of 0 (y = ξ) at x = 0, r = 1, 1 against 0."),
    ("hasDerivAt_cser", "(((2 * m : ℕ) : ℝ) * x ^ (2 * m - 1))) x", "(((2 * m : ℕ) : ℝ) * x ^ (2 * m))) x",
     "x^(2m) in place of x^(2m−1): false for g the indicator of 1 (c = ξ²) at x = ½, r = 1, 1 against ½."),
    ("norm_aco_le", "/ r ^ 2", "/ r ^ 3", "r³ in place of r²: false for %s, k = 0, r = x = 2, 4 against 3." % IND1),
    ("summable_aco", "Summable fun k => aco d k * x ^ (2 * k + 1)", "Summable fun k => aco d k * x ^ (2 * k + 1) + 1",
     "Plus 1: false for d = 0, the constant 1 not being summable."),
    ("norm_hco_le", "/ r ^ 2", "/ r ^ 3",
     "r³ in place of r²: false for g the indicator of 1 (c = ξ²), m = 0, r = x = 2, 2 against 1."),
    ("summable_hco", "Summable fun m => hco g m * x ^ (2 * m)", "Summable fun m => hco g m * x ^ (2 * m) + 1",
     "Plus 1: false for g = 0, the constant 1 not being summable."),
    ("y_shift_series", "= x ^ 2 * ∑' k, aco d k", "= x * ∑' k, aco d k",
     "x in place of x²: false for %s at x = ½, r = 1, ¼ against ½." % IND1),
    ("c_shift_series", "= x ^ 2 * ∑' m, hco g m", "= x * ∑' m, hco g m",
     "x in place of x²: false for g the indicator of 1 (c = ξ²) at x = ½, r = 1, ½ against 1."),
    ("hser_zero", "= 2 * g 1", "= g 1", "h₀ = g₁: false for g the indicator of 1, 2 against 1."),
    ("delta_y", "(Real.exp (2 * tauOf T) * ∑' k", "(Real.exp (tauOf T) * ∑' k",
     "e^τ in place of e^(2τ): false for T = 2, %s, ξ = ½, r = 1, ¼ against ½." % IND1),
    ("delta_c", "(Real.exp (2 * tauOf T) * ∑' m", "(Real.exp (tauOf T) * ∑' m",
     "e^τ in place of e^(2τ): false for T = 2, g the indicator of 1 (c = ξ²), ξ = ½, r = 1, ½ against 1."),
    ("yshift_odd", "= -∑' k", "= ∑' k", "Even in place of odd: false for %s at x = 1, −2 against 2." % IND1),
    ("cshift_even", "= ∑' m, hco g m * x ^ (2 * m)", "= -∑' m, hco g m * x ^ (2 * m)",
     "Odd in place of even: false for g the indicator of 1 at x = 0, 2 against −2."),
    ("one_add_I_ne_zero", "≠ 0", "≠ 1", "≠ 1: false at ν = 0."),
    ("hasDerivAt_harmonic", "(Complex.I * ν * (p * Complex.exp", "(ν * (p * Complex.exp",
     "Without the factor i: false for p = ν = 1 at θ = 0, i against 1."),
    ("harmonic_iff", "p = q / (1 + Complex.I * ν * ω)", "p = q / (1 - Complex.I * ν * ω)",
     "1 − iνω in place of 1 + iνω: false for ν = ω = 1, p = 1, q = 1 + i, where the left side holds and "
     "q/(1 − i) = i."),
    ("fourierCoeffOn_add", "= fourierCoeffOn hL f n + fourierCoeffOn hL g n",
     "= fourierCoeffOn hL f n - fourierCoeffOn hL g n", "Minus in place of plus: false for f = 0, g = 1, n = 0, "
     "1 against −1."),
    ("fourierCoeffOn_deriv", "= Complex.I * (2 * π * n / L : ℝ) * fourierCoeffOn hL P n",
     "= (2 * π * n / L : ℝ) * fourierCoeffOn hL P n",
     "Without the factor i: false for L = 2π, P = e^(iθ), n = 1, i against 1."),
    ("fourier_solution", "/ (1 + Complex.I * (2 * π * n / L : ℝ) * ω)", "/ (1 - Complex.I * (2 * π * n / L : ℝ) * ω)",
     "1 − iνω in place of 1 + iνω: false for L = 2π, ω = 1, P = e^(iθ), R = (1 + i)e^(iθ), n = 1, 1 against i."),
    ("one_sub_exp_ne", "1 - Real.exp (-L / ω) ≠ 0", "1 - Real.exp (-L / ω) ≠ 1 - Real.exp (-L)",
     "Different from 1 − e^(−L): false at ω = 1."),
    ("hasDerivAt_Psol", "((R θ - Psol ω L R θ) / ω) θ", "((R θ + Psol ω L R θ) / ω) θ",
     "R + P in place of R − P: false for R = 1, ω = L = 1, where P = 1, 0 against 2."),
    ("Psol_periodic", "Function.Periodic (Psol ω L R) L", "Function.Periodic (Psol ω L R) (L / 2)",
     "Period L/2: false for R = cos, L = 2π, ω = 1, where P = (cos + sin)/2 and P(π) = −½ against P(0) = ½."),
    ("Psol_solves", "= R θ", "= 2 * R θ", "2R in place of R: false for R = 1, ω = L = 1, where P = 1, 1 against 2."),
    ("solution_unique", ": P = Q", ": P = Q + 1", "P = Q + 1: false for P = Q = R = 0."),
    ("Psol_contDiff", "ContDiff ℝ (n + 1) (Psol ω L R)", "ContDiff ℝ (n + 2) (Psol ω L R)",
     "C^(n+2): false for R = |sin|, L = π, ω = 1, n = 0, since R = P + ωP′ would be C¹."),
    ("Psol_smooth", "(hR : ContDiff ℝ ((⊤ : ℕ∞) : WithTop ℕ∞) R)", "(hR : ContDiff ℝ 1 R)",
     "R only C¹: false for R = sin·|sin|, L = 2π, ω = 1, since R = P + ωP′ would be C^∞."),
    ("centre_cancel", "deriv P θ = -h0", "deriv P θ = h0",
     "+h₀ in place of −h₀: false for P = −1, ω = 0, h₀ = 1, c = 1, where the left side holds."),
    ("gauge_exists_unique", "Differentiable ℝ P ∧", "Differentiable ℝ P ∧ P 0 = 1 ∧",
     "With P(0) = 1: false for F = 0, where the only solution is P = 0."),
    ("gauge_harmonics", "(1 + Complex.I * (2 * π * n / L : ℝ) * ω)", "(1 - Complex.I * (2 * π * n / L : ℝ) * ω)",
     "1 − iνω in place of 1 + iνω: false for F = cos, L = 2π, ω = 1, n = 2, where c₂(−2F²) = −½."),
    ("gauge_fixes_centre", "θ) = 0", "θ) = 1", "Value 1 in place of 0: false for F = 0, g = 0, c = 1."),
]
n = len(M)
out = ["import DSS\n", """/-!
#1135: %d mutated statements under the proof scripts of the true ones in `DSS/Lambda2Mode.lean` (row 10 of
proof/FORMAL.md, the λ = 2 mode of GAMMA.md §4, parts (a) and (b); the controls are not copied). This file must NOT
compile. From `lean/`:

    lake env lean review/MustFail1135l.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135l.py`, which copies each true theorem and lemma and
changes only its statement.
-/
""" % (n, int(sys.argv[1])),
       "open Real\n\nnamespace DSS.Lambda2Mode\n"]
out += [mutate(*m) for m in M]
out.append("end DSS.Lambda2Mode\n")
text = "\n".join(out)
long = [i + 1 for i, l in enumerate(text.split("\n")) if len(l) > 120]
assert not long, long
open("review/MustFail1135l.lean", "w", encoding="utf-8").write(text)
names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
skip = {x for x in names if x.startswith("control_")}
done = {m[0] for m in M}
missing = [x for x in names if x not in skip and x not in done]
print(n, "mutations;", len(skip), "controls skipped; not covered:", missing)
