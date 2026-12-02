"""Part 4 of check_b2m.py (run by it with exec): the 38 witnesses of review/MustFail1135za.lean.

For each mutated statement, at the point its docstring names: its hypotheses hold and its conclusion fails, and the
true statement of DSS/FastEigenvaluesM.lean holds there (a check on this transcription). With --mutate=wit the true
statement is tested in place of the mutated one, so every witness must fail.

The scalar model (V = W = ℂ, every product the product of numbers, 1 = 1, ∂_θ = 0) is exact here, in sympy, with
Ring.inverse of a number or a matrix 0 when it is not invertible, and Lean's x / 0 = 0 in `lam`. Its 𝓕₁ and 𝓕₀
are Lean's F1 and F0 transcribed (F1 = rhs(1) − rhs(0) is checked symbolically), and its 𝒥 is the sympy Jacobian of
𝓕₁ at (p, −p, 1, c). The harmonic model is part 1's coefficient model, unmutated.
"""
import sympy as sp

WIT = 0
Q = sp.Rational
Xs = sp.Symbol("X")


def wit(name, hyp_mut, concl_mut, hyp_true, concl_true, detail):
    """Pass: the mutated statement fails here (hypotheses hold, conclusion fails) and the true one holds."""
    global WIT
    WIT += 1
    if MUT == "wit":
        ok = hyp_true and not concl_true
    else:
        ok = hyp_mut and not concl_mut and (not hyp_true or concl_true)
    check(ok, "%-26s %s" % (name, detail))


def rinv(a):
    return 0 if a == 0 else 1 / a


def rinvm(T):
    return sp.zeros(*T.shape) if T.det() == 0 else T.inv()


def cp(T):
    return sp.expand(T.charpoly(Xs).as_expr())


def same(a, b):
    return sp.expand(a - b) == 0


# ---- the scalar model, exact
ps, ms, bs, cs, ns, xs_, oms = sp.symbols("p m b c n x omega")


def rhs_s(n, x, om, p, m, b, c):
    A, B = x ** 2 - x * c, x ** 2 + x * c
    return (rinv(A) * ((n - 1) * c * (b - 1) * p - c * p + n * c * (p + m) / 2),
            rinv(B) * (-(n - 1) * c * (b - 1) * m + c * m - n * c * (p + m) / 2),
            rinv(x) * (b * (p * p + m * m) - (n - 1) * b * (b - 1)),
            rinv(x) * ((n - 1) * c * (b - 1)))


def rhs_sym(n):
    A, B = xs_ ** 2 - xs_ * cs, xs_ ** 2 + xs_ * cs
    p, m, b, c, x = ps, ms, bs, cs, xs_
    return sp.Matrix([((n - 1) * c * (b - 1) * p - c * p + n * c * (p + m) / 2) / A,
                      (-(n - 1) * c * (b - 1) * m + c * m - n * c * (p + m) / 2) / B,
                      (b * (p * p + m * m) - (n - 1) * b * (b - 1)) / x,
                      ((n - 1) * c * (b - 1)) / x])


def F1L(x, p, m, b, c):
    """Lean's F1, transcribed."""
    A, B = x ** 2 - x * c, x ** 2 + x * c
    return (rinv(A) * (c * (b - 1) * p + c * (p + m) / 2), rinv(B) * (-c * (b - 1) * m - c * (p + m) / 2),
            -rinv(x) * b * (b - 1), rinv(x) * c * (b - 1))


def F0L(x, p, m, b, c):
    """Lean's F0 with ∂_θ = 0, transcribed."""
    A, B = x ** 2 - x * c, x ** 2 + x * c
    return (rinv(A) * (-c * (b - 1) * p - c * p), rinv(B) * (c * (b - 1) * m + c * m),
            rinv(x) * (b * (p * p + m * m) + b * (b - 1)), -rinv(x) * c * (b - 1))


A_s, B_s = xs_ ** 2 - xs_ * cs, xs_ ** 2 + xs_ * cs
F1_sym = sp.Matrix([(cs * (bs - 1) * ps + cs * (ps + ms) / 2) / A_s, (-cs * (bs - 1) * ms - cs * (ps + ms) / 2) / B_s,
                    -bs * (bs - 1) / xs_, cs * (bs - 1) / xs_])
DF1_sym = F1_sym.jacobian([ps, ms, bs, cs])
check(sp.simplify(F1_sym - (rhs_sym(1) - rhs_sym(0))) == sp.zeros(4, 1),
      "scalar model: Lean's F1 is rhs(1) − rhs(0), symbolically (the 𝓕₁ that part 1 differentiates)")


