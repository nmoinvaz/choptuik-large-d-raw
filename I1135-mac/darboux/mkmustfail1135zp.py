"""Write review/MustFail1135zp.lean (DSS/DarbouxCoeff.lean) and review/MustFail1135zq.lean (DSS/DarbouxH.lean): each
theorem copied with one change to its statement, under its own proof script (the controls of DarbouxH are not copied).
Run from lean/: python3 scratch1135/darboux/mkmustfail1135zp.py N_ERRORS_ZP N_ERRORS_ZQ
The points named in the docstrings are checked by scratch1135/darboux/check_darboux.py (part 5, witnesses)."""
import re
import sys
import textwrap

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end |@\[|open )")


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
    kind, blk, i = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    ns, _, last = name.rpartition(".")
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % last, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.rsplit(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    elif len(head) > 120:
        k = max(head.rfind(" (", 0, 120), head.rfind(" {", 0, 120))
        b = head[:k] + "\n    " + head[k + 1:] + ("\n" + rest if rest else "")
    para = src[:i].rsplit("\n\n", 1)[-1]
    opn = "open PowerSeries in\n" if "open PowerSeries in" in para else ""
    out = "%s%s\n%s\n" % (opn, textwrap.fill("/-- %s -/" % doc, 120), b)
    if ns:
        out = "namespace %s\n\n%send %s\n" % (ns, out, ns)
    return out


W = " (check_darboux.py, part 5)"
U1 = "R = 1, σ = 0, u = 1/(1 − X) (coefficients 1, class 0 with C = 1)"
MUTS_P = [
    ("not_neg_nat", "c ≠ -k", "c ≠ k", "c ≠ k in place of c ≠ −k: false at c = k = 2, where c − 1 + m = 1 + m ≠ 0."),
    ("A_eq_R", "(n : ℂ) ^ (c - 1) / Complex.Gamma c", "(n : ℂ) ^ c / Complex.Gamma c",
     "n^c in place of n^{c−1}: false at c = 1/2, n = 2, A = 3/8 against 3/4" + W + "."),
    ("norm_A_eq", "(n : ℝ) ^ (c.re - 1)", "(n : ℝ) ^ c.re",
     "n^{Re c} in place of n^{Re c − 1}: false at c = 1/2, n = 2, 3/8 against 3/4" + W + "."),
    ("A_upper", "K * (n : ℝ) ^ (c.re - 1)", "K * (n : ℝ) ^ (c.re - 2)",
     "n^{Re c − 2} in place of n^{Re c − 1}: false at c = 1/2, where ‖A(c, n)‖n^{3/2} grows like n/√π" + W + "."),
    ("A_lower", "k * (n : ℝ) ^ (c.re - 1)", "k * (n : ℝ) ^ c.re",
     "n^{Re c} in place of n^{Re c − 1}: false at c = 1/2, where ‖A(c, n)‖n^{−1/2} falls like 1/(n√π)" + W + "."),
    ("one_le_succ", "(1 : ℝ) ≤ (n : ℝ) + 1", "(2 : ℝ) ≤ (n : ℝ) + 1", "2 in place of 1: false at n = 0."),
    ("Dec.C_nonneg", "0 ≤ C", "0 < C", "0 < C in place of 0 ≤ C: false at c = 0, C = 0, any R and σ."),
    ("Dec.mono", "(hσ : σ' ≤ σ)", "(hσ : σ ≤ σ')",
     "σ ≤ σ′ in place of σ′ ≤ σ: false at R = 1, σ = 0, σ′ = 1, c = 1, where 1 ≤ C/(n + 1) fails for n ≥ C" + W
     + "."),
    ("Dec.add", "Dec R σ (fun n => c n + d n)", "Dec R (σ + 1) (fun n => c n + d n)",
     "the class σ + 1 in place of σ: false at R = 1, σ = 0, c = d = 1, where 2 ≤ C/(n + 1) fails for n ≥ C" + W + "."),
    ("Dec.const_mul", "Dec R σ (fun n => k * c n)", "Dec R (σ + 1) (fun n => k * c n)",
     "the class σ + 1 in place of σ: false at R = 1, σ = 0, c = 1, k = 1" + W + "."),
    ("summable_succ_rpow", "(hσ : 1 < σ)", "(hσ : 1 ≤ σ)",
     "1 ≤ σ in place of 1 < σ: false at σ = 1, the harmonic series" + W + "."),
    ("sum_antidiag_le", "≤ Z σ", "≤ Z σ - 1", "Z(σ) − 1 in place of Z(σ): false at σ = 2, n = 0, 1 against "
     "π²/6 − 1 ≈ 0.645" + W + "."),
    ("sum_antidiag_le'", "≤ Z σ", "≤ Z σ - 1", "Z(σ) − 1 in place of Z(σ): false at σ = 2, n = 0, 1 against "
     "π²/6 − 1 ≈ 0.645" + W + "."),
    ("pair_bound", "((x + y) / 2) ^ (-σ)", "(x + y) ^ (-σ)",
     "(x + y)^{−σ} in place of ((x + y)/2)^{−σ}: false at x = y = 1, σ = 2, 1 against 1/2."),
    ("Dec.mul", "(hσ : 1 < σ)", "(hσ : 0 < σ)",
     "0 < σ in place of 1 < σ: false at R = 1, σ = 1/2, g = v with coefficients (n + 1)^{−1/2}, whose Cauchy "
     "product tends to π, so (n + 1)^{1/2} times it grows" + W + "."),
    ("Dec.summable_norm", "(hσ : 1 < σ)", "(hσ : 0 < σ)",
     "0 < σ in place of 1 < σ: false at R = b = 1, σ = 1/2, g_k = (k + 1)^{−1/2}" + W + "."),
    ("tail_succ", "g (n + 1) * b ^ (n + 1) + tail", "g n * b ^ n + tail",
     "g_n bⁿ in place of g_{n+1} b^{n+1}: false at g = (1, 0, 0, …), b = 1, n = 0, 0 against 1."),
    ("tsum_eq_tail", "= g 0 + tail g b 0", "= tail g b 0",
     "without g₀: false at g = (1, 0, 0, …), b = 1, 1 against 0."),
    ("quot_identity", "= mk g - C", "= mk g + C",
     "+ g(b) in place of − g(b): false at g = (1, 0, 0, …), b = 1, where the quotient is 0 and mk g + 1 = 2."),
    ("Dec.quot_dec", "(hσs : 1 < σ - s)", "(hσs : 0 < σ - s)",
     "0 < σ − s in place of 1 < σ − s: false at R = b = 1, σ = 3/2, s = 1, g_k = (k + 1)^{−3/2}, whose tails "
     "times n + 1 grow like 2√n" + W + "."),
    ("A_zero", "A c 0 = 1", "A c 0 = 0", "0 in place of 1: false at every c."),
    ("A_pascal", "= A (c - 1) (n + 1)", "= A (c + 1) (n + 1)",
     "A(c + 1, ·) in place of A(c − 1, ·): false at c = 1, n = 0, 0 against 2."),
    ("Bin_pascal", "= Bin a (c - 1)", "= Bin a (c + 1)",
     "c + 1 in place of c − 1: false at a = c = 1, coefficient 1: 0 against 2."),
    ("Dec.bin", "Dec R (1 - c.re)", "Dec R (2 - c.re)",
     "the class 2 − Re c in place of 1 − Re c: false at a = R = 1, c = 1/2, where A(1/2, n)(n + 1)^{3/2} grows" + W
     + "."),
    ("Ser.bin", "(fun t => (1 - t / a) ^ (-c))", "(fun t => (1 - t / a) ^ c)",
     "(1 − t/a)^c in place of (1 − t/a)^{−c}: false at a = c = 1, R = 1, t = 1/2, 2 against 1/2."),
    ("Ser.mul", "(fun t => F t * G t)", "(fun t => F t + G t)",
     "F + G in place of FG: false at R = 1, u = v = 1, F = G = 1, t = 0, 1 against 2."),
    ("Ser.coeff_eq", "p.coeff n = c n", "p.coeff n = c (n + 1)",
     "c_{n+1} in place of c_n: false at F = 1, c = (1, 0, 0, …), R = 1, n = 0, 1 against 0."),
    ("holo_ser_dec", "(hRR : R < R')", "(hRR : R ≤ R')",
     "R ≤ R′ in place of R < R′: false at R = R′ = 1, E = 1/(1 − t), whose coefficients are 1, not in the class "
     "σ = 1" + W + "."),
    ("Ser.boundary", "(hσ : 1 < σ)", "(hσ : 0 < σ)",
     "0 < σ in place of 1 < σ: false at R = b = 1, σ = 1/2, c_n = (−1)ⁿ(n + 1)^{−1/2}, F(t) = −Li_{1/2}(−t)/t "
     "(F(0) = 1), which is holomorphic near 1 with F(1) = η(1/2) ≈ 0.605, while Σ‖c_n‖ diverges, so the `tsum` "
     "is 0" + W + "."),
    ("not_int", "(h1 : x < 1)", "(h1 : x ≤ 1)", "x ≤ 1 in place of x < 1: false at x = 1, k = 1."),
    ("hc_sub", "(h1 : α.re < 1)", "(h1 : α.re ≤ 1)", "Re α ≤ 1 in place of Re α < 1: false at α = 1, j = m = 0."),
    ("one_sub_mem_slitPlane", "(h1 : z ≠ 1)", "(h1 : z ≠ -1)",
     "z ≠ −1 in place of z ≠ 1: false at z = 1, where 1 − z = 0 is not in the slit plane."),
    ("lam_cube", "(a / (a - b)) ^ 3", "(a / (a - b)) ^ 2",
     "the square in place of the cube: false at a = 1, b = −1, α = 0, (1/2)²·2³ = 2 against 1."),
    ("cube_identity", "3 * L ^ 2 * M", "2 * L ^ 2 * M",
     "2 in place of 3: false in ℚ at L = M = 1/2, Ua = Ub = Ba_i = Bb_i = Eps = Da = Db = 1, Sa = Sb = 0, 1 "
     "against 7/8" + W + "."),
    ("coeff_Bin", "= A c n * a⁻¹ ^ n", "= A c n * a ^ n", "aⁿ in place of a^{−n}: false at a = 2, c = 1, n = 1, "
     "1/2 against 2."),
    ("mk_coeff'", "mk (fun n => coeff n f) = f", "mk (fun n => coeff (n + 1) f) = f",
     "the shifted coefficients: false at f = 1, 0 against 1."),
    ("Dec.binP", "(hσ : σ ≤ 1 - c.re)", "(hσ : σ ≤ 2 - c.re)",
     "σ ≤ 2 − Re c in place of σ ≤ 1 − Re c: false at a = R = 1, c = 1/2, σ = 3/2" + W + "."),
    ("Dec.addP", "(fun n => coeff n (u + v))", "(fun n => coeff n (u * v))",
     "uv in place of u + v: false at " + U1 + ", v = u, where uv has coefficients n + 1" + W + "."),
    ("Dec.CmulP", "Dec R σ (fun n => coeff n (C k * u))", "Dec R (σ + 1) (fun n => coeff n (C k * u))",
     "the class σ + 1 in place of σ: false at " + U1 + ", k = 1" + W + "."),
    ("Dec.mkP", "Dec R σ (fun n => coeff n (mk g))", "Dec R (σ + 1) (fun n => coeff n (mk g))",
     "the class σ + 1 in place of σ: false at R = 1, σ = 0, g = 1" + W + "."),
    ("Ser.binP", "(fun t => (1 - t / a) ^ (-c))", "(fun t => (1 - t / a) ^ c)",
     "(1 − t/a)^c in place of (1 − t/a)^{−c}: false at a = c = 1, R = 1, t = 1/2, 2 against 1/2."),
    ("Dec.CpowP", "Dec R σ (fun n => coeff n (C k ^ j * u))", "Dec R (σ + 1) (fun n => coeff n (C k ^ j * u))",
     "the class σ + 1 in place of σ: false at " + U1 + ", k = 1, j = 0" + W + "."),
    ("Dec.three1P", "Dec R σ (fun n => coeff n (3 * C k ^ 2 * C l * u))",
     "Dec R (σ + 1) (fun n => coeff n (3 * C k ^ 2 * C l * u))",
     "the class σ + 1 in place of σ: false at " + U1 + ", k = l = 1" + W + "."),
    ("Dec.three2P", "Dec R σ (fun n => coeff n (3 * C k * C l ^ 2 * u))",
     "Dec R (σ + 1) (fun n => coeff n (3 * C k * C l ^ 2 * u))",
     "the class σ + 1 in place of σ: false at " + U1 + ", k = l = 1" + W + "."),
    ("coeff_of_identity", "x ^ 3 * u * coeff m Bb", "x ^ 2 * u * coeff m Bb",
     "x² in place of x³: false at T = 8, x = 2, u = 1, Bb = 1, y = 0, Rem = 0, m = 0, 8 against 4."),
    ("bound_of_identity", "(m : ℝ) ^ (-σ)", "(m : ℝ) ^ (-σ - 1)",
     "m^{−σ−1} in place of m^{−σ}: false at R = 1, σ = 0, T = Rem = 1/(1 − X), main = 0, where 1 ≤ K/m fails for "
     "m > K."),
    ("darboux", "((1 - b / a) ^ (-α) * E b", "((1 - a / b) ^ (-α) * E b",
     "(1 − a/b)^{−α} in place of (1 − b/a)^{−α} in b's term: false at a = 1, b = i, α = 1/2, E = 1, R = 1, "
     "R′ = 2, where the remainder times m^{3/2} grows like m" + W + "."),
]
MUTS_Q = [
    ("exists_log_ball", "f t ≠ 0", "f t ≠ 1",
     "f ≠ 1 in place of f ≠ 0: false at r = 1, f(t) = t − 1/2, c = log(1/2) + iπ, where f(1/2) = 0 and e^L is "
     "never 0."),
    ("eventuallyEq_of_exp", "(hz : f z = g z)", "(hz : (f z).re = (g z).re)",
     "equal real parts in place of f(z) = g(z): false at f = 2πi, g = 0, z = 0."),
    ("one_sub_div_mem_slitPlane", "(h : ‖t‖ < ‖a‖)", "(h : ‖t‖ ≤ ‖a‖)",
     "‖t‖ ≤ ‖a‖ in place of ‖t‖ < ‖a‖: false at t = a = 1, where 1 − t/a = 0."),
    ("eq_on_segment", "(hfg : f =ᶠ[𝓝 0] g)", "(hfg : f 0 = g 0)",
     "f(0) = g(0) in place of f = g near 0: false at W = ℂ, f(t) = t, g = 0, a = 1, u = 1/2."),
    ("tau_ne", "tau x 0 ≠ tau x (-1)", "tau x 0 ≠ (starRingEnd ℂ) (tau x (-1))",
     "the conjugate of τ₋₁ in place of τ₋₁: false at every x, since τ₀ = Φ − iπ/2 is the conjugate of "
     "τ₋₁ = Φ + iπ/2" + W + "."),
    ("w_factor", "(t - tau x 0) *", "(t - tau x 1) *",
     "τ₁ in place of τ₀: false at x = 1/2, t = 0, where w = 1 and the right side is τ₁/τ₀" + W + "."),
    ("differentiable_wq", "Differentiable ℂ (wq x)", "Differentiable ℂ (fun t => wq x t / t)",
     "wq/t in place of wq: false at x = 1/2, where wq(0) = 1/(τ₀τ₋₁) ≠ 0, so wq/t is unbounded near 0" + W + "."),
    ("ne_zero_of_factor", "(hd0 : d ≠ 0)", "(hd0 : d ≠ 1)",
     "d ≠ 1 in place of d ≠ 0: false at f = h = 0, a = d = 0."),
    ("wq_ne_zero", "l ≠ -1 → t ≠ tau x l", "l ≠ -1 → l ≠ 1 → t ≠ tau x l",
     "τ₁ allowed: false at x = 1/2, t = τ₁, where w(τ₁) = 0 and (τ₁ − τ₀)(τ₁ − τ₋₁) ≠ 0" + W + "."),
    ("wq_ne_zero_ball", "(ht : ‖t‖ < Real.pi)", "(ht : ‖t‖ < 2 * Real.pi)",
     "the disc of radius 2π in place of π: false at x = 1/2, t = τ₁, ‖τ₁‖ ≈ 4.74" + W + "."),
    ("q_ne_zero", "(ht : ‖t‖ < Real.pi)", "(ht : ‖t‖ ≤ Real.pi)",
     "‖t‖ ≤ π in place of ‖t‖ < π: false at t = iπ, where 1 − e^{−2iπ} = 0" + W + "."),
    ("const_of_ray", "G (tau x l) = hcl x s l", "G (tau x l) = hcl x s (l + 1)",
     "h_{ℓ+1} in place of h_ℓ: false at x = 1/2, s = 0, ℓ = 0, G(t) = (1 − t/τ₋₁)^{−1/2}E(t) with E from "
     "`exists_E`, which meets the hypotheses by `eq_on_segment`, and G(τ₀) = h₀ by `consts`, h₀ against h₁" + W + "."),
    ("re_alpha", "= (1 + s.re) / 2", "= 1 + s.re", "1 + Re s in place of (1 + Re s)/2: false at s = 0, 1/2 against 1."),
    ("exists_E", "(ball 0 Real.pi)", "(ball 0 (2 * Real.pi))",
     "the disc of radius 2π in place of π: false at x = 1/2, s = 0, where ‖τ₁‖ ≈ 4.74 < 2π and E continued along "
     "[0, τ₁) has modulus |eᵗ||w|^{−1/2}|1 − t/τ₀|^{1/2}|1 − t/τ₋₁|^{1/2}, unbounded at τ₁" + W + "."),
    ("consts", "= hcl x s 0 ∧", "= hcl x s (-1) ∧",
     "h₋₁ in place of h₀: false at x = 1/2, s = 0, where h₋₁ is the conjugate of h₀ and h₀ is not real" + W + "."),
    ("step_iii", "(((1 + s) / 2).re - 2)", "(((1 + s) / 2).re - 3)",
     "m^{Re α − 3} in place of m^{Re α − 2}: false at x = 1/2, s = 0, where the remainder times m^{5/2}|τ₀|^m grows "
     "like m" + W + "."),
    ("choose_eq_Gamma", "Complex.Gamma (c + m) /", "Complex.Gamma (c + m + 1) /",
     "Γ(c + m + 1) in place of Γ(c + m): false at c = m = 1, 1 against 2."),
    ("hcl_ne_zero", "hcl x s l ≠ 0", "hcl x s l ≠ 1",
     "≠ 1 in place of ≠ 0: false at x = 1/2, ℓ = 0 and the s at which the exponent of hcl, affine in s, "
     "vanishes" + W + "."),
    ("term_ne_zero", "(hs0 : -1 < s.re)", "(hs0 : -5 < s.re)",
     "−5 < Re s in place of −1 < Re s: false at s = −3, m = 2, where α = −1 and Γ(α + 2)/Γ(α) = α(α + 1) = 0 "
     "(in Mathlib Γ(−1) = 0 and 1/0 = 0)" + W + "."),
    ("norm_term_ge", "‖tau x l‖⁻¹ ^ m ≤", "‖tau x l‖⁻¹ ^ (m - 1) ≤",
     "‖τ_ℓ‖^{−(m−1)} in place of ‖τ_ℓ‖^{−m}: false at x = 1/2, s = 0, ℓ = 0, m = 1, k = 1/2, where ‖τ₀‖ ≈ 1.66 > 1"
     + W + "."),
    ("delta_bound", "K / (2 * k * hn) / m", "K / (2 * k * hn) / m ^ 2",
     "1/m² in place of 1/m: false at k = hn = r = K = E = 1, a = 2, m = 2, T = 2, 1/4 against 1/8."),
    ("hc_alpha", "(hs1 : s.re < 1)", "(hs1 : s.re < 3)",
     "Re s < 3 in place of Re s < 1: false at s = 1, m = 0, where α − 1 + m = 0."),
    ("step_iii_paper", "(tau x 0)⁻¹ ^ m * (1 + δ₀ m)", "(tau x 0)⁻¹ ^ (m + 1) * (1 + δ₀ m)",
     "τ₀^{−(m+1)} in place of τ₀^{−m}: false at x = 1/2, s = 0, where any such δ₀, δ₁ have max(|δ₀|, |δ₁|) above "
     "a positive constant" + W + "."),
    ("exists_series", "p 0", "p (tau x 0)",
     "a power series at τ₀ in place of 0: false at x = 1/2, s = 0, where |Hg| is unbounded near τ₀" + W + "."),
    ("uniq", "(huv : u ≠ v)", "(huv : u ≠ -v)",
     "u ≠ −v in place of u ≠ v: false at u = v = 1, d₀ = 1, d₁ = −1."),
    ("no_bound", "(hne : a ≠ b)", "(hne : a ≠ -b)",
     "a ≠ −b in place of a ≠ b: false at a = b = 1, d₀ = 1, d₁ = −1, g = 1, k = 1, e = 0, C = 0."),
    ("control_of", "(hd : d₀ ≠ 0 ∨ d₁ ≠ 0)", "(hd : d₀ ≠ 0 ∨ d₁ ≠ 1)",
     "d₁ ≠ 1 in place of d₁ ≠ 0: false at x = 1/2, s = 0, d₀ = d₁ = 0, G the formula of `step_iii`, g = A(α, ·), "
     "where `step_iii` gives the C" + W + "."),
    ("choose_shift", "= -(m / α) *", "= (m / α) *", "+m/α in place of −m/α: false at α = m = 1, −1 against 1."),
    ("exp_two_pi_ne_one", "(h1 : α.re < 1)", "(h1 : α.re ≤ 1)",
     "Re α ≤ 1 in place of Re α < 1: false at α = 1, e^{2πi} = 1."),
]
CTL = {"control_drop", "control_shift", "control_branch"}
CFG = [("zp", "DSS/DarbouxCoeff.lean", MUTS_P, "Darboux's theorem in general",
        "open Complex Filter Topology Set\nopen scoped Nat\n\nnoncomputable section\n\nnamespace DSS.DarbouxCoeff\n\n"
        "open DSS.Proposition4Euler (A choose_eq binom_hasSum summable_A)\n"
        "open Finset.HasAntidiagonal (antidiagonal)\n\n", "DSS.DarbouxCoeff"),
       ("zq", "DSS/DarbouxH.lean", MUTS_Q, "step (iii) of Proposition 4, Darboux's theorem for H",
        "open Complex Filter Topology Set Metric\n\nnoncomputable section\n\nnamespace DSS.DarbouxH\n\n"
        "open DSS.Proposition4\n\n", "DSS.DarbouxH")]
for (suf, path, muts, what, opens, nsp), nerr in zip(CFG, (int(a) for a in sys.argv[1:3])):
    src = open(path, encoding="utf-8").read()
    copied = set(src.split("\n"))
    n = len(muts)
    ctl = "; the controls are not copied" if suf == "zq" else ""
    para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in `%s` (%s, "
                         "FORMAL.md row 8%s). This file must NOT compile. From `lean/`:" % (n, path, what, ctl), 120)
    out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135%s.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135zp.py`, which copies each true theorem and changes only its
statement.
-/
""" % (para, suf, nerr)]
    out.append(opens)
    pos = {m[0]: block(src, m[0])[2] for m in muts}
    out += [mutate(src, *m) for m in sorted(muts, key=lambda m: pos[m[0]])]
    out.append("end %s\n" % nsp)
    names = [x for x in re.findall(r"\n(?:@\[simp\] )?(?:theorem|lemma) (\S+)", src) if x not in CTL]
    done = [m[0] for m in muts]
    assert len(done) == len(set(done)) and set(done) <= set(names), set(done) - set(names)
    text = "\n".join(out)
    long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]
    assert not long, long
    open("review/MustFail1135%s.lean" % suf, "w", encoding="utf-8").write(text)
    print("MustFail1135%s:" % suf, n, "mutations; not covered:", [x for x in names if x not in done])
