"""Write review/MustFail1135zr.lean (sections 1-3 of DSS/Proposition3Orders.lean) and review/MustFail1135zs.lean
(sections 4-5): each theorem copied with one change to its statement, under its own proof script (the controls are not
copied). Run from lean/: python3 scratch1135/orders/mkmustfail1135zr.py N_ERRORS_ZR N_ERRORS_ZS
The points marked "(check_orders.py, part 5)" are checked there."""
import re
import sys
import textwrap

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[|open |section |variable )")
MAPS = {"S1_map", "S2_map", "S3_map", "S4_map"}
VAR = "variable {R R' : Type*} [CommRing R] [CommRing R'] [Algebra ℝ R] [Algebra ℝ R'] (φ : R →ₐ[ℝ] R')\n"


def block(src, name):
    m0 = re.compile(r"\n(?:@\[simp\] )?(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    m = STOP.search(src, i + 1)
    return m0.group(1), src[i:m.start()], i


def split(b):
    depth = 0
    for k, ch in enumerate(b):
        depth += ch in "([{⟨" and 1 or ch in ")]}⟩" and -1 or 0
        if depth == 0 and b.startswith(" :=", k):
            return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc, body_old=None, body_new=None):
    kind, blk, i = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    if body_old is not None:
        assert body.count(body_old) == 1, (name, body_old)
        body = body.replace(body_old, body_new)
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    lines = b.split("\n")
    out_lines = []
    for ln in lines:
        while len(ln) > 120:
            k = max(ln.rfind(" (", 0, 120), ln.rfind(" {", 0, 120))
            assert k > 4, ln
            out_lines.append(ln[:k])
            ln = "    " + ln[k + 1:]
        out_lines.append(ln)
    b = "\n".join(out_lines)
    out = "%s\n%s\n" % (textwrap.fill("/-- %s -/" % doc, 120), b)
    if name in MAPS:
        out = "section maps\n%s\n%send maps\n" % (VAR, out)
    return out


W = " (check_orders.py, part 5)"
WAVE = ("the free wave of `wave_solves` at order 0 with `bg0`: F = 0, ω = 0, p = m = 0, b = c = 1, U₀ = x/(1 − x), "
        "V₀ = x/(1 + x), every other term 0, j₀ = 0, q = (1/2, 0)")