def DF1(x, p, m, b, c):
    return DF1_sym.subs({xs_: x, ps: p, ms: m, bs: b, cs: c})


def Js(x, p, c):
    """𝒥: the derivative of 𝓕₁ at (p, −p, 1, c)."""
    return DF1(x, p, -p, 1, c)


def jacf(x, p, c, h, sb=-1):
    """The formula of jac_apply (sb = −1) or its mutation (sb = +1) in the scalar model."""
    A, B = x ** 2 - x * c, x ** 2 + x * c
    return sp.Matrix([rinv(A) * (c * h[2] * p + c * (h[0] + h[1]) / 2),
                      rinv(B) * (c * h[2] * p - c * (h[0] + h[1]) / 2),
                      sb * rinv(x) * h[2], rinv(x) * c * h[2]])


def lamU_s(x, c):
    return (rinv(x ** 2 - x * c) - rinv(x ** 2 + x * c)) * c / 2


def ell_s(x, p, c, h):
    return x * (h[0] + h[1]) + 2 * c * h[2] * p


one_, half_ = Q(1), Q(1, 2)

# charpoly_prod_of_snd, charpoly_prod_of_fst: the swap of ℚ²
Sw = sp.Matrix([[0, 1], [1, 0]])
blocks = cp(sp.Matrix([[Sw[0, 0]]])) * cp(sp.Matrix([[Sw[1, 1]]]))
wit("charpoly_prod_of_snd", Sw[1, 1] == 0, same(cp(Sw), blocks), Sw[0, 1] == 0, same(cp(Sw), blocks),
    "swap: %s against %s" % (cp(Sw), sp.expand(blocks)))
wit("charpoly_prod_of_fst", Sw[0, 0] == 0, same(cp(Sw), blocks), Sw[1, 0] == 0, same(cp(Sw), blocks),
    "swap: %s against %s" % (cp(Sw), sp.expand(blocks)))
# charpoly_of_eigenbasis: id on ℚ, d = 1; charpoly_smul_id: a = 1
Id1 = sp.Matrix([[1]])
wit("charpoly_of_eigenbasis", True, same(cp(Id1), Xs + 1), True, same(cp(Id1), Xs - 1), "X − 1 against X + 1")
wit("charpoly_smul_id", True, same(cp(Id1), Xs), True, same(cp(Id1), Xs - 1), "X − 1 against X")

# rhs_eqs, rhs_split: n = ω = 0, x = 1, Y = (1, 0, 1, 1/2)
n0, x0, Y0 = 0, one_, (one_, Q(0), one_, half_)
p, m, b, c = Y0
r = rhs_s(n0, x0, 0, *Y0)
A0, B0 = x0 ** 2 - x0 * c, x0 ** 2 + x0 * c
R1 = (n0 - 1) * c * (b - 1) * p - c * p + Q(n0, 2) * c * (p + m)
R2 = -(n0 - 1) * c * (b - 1) * m + c * m - Q(n0, 2) * c * (p + m)
e2 = x0 ** 2 * r[1] + x0 * c * r[1] == R2
e3 = x0 * r[2] == b * (p * p + m * m) - (n0 - 1) * b * (b - 1)
e4 = x0 * r[3] == (n0 - 1) * c * (b - 1)
hyp = x0 != 0 and A0 != 0 and B0 != 0
wit("rhs_eqs", hyp, (x0 ** 2 * r[0] + x0 * c * r[0] == R1) and e2 and e3 and e4, hyp,
    (x0 ** 2 * r[0] - x0 * c * r[0] == R1) and e2 and e3 and e4,
    "left %s against %s" % (x0 ** 2 * r[0] + x0 * c * r[0], R1))
F0v = F0L(x0, *Y0)
F1v = F1L(x0, *Y0)
wit("rhs_split", True, all(r[i] == n0 * F1v[i] - F0v[i] for i in range(4)), True,
    all(r[i] == n0 * F1v[i] + F0v[i] for i in range(4)), "𝓕₀'s first entry %s" % F0v[0])
# F1_slow: x = 1, p = 1, c = 1/2
wit("F1_slow", True, all(v == 0 for v in F1L(one_, one_, one_, one_, half_)), True,
    all(v == 0 for v in F1L(one_, one_, -one_, one_, half_)), "𝓕₁(1, 1, 1, 1/2) = %s" % (F1L(one_, one_, one_, one_, half_),))
