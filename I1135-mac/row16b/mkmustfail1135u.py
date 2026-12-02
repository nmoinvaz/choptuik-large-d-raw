"""Write review/MustFail1135u.lean and MustFail1135v.lean: each theorem of DSS/DigammaSeries.lean, DSS/DarbouxSigmaF.lean,
DSS/DarbouxSigmaC.lean and DSS/DarbouxSigmaB.lean (controls excepted) copied with one change to its statement, under
its own proof script. Run from lean/: python3 scratch1135/r16b/mkmustfail1135u.py N_ERRORS_U N_ERRORS_V
The points named in the docstrings are computed by scratch1135/r16b/witnesses.py (witnesses.log)."""
import re
import sys
import textwrap

STOP = re.compile(r"\n(?=\n|theorem |lemma |def |abbrev |local |/--|/-!|set_option |end )")


def block(src, name):
    m0 = re.compile(r"\n(theorem|lemma) %s " % re.escape(name)).search(src)
    i = m0.start(1)
    k = src.rfind("/--", 0, i) if src[:i].endswith("-/\n") else i  # the set_option may stand above the docstring
    m1 = re.search(r"\n(set_option [^\n]* in\n)$", src[:k])
    m = STOP.search(src, i + 1)
    return m1.group(1) if m1 else "", m0.group(1), src[i:m.start()]


def split(b):
    k = b.find(" :=")
    if k >= 0:
        return b[:k], b[k:]
    raise ValueError(b)


def mutate(src, name, old, new, doc):
    opt, kind, blk = block(src, name)
    stmt, body = split(blk)
    assert stmt.count(old) == 1, (name, old, stmt.count(old))
    b = (stmt.replace(old, new) + body).replace("%s %s " % (kind, name), "theorem wrong_%s " % name, 1)
    head, _, rest = b.partition("\n")
    if len(head) > 120 and " := " in head:
        p, q = head.split(" := ", 1)
        b = p + " :=\n  " + q + ("\n" + rest if rest else "")
    return "%s%s\n%s\n" % (opt, textwrap.fill("/-- %s -/" % doc, 120), b)