MUTS_R = [
    ("hasDerivAt_E1", "(lin1 n x u d)", "(lin1 (n + 1) x u d)",
     "n + 1 in place of n: false at u.b = u.c = 1, d.b = 1, every other entry 0, where lin1 moves from −(n − 1) to −n "
     "and a derivative is unique" + W + "."),
    ("hasDerivAt_E2", "(lin2 n x u d)", "(2 * lin2 n x u d)",
     "2·lin2 in place of lin2: false at n = 2, u.b = d.b = 1, every other entry 0, where lin2 = 1 and a derivative is "
     "unique" + W + "."),
    ("lin1_smul", "= E * lin1 n x u d", "= E ^ 2 * lin1 n x u d",
     "E² in place of E: false at E = 2, n = 2, u.b = u.c = 1, d.b = 1, every other entry 0, −2 against −4" + W + "."),
    ("lin2_smul", "= E * lin2 n x u d", "= (E + 1) * lin2 n x u d",
     "E + 1 in place of E: false at E = 0, n = 2, u.b = d.b = 1, every other entry 0, 0 against 1" + W + "."),
    ("S1_link", "= h ^ 2 * lin1", "= h * lin1",
     "h in place of h²: false at h = 2, b = c = β = 1, every other input 0, 3 against 3/2" + W + "."),
    ("S2_link", "lin2 (1 / h ^ 2)", "lin2 (1 / h)",
     "n = 1/h in place of 1/h²: false at h = 2, b = β = 1, every other input 0, −3 against −2" + W + "."),
    ("S3_link", "(hh : h ≠ 0)", "(hh : h ≠ 1)",
     "h ≠ 1 in place of h ≠ 0: false at h = 0, b = c = u = 1, every other input 0, where S3 = −1/2 and h²·lin3 = 0"
     + W + "."),
    ("S4_link", "lin4 (1 / h ^ 2)", "lin4 (1 / h ^ 2 + 1)",
     "n = 1/h² + 1 in place of 1/h²: false at h = 1, b = c = u = 1, every other input 0, 1/2 against 1" + W + "."),
    ("S1_map", "= S1 (φ X) x dPhi", "= S1 (φ X) (x + 1) dPhi",
     "x + 1 in place of x on the right: false at R = R′ = ℝ, φ the identity, X = x = 0, Φ′ = γ = 1, every other input "
     "0, 1 against 0" + W + "."),
    ("S2_map", "(φ u) (φ v)", "(φ v) (φ u)",
     "u and v exchanged on the right: false at R = R′ = ℝ, φ the identity, X = p = b = u = 1, every other input 0, −2 "
     "against 0" + W + "."),
    ("S3_map", "(φ c) (φ u)", "(φ c) (φ v)",
     "v in place of u on the right: false at R = R′ = ℝ, φ the identity, X = x = 0, b = c = u = 1, every other input "
     "0, −1/2 against 0" + W + "."),
    ("S4_map", "(φ v) (φ vx)", "(φ u) (φ vx)",
     "u in place of v on the right: false at R = R′ = ℝ, φ the identity, X = x = 0, b = c = u = 1, every other input "
     "0, 1/2 against 1" + W + "."),
    ("S3_trunc", "h ^ 2 * lin3 (1 / h ^ 2)", "h * lin3 (1 / h ^ 2)",
     "h in place of h²: false at the constant polynomials b = c = u = 1, every other input 0, h = 2, 7/2 against 7/4"
     + W + "."),
    ("S3_shift", "X ^ j * S3 X", "X ^ (j + 1) * S3 X",
     "X^(j+1) in place of X^j: false at X = 0 (the zero series), j = 0, b = c = u = 1, every other input 0, −1/2 "
     "against 0" + W + "."),
    ("S4_shift", "(X ^ j * u) (X ^ j * v)", "(X ^ j * u) (X ^ (j + 1) * v)",
     "X^(j+1)·v in place of X^j·v: false at X = 0 (the zero series), j = 0, b = c = v = 1, every other input 0, 0 "
     "against 1/2" + W + "."),
    ("coeffS1", "- coeff k be", "+ coeff k be",
     "+β_k in place of −β_k: false at k = 0, b = c = β = 1, every other input 0, −1 against 1" + W + "."),
    ("coeffS2", "(hk : k < j + 3)", "(hk : k < j + 4)",
     "k < j + 4 in place of k < j + 3: false at k = 3, j = 0, p = m = X, b = u = 1, every other input 0, where order 3 "
     "of S2 is −2 and (1 − xΦ′)β₃ = 0" + W + "."),
    ("S3_expand", "+ X ^ 2 * (c * u)", "+ X ^ 2 * (c * v)",
     "X²cv in place of X²cu: false at c = u = 1, every other input 0, coefficient 2, 1 against 0" + W + "."),
    ("S4_expand", "- X ^ 2 * (c * v)", "+ X ^ 2 * (c * v)",
     "+X²cv in place of −X²cv: false at c = v = 1, every other input 0, coefficient 2, −1 against 1" + W + "."),
    ("coeff0S3", "- (coeff 0 u + coeff 0 v) / 2", "- (coeff 0 u - coeff 0 v) / 2",
     "u₀ − v₀ in place of u₀ + v₀: false at b = c = v = 1, every other input 0, −1/2 against 1/2" + W + "."),
    ("coeff2S3", "+ coeff 0 u + G1", "- coeff 0 u + G1",
     "−u₀ in place of +u₀: false at b = c = u = 1, G₁ = 0, every other input 0, 1 against −1" + W + "."),
    ("coeff0S4", "-x * (x + 1) * dPhi * coeff 0 v", "-x * (x - 1) * dPhi * coeff 0 v",
     "x − 1 in place of x + 1: false at x = Φ′ = 1, b = c = v = 1, every other input 0, −3/2 against 1/2" + W + "."),
    ("coeff2S4", "- coeff 0 v - G1", "+ coeff 0 v - G1",
     "+v₀ in place of −v₀: false at b = c = v = 1, G₁ = 0, every other input 0, −1 against 1" + W + "."),
    ("coeffS3", "coeff (j + 2) (S3", "coeff (j + 1) (S3",
     "order j + 1 in place of j + 2: false at j = 0, b = c = u = 1, G₁ = 0, every other input 0, where order 1 of S3 "
     "is 0 and T31 = 1" + W + "."),
    ("coeffS4", "(hga : X ^ (j + 3) ∣ ga)", "(hga : X ^ (j + 1) ∣ ga)",
     "γ at order j + 1 in place of j + 3: false at j = 0, b = c = 1, p = γ = X, G₁ = 0, every other input 0, where "
     "order 2 of S4 is 1/2 and T41 = 0" + W + "."),
]
MUTS_S = [
    ("isOpen_strip", "IsOpen strip", "IsClosed strip",
     "closed in place of open: false, since (1/(k + 1), 0) lies in the strip and tends to (0, 0), which does not."),
    ("mem_strip", "(hx : x ∈ Ioo (0 : ℝ) 1)", "(hx : x ∈ Icc (0 : ℝ) 1)",
     "the closed interval in place of the open one: false at x = 0."),
    ("dvd_mk", "(h : ∀ i < k, f i = 0)", "(h : ∀ i < k - 1, f i = 0)",
     "i < k − 1 in place of i < k: false at k = 1 and f = 1, where the hypothesis is empty and X does not divide the "
     "series 1/(1 − X)."),
    ("dxt_zero", "(hf : ∀ q ∈ strip, f q = 0)", "(hf : ∀ q ∈ strip, q.1 < 1 / 2 → f q = 0)",
     "f vanishing only for x < 1/2: false at f(x, θ) = max(x − 1/2, 0)², q = (3/4, 0), where ∂ₓf = 1/2" + W + "."),
    ("dvd_ser", "(h : ∀ i < k, ∀ q ∈ strip, f i q = 0)", "(h : ∀ i < k, f i (1 / 2, 0) = 0)",
     "f vanishing at one point in place of on the strip: false at k = 1, fᵢ(x, θ) = x − 1/2 for every i, "
     "q = (1/2, 0), where every coefficient of the series of ∂ₓf is 1."),
    ("xdP", "= 1 / (1 - x ^ 2)", "= 1 / (1 + x ^ 2)",
     "1 + x² in place of 1 − x²: false at x = 1/2, 4/3 against 4/5" + W + "."),
    ("xdP_ne", "(hx : x ∈ Ioo (0 : ℝ) 1)", "(hx : x ∈ Icc (0 : ℝ) 1)",
     "the closed interval in place of the open one: false at x = 0."),
    ("one_sub_xdP", "1 - x * dP x ≠ 0", "2 - x * dP x ≠ 0",
     "2 − xΦ′ in place of 1 − xΦ′: false at x = 1/√2, where xΦ′ = 1/(1 − x²) = 2" + W + "."),
    ("dP_mul", "x * (1 - x ^ 2) * dP x = 1", "x * (1 + x ^ 2) * dP x = 1",
     "1 + x² in place of 1 − x²: false at x = 1/2, 5/3 against 1" + W + "."),
    ("bc_vanish", "B k q = 0 ∧ C k q = 0", "B k q = 0 ∧ C k q = 0 ∧ U k q = 0",
     "U_k = 0 added to the conclusion: false at " + WAVE + ", k = 0, where U₀ = 1" + W + "."),
    ("orders_vanish", "T41 (jetq F w j₀ U V q) = 0", "T41 (jetq F w j₀ U V q) = 0 ∧ U j₀ q = 0",
     "U_{j₀} = 0 added to the conclusion: false at " + WAVE + ", where U₀ = 1" + W + "."),
    ("lowest", "V j₀ q = Bof (U j₀) q", "V j₀ q = U j₀ q",
     "V_{j₀} = U_{j₀} in place of U_{j₀}(1 − x)/(1 + x): false at " + WAVE + ", 1/3 against 1" + W + "."),
    ("no_fast_mode", "(hn : 2 < n)", "(hn : 2 ≤ n)",
     "2 ≤ n in place of 2 < n: false at n = 2 by `control_n2` (the free wave at order 0, whose fast mode is 2)" + W
     + "."),
    ("wave_off", "(h : j ≠ k0)", "(h : j ≠ k0 + 1)",
     "j ≠ k₀ + 1 in place of j ≠ k₀: false at j = k₀ = 0, f = 1."),
    ("mono_eq", "= X ^ k * C a", "= X ^ (k + 1) * C a",
     "X^(k+1) in place of X^k: false at k = 0, a = 1, 1 against X."),
    ("ser_wave", "= monomial k0 (f q)", "= monomial (k0 + 1) (f q)",
     "order k₀ + 1 in place of k₀: false at k₀ = 0, f = 1, 1 against X."),
    ("serx_wave", "monomial k0 (dx f q)", "monomial k0 (f q)",
     "f in place of ∂ₓf: false at f = `fU`, k₀ = 0, q = (1/2, 0), 4 against 1" + W + "."),
    ("sert_wave", "monomial k0 (dθ f q)", "monomial k0 (dx f q)",
     "∂ₓf in place of ∂_θf: false at f = `fU`, k₀ = 0, q = (1/2, 0), 0 against 4" + W + "."),
    ("ser_zero", "ser (fun _ _ => (0 : ℝ)) q = 0", "ser (fun _ _ => (1 : ℝ)) q = 0",
     "the terms 1 in place of 0: false at every q, where the series is 1/(1 − X)."),
    ("fU_diff", "Ioo (0 : ℝ) 1", "Ioo (0 : ℝ) 2",
     "0 < x < 2 in place of 0 < x < 1: false at x = 1, where x/(1 − x) is unbounded as x → 1⁻."),
    ("dx_fU", "= 1 / (1 - q.1) ^ 2", "= 1 / (1 - q.1)",
     "1/(1 − x) in place of 1/(1 − x)²: false at q = (1/2, 0), 4 against 2" + W + "."),
    ("dx_fV", "= 1 / (1 + q.1) ^ 2", "= 1 / (1 + q.1)",
     "1/(1 + x) in place of 1/(1 + x)²: false at q = (1/2, 0), 4/9 against 2/3" + W + "."),
    ("wave_S3", "(monomial k0 (x / (1 + x)))", "(monomial k0 (x / (1 - x)))",
     "V = x/(1 − x) in place of x/(1 + x): false at x = 1/2, k₀ = 0, where order 0 of S3 is −1/3" + W + "."),
    ("wave_S4", "(monomial k0 (1 / (1 + x) ^ 2))", "(monomial k0 (1 / (1 - x) ^ 2))",
     "∂ₓV = 1/(1 − x)² in place of 1/(1 + x)²: false at x = 1/2, k₀ = 0, where order 2 of S4 is 8/3" + W + "."),
    ("wave_solves", "(wave k0 fU) (wave k0 fV)", "(wave k0 fV) (wave k0 fU)",
     "U and V exchanged: false at k₀ = 0, q = (1/2, 0), where order 0 of S3 is −4/9" + W + ". Its last step matches "
     "`wave_S3` and `wave_S4` by `convert … using 2`, so that the mismatch is reported as unsolved goals rather than as "
     "a heartbeat timeout of the unifier on real quotients.",
     "refine ⟨by simp [S1], by simp [S2], wave_S3 hx k0 _, wave_S4 hx k0 _⟩",
     "refine ⟨by simp [S1], by simp [S2], ?_, ?_⟩\n  · convert wave_S3 hx k0 _ using 2\n  · convert wave_S4 hx k0 _ using 2"),
    ("bg0", "Background (fun _ => 0) 0 0 1 1", "Background (fun _ => 1) 0 0 1 1",
     "F = 1 in place of F = 0: false at q = (1/2, 0), where the coefficient 2 of c = 1 is 0 and not −(1 − 1/4)" + W
     + "."),
    ("wave_diff", "DifferentiableAt ℝ f (x, θ))", "ContinuousAt f (x, θ))",
     "f continuous in place of differentiable: false at f(x, θ) = |x − 1/2|, k₀ = j = 0, x = 1/2."),
    ("free_fast", "Real.exp (-2 * Phi x)", "Real.exp (-3 * Phi x)",
     "e^(−3Φ) in place of e^(−2Φ): false at x = 1/2, where e^(−3Φ)(fU − fV) = 2√(1 − x²)/x = 2√3" + W + "."),
]
BODY = {"zs": " (and the last step of `wrong_wave_solves`, as its docstring says)"}
CTL = {"control_n2", "control_order0", "control_b2", "control_p0"}
OPENS = ("namespace DSS.Proposition3Orders\n\nopen PowerSeries Set Filter Topology\nopen DSS.Proposition3 "
         "DSS.Proposition3Cons\n\nnoncomputable section\n")