# jac_apply: x = 1, p = 0, c = 1/2, h = (0, 0, 1, 0)
hb = sp.Matrix([0, 0, 1, 0])
Jhb = Js(one_, 0, half_) * hb
wit("jac_apply", True, Jhb == jacf(one_, 0, half_, hb, +1), True, Jhb == jacf(one_, 0, half_, hb),
    "𝒥h = %s" % list(Jhb))
# hasFDerivAt_F1: x = 2, p = 1, c = 1, at (p, p, 1, c)
x2 = Q(2)
Jform = sp.Matrix.hstack(*[jacf(x2, one_, one_, sp.Matrix([int(i == j) for i in range(4)])) for j in range(4)])
hyp = x2 ** 2 - x2 != 0 and x2 ** 2 + x2 != 0
wit("hasFDerivAt_F1", hyp, DF1(x2, 1, 1, 1, 1) == Jform, hyp, DF1(x2, 1, -1, 1, 1) == Jform,
    "∂𝓕₁/∂c at (1, 1, 1, 1): %s, jac's: %s" % (list(DF1(x2, 1, 1, 1, 1)[:, 3]), list(Jform[:, 3])))
# charpoly_jac: x = 1, p = c = 0
J00 = Js(one_, 0, 0)
lu0 = lamU_s(one_, 0)
wit("charpoly_jac", True, same(cp(J00), (Xs - lu0) * (Xs - 1) * Xs ** 2), True,
    same(cp(J00), (Xs - lu0) * (Xs + 1) * Xs ** 2), "%s" % sp.factor(cp(J00)))
# inverse_apply_cancel, apply_inverse_cancel: T = diag(1, 0), v = (1, 0)
T = sp.Matrix([[1, 0], [0, 0]])
v = sp.Matrix([1, 0])
wit("inverse_apply_cancel", T != sp.zeros(2, 2), rinvm(T) * (T * v) == v, T.det() != 0, rinvm(T) * (T * v) == v,
    "Ring.inverse T (T v) = %s" % list(rinvm(T) * (T * v)))
wit("apply_inverse_cancel", T != sp.zeros(2, 2), T * (rinvm(T) * v) == v, T.det() != 0, T * (rinvm(T) * v) == v,
    "T (Ring.inverse T v) = %s" % list(T * (rinvm(T) * v)))
# invA_C, invB_C, Meo_invA, Meo_invB: x = 1, c = 1/2, v = w = 1
A1, B1 = one_ - half_, one_ + half_
hyp = A1 != 0 and B1 != 0
wit("invA_C", hyp, rinv(A1) * half_ == rinv(A1) + 1, hyp, rinv(A1) * half_ == rinv(A1) - 1,
    "%s against %s" % (rinv(A1) * half_, rinv(A1) + 1))
wit("invB_C", hyp, rinv(B1) * half_ == 1 + rinv(B1), hyp, rinv(B1) * half_ == 1 - rinv(B1),
    "%s against %s" % (rinv(B1) * half_, 1 + rinv(B1)))
wit("Meo_invA", hyp, half_ * rinv(A1) == rinv(B1) * half_, hyp, half_ * rinv(A1) == rinv(A1) * half_,
    "%s against %s" % (half_ * rinv(A1), rinv(B1) * half_))
wit("Meo_invB", hyp, half_ * rinv(B1) == rinv(A1) * half_, hyp, half_ * rinv(B1) == rinv(B1) * half_,
    "%s against %s" % (half_ * rinv(B1), rinv(A1) * half_))
# ell_jac: x = 1, p = 0, c = 1/2, h = (1, 0, 0, 0)
J1 = Js(one_, 0, half_)
lu1 = lamU_s(one_, half_)
h = sp.Matrix([1, 0, 0, 0])
Jh = J1 * h
lb_ok = Jh[2] == -h[2]
wit("ell_jac", hyp, ell_s(1, 0, half_, Jh) == 2 * lu1 * ell_s(1, 0, half_, h) and lb_ok, hyp,
    ell_s(1, 0, half_, Jh) == lu1 * ell_s(1, 0, half_, h) and lb_ok,
    "%s against %s" % (ell_s(1, 0, half_, Jh), 2 * lu1 * ell_s(1, 0, half_, h)))


# jac_right: a = 1, β = 1, ν = κ = 1
def Yu_s(a, x=one_, c=half_):
    return sp.Matrix([(c * a + x * a) / 2, (c * a - x * a) / 2, 0, 0])