DIGAMMA = [
    ("lg_rec", "= lg x + Real.log x", "= lg x - Real.log x",
     "− log x in place of + log x: false at x = 2, where lg 3 = log 2 and lg 2 = 0."),
    ("rGamma_diff", "(hx : 0 < x)", "(hx : x ≤ 0)", "x ≤ 0 in place of 0 < x: false at x = 0, a pole of Γ."),
    ("lg_diff", "(hx : 0 < x)", "(hx : x ≤ 0)",
     "x ≤ 0 in place of 0 < x: false at x = 0, near which log Γ is unbounded."),
    ("lg_deriv_bounds", "Real.log (x - 1) ≤ deriv lg x", "Real.log x ≤ deriv lg x",
     "log x in place of log(x − 1) in the lower bound: false at x = 2, where ψ(2) = 1 − γ = 0.4228 < log 2 = 0.6931."),
    ("hasDerivAt_complex_of_real", "HasDerivAt f ↑g' s", "HasDerivAt f (2 * ↑g') s",
     "2g′ in place of g′: false at f = id, g = id, g′ = 1, since the derivative is unique."),
    ("ne_neg_nat", "(hz : 0 < z.re)", "(hz : 0 ≤ z.re)", "0 ≤ Re z in place of 0 < Re z: false at z = 0, m = 0."),
    ("digamma_ofReal", "deriv lg x", "deriv lg (x + 1)",
     "(log Γ)′(x + 1) in place of (log Γ)′(x): false at x = 1, where ψ(2) − ψ(1) = 1."),
    ("tendsto_ratio", "(𝓝 1)", "(𝓝 2)", "limit 2 in place of 1: false for every a, b, since the limit is unique."),
    ("tendsto_log_sub", "(𝓝 0)", "(𝓝 1)", "limit 1 in place of 0: false for every a, b, since the limit is unique."),
    ("tendsto_digamma_sub", "(𝓝 0)", "(𝓝 1)", "limit 1 in place of 0: false at x = 1, where the sequence is 0."),
    ("partial_sum", "- (digamma (z + N) - digamma (1 + N))", "+ (digamma (z + N) - digamma (1 + N))",
     "+ in place of − before the tail: false at z = 2, N = 1 (1/2 against 3/2)."),
    ("norm_term_le", "^ 2", "^ 3",
     "(n + 1)³ in place of (n + 1)²: false at z = 3, R = 3, c = 1, n = 9 (1/60 against 1/250)."),
    ("summable_sq", "+ 1) ^ 2)", "+ 1) ^ 1)", "exponent 1 in place of 2: false at K = 1, the harmonic series."),
    ("summable_term", "Summable (term z)", "Summable (fun n : ℕ => 1 / ((n : ℂ) + z))",
     "1/(n + z) in place of the compensated term: false at z = 1, the harmonic series."),
    ("isOpen_U", "IsOpen U", "IsClosed U",
     "closed in place of open: false, 0 lies in the closure of {Re z > 0} and not in the set."),
    ("digamma_diffOn", "digamma U", "digamma Set.univ",
     "all of ℂ in place of the right half-plane: false at the pole z = 0 of ψ."),
    ("series_diffOn", " U", " Set.univ",
     "all of ℂ in place of the right half-plane: false at z = 0, near which the series is ψ(z) − ψ(1) on Re z > 0 "
     "and so unbounded."),
    ("eq_real", "= digamma 1 + ∑'", "= digamma 1 - ∑'",
     "− in place of +: false at x = 2, where the series is ψ(2) − ψ(1) = 1."),
    ("hasSum_digamma", "(digamma z - digamma 1)", "(digamma z + digamma 1)",
     "ψ(z) + ψ(1) in place of ψ(z) − ψ(1): false at z = 1, where the sum is 0 and 2ψ(1) = −2γ."),
    ("hasSum_digamma_sub", "(digamma z - digamma w)", "(digamma w - digamma z)",
     "ψ(w) − ψ(z) in place of ψ(z) − ψ(w): false at z = 2, w = 1, where the sum is 1."),
]
FSUM = [
    ("Nj_eq", "^ 3 * NFx", "^ 2 * NFx",
     "j² in place of j³: false at w = 0, n = 0, where N(0, 2) = 216 = 8 · 27 and NFx(0, 1/2) = 27."),
    ("Dj_eq", "^ 5 * DFx", "^ 4 * DFx", "j⁴ in place of j⁵: false at w = 0, n = 0, where D(0, 2) = −1440i ≠ 0."),
    ("symF_ND", "= Nj w (n + 2 : ℕ)", "= 2 * Nj w (n + 2 : ℕ)",
     "2N in place of N: false at w = 0, n = 0, where N(0, 2) = 216."),
    ("sub_qc_ne", "(hc : c.re ≤ 2)", "(hc : c.re ≤ 4)",
     "Re c ≤ 4 in place of Re c ≤ 2: false at w = 0, n = 0, c = 4, where q_c = 2."),
    ("Dj_prod", "Dj w j = -64 * I *", "Dj w j = 64 * I *",
     "+64i in place of −64i: false at w = 0, j = 2, where D = −1440i ≠ 0."),
    ("pf_clear", "+ r4 * (a0 * a1 * a2 * a3))", "+ r4 * (a0 * a1 * a2 * a4))",
     "a₄ in place of a₃ in the last product: false at a₃ = 2, the other a = 1, r₄ = 1, the other r = 0, K = 1 "
     "(2 against 1)."),
    ("Nj_pf", "Nj w j = -64 * I *", "Nj w j = 64 * I *",
     "+64i in place of −64i: false at w = 0, j = 2, where N = 216."),
    ("symF_pf", "= PF w", "= -PF w", "−PF in place of PF: false at w = 0, n = 0, where F(0, 2) = 3i/20."),
    ("rc_sum", "= 0", "= 1", "1 in place of 0: false for every w."),
    ("hasSum_pole", "(r * (Complex.digamma J - Complex.digamma (J - q)))",
     "(r * (Complex.digamma (J - q) - Complex.digamma J))",
     "ψ(J − q) − ψ(J) in place of ψ(J) − ψ(J − q): false at r = 1, q = −1, J = 1, where the sum is −1."),
    ("re_J_sub", "(hJ : 2 ≤ J)", "(hJ : 1 ≤ J)",
     "1 ≤ J in place of 2 ≤ J: false at J = 1, c = 2, where Re(J − q_c) = 0 (`control_J_one`)."),
    ("hasSum_F", "(-(rc w (-2) 24", "((rc w (-2) 24",
     "no minus sign: false at w = 0, J = 2, where the sum Σ_{j≥2} F(0, j) = 0.4412i is not 0."),
]
CTAIL = [
    ("pabs_nonneg", "0 ≤ pabs", "0 < pabs", "0 < in place of 0 ≤: false at cs = [], where the sum is 0."),
    ("norm_peval_le", "(hu : ‖u‖ ≤ W)", "(hu : ‖u‖ ≤ W + 1)",
     "‖u‖ ≤ W + 1 in place of ‖u‖ ≤ W: false at cs = [0, 1], u = 1, W = 0 (1 against 0)."),
    ("pabs2_nonneg", "0 ≤ pabs2", "0 < pabs2", "0 < in place of 0 ≤: false at rs = []."),
    ("norm_peval2_le", "(hx : ‖x‖ ≤ X)", "(hx : ‖x‖ ≤ X + 1)",
     "‖x‖ ≤ X + 1 in place of ‖x‖ ≤ X: false at rs = [[0], [1]], u = W = 0, x = 1, X = 0 (1 against 0)."),
    ("ne_of_eq'", ": a ≠ 0", ": a ≠ 1", "a ≠ 1 in place of a ≠ 0: false at a = b = 1."),
    ("Q1r_eq", "= A1 u m * phD u m / (B1 u m * phN u m)", "= -(A1 u m * phD u m / (B1 u m * phN u m))",
     "the negative of the right side: false at u = 1, m = 10, where Q1r = 0.2621."),
    ("G2r_eq", "m ^ 10 *", "m ^ 9 *", "m⁹ in place of m¹⁰: false at u = 1, m = 10, where G2r = 0.04715 ≠ 0."),
    ("NGu_x", "^ 3 * NGx", "^ 2 * NGx",
     "j² in place of j³: false at w = 0, n = 0, where NGu(0, 2) = −216 and NGx(0, 1/2) = −27."),
    ("DGu_x", "^ 5 * DGx", "^ 4 * DGx", "j⁴ in place of j⁵: false at w = 0, n = 0, where DGu(0, 2) = 2880i ≠ 0."),
    ("symG_u", "= NGu (I * w) ((n + 2 : ℕ) : ℂ) / DGu (I * w) ((n + 2 : ℕ) : ℂ)",
     "= -(NGu (I * w) ((n + 2 : ℕ) : ℂ) / DGu (I * w) ((n + 2 : ℕ) : ℂ))",
     "the negative of the right side: false at w = 1, n = 0, where NGu(i, 2) = −197 − 61i ≠ 0."),
    ("phi_u", "ph (I * w) k", "ph (-I * w) k",
     "u = −iω in place of iω: false at w = 1, k = 0 (−1.8 − 0.6i against −1.8 + 0.6i)."),
    ("Q_u", "= I / 8 * Qr", "= -I / 8 * Qr",
     "−i/8 in place of i/8: false at w = 1, k = 2, where Qr(i, 2) = −0.6246 + 0.1529i."),
    ("cast_pred", "(hk : 1 ≤ k)", "(hk : 0 ≤ k)",
     "0 ≤ k in place of 1 ≤ k: false at k = 0, where ℕ subtraction gives 0 and not −1."),
    ("Q1_u", "= I / 8 * Q1r", "= -I / 8 * Q1r",
     "−i/8 in place of i/8: false at w = 1, k = 3, where Q1r(i, 3) = 0.2377 − 0.2582i."),
    ("G2_u", "= I / 8 * G2r", "= -I / 8 * G2r",
     "−i/8 in place of i/8: false at w = 1, k = 4, where G2r(i, 4) = 0.1967 + 0.0126i."),
    ("jphi_tendsto", "(𝓝 (-2 * I * w))", "(𝓝 (2 * I * w))",
     "+2iω in place of −2iω: false at w = 1, since the limit is unique."),
    ("jQ_tendsto", "((n + 2 : ℕ) : ℂ) * Q w (n + 2)", "((n + 2 : ℕ) : ℂ) ^ 2 * Q w (n + 2)",
     "j² Q_j in place of j Q_j: false at w = 1, where j Q_j tends to (i/8)(−u² − 5u − 7)/(4u) = (i/8)(−1.25 + 1.5i) "
     "≠ 0 at u = i, so j² Q_j diverges."),
    ("Q1_tendsto", "(𝓝 0)", "(𝓝 1)", "limit 1 in place of 0: false for every w ≠ 0, since the limit is unique."),
    ("sbp2_tail", "- rho w (J + 1) * Q1 w (J + 1)", "+ rho w (J + 1) * Q1 w (J + 1)",
     "+ρQ⁽¹⁾ in place of −ρQ⁽¹⁾: false at w = 0.7, J = 2, where |ρ₃| = 1 and |Q⁽¹⁾₃| = 0.1057 (the check's "
     "`--mutate=sbp2`)."),
    ("DLX_pos", "0 < DLX", "DLX < 0", "DLX < 0 in place of 0 < DLX: false, every factor of DLX is positive."),
    ("pabs2_le", "≤ PB", "≤ PB - 1",
     "PB − 1 in place of PB: false, the left side is 9419820.927 and PB − 1 = 9419820.1."),
    ("norm_row0", "≤ 16384 * S", "≤ 16384 * 20",
     "20 in place of S = 20.93: false at w = 387/100, where |u² + 5u + 7| = 20.9297."),
    ("norm_N2x", "≤ 16384 * S + 1 / 802 * PB", "≤ 16384 * 20",
     "16384 · 20 in place of 16384 S + PB/802: false at w = 387/100, x = 0, where N2x is the row-0 polynomial, of "
     "size 16384 · 20.9297."),
    ("re_le_norm'", "a ≤ ‖z‖", "a ≤ z.im", "Im z in place of ‖z‖: false at z = 1, a = 1."),
    ("D2_ge", "(j : ℝ) ^ 12 * DLX", "(j : ℝ) ^ 13 * DLX",
     "j¹³ in place of j¹²: false at w = 189/50, j = 802 (1.047e44 against |D2| = 1.308e41)."),
    ("G2_le", "1 / 40 / (j : ℝ) ^ 2", "1 / 40 / (j : ℝ) ^ 3",
     "1/j³ in place of 1/j²: false at w = 189/50, j = 802, where j²|G⁽²⁾_j| = 0.0221 > 1/(40 · 802)."),
    ("tele", "(1 / ((J + 1 : ℕ) : ℝ))", "(1 / ((J + 2 : ℕ) : ℝ))",
     "1/(J + 2) in place of 1/(J + 1): false at J = 0, where the sum is 1."),
    ("tail_le", "Summable (fun i => rho w (J + 2 + i) * G2 w (J + 2 + i))",
     "Summable (fun i => rho w (J + 2 + i) * Q w (J + 2 + i))",
     "Q in place of G⁽²⁾ in the summability claim: false at w = 189/50, J = 800, since |ρ_j| = 1 and j Q_j tends to "
     "a nonzero limit, so Σ |ρ_j Q_j| diverges, and a summable series in ℂ is absolutely summable."),
    ("sum_rhoG", "- rho w (J + 1) * Q1 w (J + 1) + ∑'", "+ rho w (J + 1) * Q1 w (J + 1) + ∑'",
     "+ρQ⁽¹⁾ in place of −ρQ⁽¹⁾: false at w = 189/50, J = 800, since the limit is unique and "
     "|Q⁽¹⁾₈₀₁| = 2.763e-5."),
    ("sum_rhoG_omega", "- rho (c * DSS.Route3.ω) (J + 1) * Q1", "+ rho (c * DSS.Route3.ω) (J + 1) * Q1",
     "+ρQ⁽¹⁾ in place of −ρQ⁽¹⁾: false at c = 1, J = 800, where |Q⁽¹⁾₈₀₁| = 2.744e-5 at ω∞."),
]
BREST = [
    ("t_zero", "= 1", "= 2", "2 in place of 1: false, T₀ = 1."),
    ("t_nonneg", "0 ≤ t w l", "1 ≤ t w l", "1 ≤ in place of 0 ≤: false at w = 0, l = 1, where t₁ = 1/2."),
    ("norm_d1p", "= t w l", "= 2 * t w l", "2t in place of t: false at l = 0, where ‖d̃¹₀‖ = t₀ = 1."),
    ("norm_d1m", "= t w l", "= 2 * t w l", "2t in place of t: false at l = 0, where ‖d̃¹₀‖ = t₀ = 1."),
    ("norm_lin", "(hl : |lam| = 1)", "(hl : |lam| ≤ 2)",
     "|λ| ≤ 2 in place of |λ| = 1: false at l = 0, λ = 2, w = 1 (√5 against 2)."),
    ("norm_s1p", "(2 * l + 1 + |w|)", "(2 * l + |w|)",
     "2l + |ω| in place of 2l + 1 + |ω|: false at w = 0, l = 0 (1 against 0)."),
    ("norm_s1m", "(2 * l + 1 + |w|)", "(2 * l + |w|)",
     "2l + |ω| in place of 2l + 1 + |ω|: false at w = 0, l = 0 (1 against 0)."),
    ("norm_cj_le", "≤ 1 / 2 + |w|", "≤ 1 / 4 + |w|", "1/4 in place of 1/2: false at w = 0, j = 1, where c_j = 1/2."),
    ("t_prod_le_k", "t w l * t w (n - l) ≤ t w k * t w (n - k)", "t w k * t w (n - k) ≤ t w l * t w (n - l)",
     "the sides swapped: false at w = 0, k = 1, l = 2, n = 4 (t₁t₃ = 15/16 against t₂² = 9/16)."),
    ("lapse", "(2 + t w 1) * t w n", "(2 * t w 1) * t w n",
     "2t₁ in place of 2 + t₁: false at w = 0, n = 1 (1 against 1/2)."),
    ("norm_8", "= 8 * ((n : ℝ) + 1)", "= 8 * (n : ℝ)", "8n in place of 8(n + 1): false at n = 0."),
    ("norm_g0_le", "2 * ((2 + t w 1) * t w n)", "((2 + t w 1) * t w n)",
     "no factor 2: false at w = 0, n = 1 (|g⁰₂| = 1/8 against 5/64)."),
    ("norm_g2_le", "≤ (2 + t w 1) * t w n / (8", "≤ t w n / (8",
     "no factor 2 + t₁: false at w = 0, n = 1 (|g²₂| = 1/16 against 1/32)."),
    ("norm_g_le", "/ i", "/ i ^ 2", "1/i² in place of 1/i: false at w = 0, i = 2 (3/16 against 15/128)."),
    ("ss_term", "((2 * l + 1 + |w|) * t w l)", "((2 * l + |w|) * t w l)",
     "2l + |ω| in place of 2l + 1 + |ω|: false at w = 0, i = 1, l = 0 (3/8 against 0)."),
    ("sd_term", "/ i * t w l", "/ i * t w l / 4", "a factor 1/4: false at w = 0, i = 1, l = 0 (3/8 against 15/64)."),
    ("T_eq", "DSS.Route3.T w lam l", "DSS.Route3.T w lam (l + 1)",
     "T_{l+1} in place of T_l: false at w = 0, λ = 1, l = 0 (1 against 1/2)."),
    ("t_eq", "DSS.Route3.t w l", "DSS.Route3.t w (l + 1)",
     "t_{l+1} in place of t_l: false at w = 0, l = 0 (1 against 1/2)."),
    ("t_le_ratio", "^ (k + 1)", "^ (k + 2)",
     "x^{k+2} in place of x^{k+1}: false at w = 0, j = 2, k = 0, where the true bound is an equality "
     "(3/4 against 3/8)."),
    ("gam_pos", "0 < gam", "1 < gam", "1 < γ in place of 0 < γ: false at w = 0, where γ = 15/16."),
    ("iv_pos", "(hx1 : x ≤ 1 / 10)", "(hx1 : x ≤ 1)",
     "x ≤ 1 in place of x ≤ 1/10: false at x = 1, k = 2, where inv(1, 2) = −8/3."),
    ("ss_piece", "((2 * l + 1 + |w|) * B2)", "((2 * l + |w|) * B2)",
     "2l + |ω| in place of 2l + 1 + |ω|: false at w = 0, i = 1, l = 0, B₁ = B₂ = 1 (3/8 against 0)."),
    ("sd_piece", "/ i * B2", "/ i * B2 / 4",
     "a factor 1/4: false at w = 0, i = 1, l = 0, B₁ = B₂ = 1 (3/8 against 15/64)."),
    ("SsR_le", "^ 3 * PA", "^ 30 * PA", "x³⁰ in place of x³: false at w = 0, j = 10 (12179 against 1.7e-23)."),
    ("SdR_le", "^ 3 * PB", "^ 30 * PB", "x³⁰ in place of x³: false at w = 0, j = 10 (6090 against 7.9e-24)."),
    ("norm_8'", "= 8 * ((j : ℝ) + 1)", "= 8 * (j : ℝ)", "8j in place of 8(j + 1): false at j = 0."),
    ("C_le", "^ 3 * PC", "^ 30 * PC", "x³⁰ in place of x³: false at w = 0, j = 10 (2937 against 3.7e-24)."),
    ("rest_le", "^ 3 * Bx", "^ 30 * Bx",
     "x³⁰ in place of x³: false at ω = ω∞, j = 800, where j³‖r_j/T_{j+1}‖ = 4.332."),
    ("invk_le'", "iv x k ≤ IX X k", "IX X k ≤ iv x k",
     "the sides swapped: false at x = 0, X = 1/10, k = 1 (20/19 against 1)."),
    ("Bx_le_BHi", "≤ BHi OM T1 T2 T3 X", "≤ BHi OM T1 T2 T3 X / 2",
     "half the upper end: false with every argument 0, where Bx = BHi = 3/8."),
    ("BHi_800", "≤ 1103 / 10", "≤ 100", "100 in place of 110.3: false, BHi > 110.2 (`control_BHi_1102`)."),
    ("C3", "≤ 1103 / 10 / (j : ℝ) ^ 3", "≤ 1 / (j : ℝ) ^ 3",
     "1 in place of 110.3: false at j = 800, where j³‖r_j/T_{j+1}‖ = 4.332."),
    ("inv_cube_le", "1 / (j : ℝ) ^ 3 ≤", "1 / (j : ℝ) ^ 2 ≤",
     "1/j² in place of 1/j³: false at j = 3 (1/9 against 5/72)."),
    ("sum_inv_cube", "((J : ℝ) - 1) ^ 2)", "(J : ℝ) ^ 2)",
     "J in place of J − 1: false at J = 2, N = 4 (1/8 + 1/27 against 1/8)."),
    ("rest_sum", "/ (2 * ((J : ℝ) - 1) ^ 2)", "/ ((J : ℝ) - 1) ^ 4",
     "(J − 1)⁴ in place of 2(J − 1)²: false at J = 800, N = 801 (8.46e-9 against 2.71e-10)."),
    ("rest_tsum", "/ (2 * ((J : ℝ) - 1) ^ 2)", "/ ((J : ℝ) - 1) ^ 4",
     "(J − 1)⁴ in place of 2(J − 1)²: false at J = 800, where the first term alone is 8.46e-9 > 2.71e-10."),
    ("t_one_zero", "= 1 / 2", "= 1 / 4", "1/4 in place of 1/2: false, t₁ = 1/2 at ω = 0."),
]
SECTIONS = [
    ("DSS/DigammaSeries.lean", "DSS.DigammaSeries", "Complex Filter Topology Set Finset", "", DIGAMMA),
    ("DSS/DarbouxSigmaF.lean", "DSS.DarbouxSigmaF", "Complex Finset DSS.Route3Cancel DSS.DarbouxSigma", "", FSUM),
    ("DSS/DarbouxSigmaC.lean", "DSS.DarbouxSigmaC", "Complex Filter Topology Finset DSS.Route3Cancel DSS.DarbouxSigma",
     "", CTAIL),
    ("DSS/DarbouxSigmaB.lean", "DSS.DarbouxSigmaB", "Complex Finset DSS.Route3Cancel DSS.DarbouxSigma",
     'local notation "iv" => DSS.Route3.invk\n', BREST),
]
# Lean's frontend stops at 100 errors (`maxErrors`, a command-line option only), so the breaks go in two files.
PARTS = [("u", SECTIONS[:3], "the digamma series, the closed form of the F sum and the bound C₂ = 1/40 on the G⁽²⁾ tail",
          "`DSS/DigammaSeries.lean`, `DSS/DarbouxSigmaF.lean` and `DSS/DarbouxSigmaC.lean`"),
         ("v", SECTIONS[3:], "the bound C₃ = 110.3 on the rest", "`DSS/DarbouxSigmaB.lean`")]