PATH = "DSS/Proposition3Orders.lean"
CFG = [("zr", MUTS_R, "sections 1–3: eq:E12, the series S1–S4 and their coefficients"),
       ("zs", MUTS_S, "sections 4–5: every order on the strip, and the free wave; the controls are not copied")]
src = open(PATH, encoding="utf-8").read()
copied = set(src.split("\n"))
names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if x not in CTL]
alldone = []
for (suf, muts, what), nerr in zip(CFG, (int(a) for a in sys.argv[1:3])):
    n = len(muts)
    para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `%s` (%s; FORMAL.md "
                         "row 7). This file must NOT compile. From `lean/`:" % (n, PATH, what), 120)
    out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135%s.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zr.py`, which copies each true theorem and changes only its
statement%s.
-/
""" % (para, suf, nerr, BODY.get(suf, ""))]
    out.append(OPENS)
    pos = {m[0]: block(src, m[0])[2] for m in muts}
    out += [mutate(src, *m) for m in sorted(muts, key=lambda m: pos[m[0]])]
    out.append("end\n\nend DSS.Proposition3Orders\n")
    done = [m[0] for m in muts]
    alldone += done
    assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
    text = "\n".join(out)
    long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
    assert not long, long
    open("review/MustFail1135%s.lean" % suf, "w", encoding="utf-8").write(text)
    print("MustFail1135%s:" % suf, n, "mutations")
assert len(alldone) == len(set(alldone))
print("not covered:", [x for x in names if x not in alldone], "; controls:", sorted(CTL))