def Yb_s(be, x=one_, p=0, c=half_):
    return sp.Matrix([-c * be * p / x, -c * be * p / x, be, -c * be])


rest = J1 * Yb_s(1) == -Yb_s(1) and J1 * sp.Matrix([1, -1, 0, 1]) == sp.zeros(4, 1)
wit("jac_right", hyp, J1 * Yu_s(1) == Yu_s(1) and rest, hyp, J1 * Yu_s(1) == Yu_s(lu1) and rest,
    "𝒥 Y_u(1) = %s, Λ_u = %s" % (list(J1 * Yu_s(1)), lu1))
# lamU_injective: x = 1, c = 0
hyp0 = one_ != 0 and one_ ** 2 - one_ * 0 != 0 and one_ ** 2 + one_ * 0 != 0
wit("lamU_injective", hyp0, lamU_s(one_, 0) != 0, hyp0 and Q(0) != 0, lamU_s(one_, 0) != 0,
    "Λ_u = %s" % lamU_s(one_, 0))
# jac_eq_zero_iff, jac_sq_eq_zero: x = 1, p = 0, c = 1/2, h = (1, −1, 0, 0)
h = sp.Matrix([1, -1, 0, 0])
hyp = A1 != 0 and B1 != 0 and half_ != 0
z = J1 * h == sp.zeros(4, 1)
wit("jac_eq_zero_iff", hyp, z == (h[0] - h[1] == 0 and h[2] == 0), hyp, z == (h[0] + h[1] == 0 and h[2] == 0),
    "𝒥h = %s" % list(J1 * h))
hh = J1 * (J1 * h) == sp.zeros(4, 1)
wit("jac_sq_eq_zero", hyp and hh, h == sp.zeros(4, 1), hyp and hh, J1 * h == sp.zeros(4, 1), "h = %s" % list(h))
# isUnit_of_eigenbasis: T = 2 on ℂ, e = 1, d = 2
wit("isUnit_of_eigenbasis", True, rinv(Q(2)) == 2, True, rinv(Q(2)) == Q(1, 2), "1/2 against 2")


# lamU_of_eigenbasis, charpoly_jac_of_eigenbasis: x = 1, c = γ = 1/2, e = 1
def lam_l(x, g):
    d = x * (x ** 2 - g ** 2)
    return 0 if d == 0 else g ** 2 / d


hyp = one_ != half_ ** 2
wit("lamU_of_eigenbasis", hyp, lu1 == lam_l(one_, 2 * half_), hyp, lu1 == lam_l(one_, half_),
    "Λ_u = %s against lam 1 1 = %s" % (lu1, lam_l(one_, 2 * half_)))
wit("charpoly_jac_of_eigenbasis", hyp, same(cp(J1), (Xs + lu1) * (Xs + 1) * Xs ** 2), hyp,
    same(cp(J1), (Xs - lam_l(one_, half_)) * (Xs + 1) * Xs ** 2), "%s" % sp.factor(cp(J1)))

# ---- the harmonic model at M = 1 (part 1's coefficient model, unmutated)
p1 = {k: 0 for k in Od(1)}


def Jh1(x, c):
    return jacobian(lambda y: F1_coef(1, x, y, half=False), slow_point(1, p1, c))


xh = mp.mpf(1)
c12 = {0: mp.mpf(1) / 2}
Jc = Jh1(xh, c12)
evc = eigs(Jc)
nv1, nw1 = len(Od(1)), len(Ev(1))
true_list = [lam0(xh, mp.mpf(1) / 2)] * nv1 + [-1 / xh] * nw1 + [0] * (nv1 + nw1)
hC = xh ** 2 != mp.mpf(1) / 4 and all(vnorm([br(c12, {k: 1}, Od(1))[l] - (mp.mpf(1) / 2 if l == k else 0) for l in Od(1)]) == 0 for k in Od(1))
deg_true = nv1 + nw1 + (nv1 + nw1)
wit("charpoly_jac_const", hC, Jc.rows == nw1 + nw1 + nv1 + nw1, hC, Jc.rows == deg_true and match(evc, true_list) < TOL,
    "degree %d against %d" % (Jc.rows, nw1 + nw1 + nv1 + nw1))