copied = set()
for path, *_ in SECTIONS:
    copied |= set(open(path, encoding="utf-8").read().split("\n"))
missing = []
for (suf, secs, what, files), nerr in zip(PARTS, sys.argv[1:3]):
    n = sum(len(s[4]) for s in secs)
    para = textwrap.fill("#1135: %d mutated statements under the proof scripts of the true ones in %s (row 16 part B of "
                         "proof/FORMAL.md, §6 of paper/physics: %s; the controls are not copied). This file must NOT "
                         "compile. From `lean/`:" % (n, files, what), 120)
    out = ["import DSS\n", """/-!
%s

    lake env lean review/MustFail1135%s.lean      -- exit 1, with %d errors (a script can fail at several steps)

It shows that those proof scripts do not close a false goal. Each mutated statement is false at the point its
docstring names. Made by the scratch script `mkmustfail1135u.py`, which copies each true theorem and
changes only its statement.
-/
""" % (para, suf, int(nerr))]
    for path, ns, opens, extra, groups in secs:
        src = open(path, encoding="utf-8").read()
        out.append("namespace %s\n\nopen %s\n\nnoncomputable section\n\n%s" % (ns, opens, extra))
        out += [mutate(src, *m) for m in groups]
        out.append("end\n\nend %s\n" % ns)
        names = re.findall(r"\n(?:theorem|lemma) (\S+)", src)
        done = {m[0] for m in groups}
        missing += [x for x in names if not x.startswith("control_") and x not in done]
        assert done <= set(names), done - set(names)
    text = "\n".join(out)
    long = [l for l in text.split("\n") if len(l) > 120 and l not in copied]  # proof lines are copied as they stand
    assert not long, long
    open("review/MustFail1135%s.lean" % suf, "w", encoding="utf-8").write(text)
    print("MustFail1135%s:" % suf, n, "mutations")
print("not covered:", missing)