wit("zero_mem_Ev", True, 1 in Ev(3), True, 0 in Ev(3), "Ev 3 = %s" % Ev(3))
# prodL_apply: S = {0}, T = U = {1}, a = b = 1
a_, b_ = {0: 1}, {1: 1}
lhs = br(a_, b_, [1])[1]
wit("prodL_apply", True, lhs == sum(a_.get(1 + nu, 0) * b_[nu] for nu in [1]), True,
    lhs == sum(a_.get(1 - nu, 0) * b_[nu] for nu in [1]), "[a b]₁ = %s" % lhs)
w0 = {k: 0 for k in Ev(1)}
onew = {k: (1 if k == 0 else 0) for k in Ev(1)}
r1w = br({0: 1}, w0, Ev(1))
wit("harm_one", True, r1w == onew, True, r1w == w0, "[1 · 0] = %s" % r1w)
# cmat_herm: M = 1, c = i
ci = {0: mp.mpc(0, 1)}
Chi = mp.matrix([[ci.get(mu - nu, 0) for nu in Od(1)] for mu in Od(1)])
herm = all(Chi[i, j] == mp.conj(Chi[j, i]) for i in range(2) for j in range(2))
wit("cmat_herm", True, herm, ci[0] == mp.conj(ci[0]), herm, "matrix diag(i, i)")
# harm_eig: M = 1, c = 1: [c e] = e for every e, γ = 1
g1, _ = herm_gammas(1, {0: mp.mpf(1)})
e1 = {-1: 1, 1: 0}
ce = br({0: mp.mpf(1)}, e1, Od(1))
wit("harm_eig", True, all(ce[k] == -g1[0] * e1[k] for k in Od(1)), True, all(ce[k] == g1[0] * e1[k] for k in Od(1)),
    "γ = %s, [c e] = e" % [mp.nstr(g, 3) for g in g1])
# injective_of_eigenbasis: T = diag(1, 0), d = (1, 0)
d_ = [1, 0]
wit("injective_of_eigenbasis", any(t != 0 for t in d_), T.det() != 0, all(t != 0 for t in d_), T.det() != 0,
    "det T = %s" % T.det())
# lemmaB2M: M = 1, x = 1, p = 0, c = 1/2
gl, _ = herm_gammas(1, c12)
hyp = all(abs(xh ** 2 - g ** 2) > 0 for g in gl)
deg_mut = nv1 + nv1 + (nv1 + nw1)
wit("lemmaB2M", hyp, Jc.rows == deg_mut, hyp, Jc.rows == deg_true and match(evc, true_list) < TOL,
    "degree %d against %d" % (Jc.rows, deg_mut))
# lemmaB2M_kernel: M = 1, x = 1, p = 0, c = 1 + 2 cos 2θ, h = (v, v, 0, 0), v = e^{−iθ} − e^{iθ}
cK = {0: mp.mpf(1), 2: mp.mpf(1), -2: mp.mpf(1)}
gK, _ = herm_gammas(1, cK)
JK = Jh1(xh, cK)
hK = [1, -1, 1, -1] + [0] * 6
zK = vnorm(matvec(JK, hK)) < TOL
hyp_m = all(abs(xh ** 2 - g ** 2) > 0 for g in gK) and any(abs(g) > TOL for g in gK)
hyp_t = all(abs(xh ** 2 - g ** 2) > 0 for g in gK) and all(abs(g) > TOL for g in gK)
du0 = all(hK[i] + hK[2 + i] == 0 for i in range(2)) and all(t == 0 for t in hK[4:7])
wit("lemmaB2M_kernel", hyp_m, zK == du0, hyp_t, zK == du0,
    "γ = %s, |𝒥h| %s, δu = %s" % ([mp.nstr(g, 3) for g in gK], mp.nstr(vnorm(matvec(JK, hK)), 2),
                                    [hK[i] + hK[2 + i] for i in range(2)]))
wit("card_Od_3", True, len(Od(3)) == 3, True, len(Od(3)) == 4, "Od 3 = %s" % Od(3))
wit("card_Ev_3", True, len(Ev(3)) == 4, True, len(Ev(3)) == 5, "Ev 3 = %s" % Ev(3))
wit("card_Od_1", True, len(Od(1)) == 1, True, len(Od(1)) == 2, "Od 1 = %s" % Od(1))
wit("card_Ev_1", True, len(Ev(1)) == 2, True, len(Ev(1)) == 3, "Ev 1 = %s" % Ev(1))
wit("mem_Ev_neg", True, (0 in Ev(3)) == (0 in Od(3)), True, (0 in Ev(3)) == (0 in Ev(3)), "k = 0")
print("  %d witnesses" % WIT)
check(WIT == 38, "38 witnesses, one per mutated statement")
