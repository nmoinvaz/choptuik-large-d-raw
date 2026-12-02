"""Part 3 of check_kappa.py (run by it with exec): the 38 witnesses of review/MustFail1135z.lean.

For each mutated statement, at the point its docstring names: its hypotheses hold and its conclusion fails, and the
true statement of DSS/LemmaB51Kappa.lean holds there (a check on this transcription). With --mutate=wit the true
statement is tested in place of the mutated one, so every witness must fail.

Lean's conventions are kept: x / 0 = 0, log 0 = 0, 0 ^ y = 0 for y ≠ 0 and 0 ^ 0 = 1, principal log (arg in (−π, π]).
"""
mp.mp.dps = 40
TOL = mp.mpf(10) ** -30
WIT = 0


def ldiv(a, b):
    return 0 if b == 0 else a / b


def clog(z):
    return mp.mpc(0) if z == 0 else mp.log(z)


def cpow(x, y):
    if x == 0:
        return mp.mpc(1) if y == 0 else mp.mpc(0)
    return mp.exp(clog(x) * y)


def eq(a, b):
    return abs(a - b) <= TOL * max(1, abs(a), abs(b))


I_ = mp.mpc(0, 1)
PI = mp.pi


def yfac(x):
    return ldiv(-2 * x ** 2, x ** 2 - 1)


def sfac(n, x):
    return ldiv(-2 * mp.sqrt(n) * x, x ** 2 - 1)


def PhiC(z):
    return clog(z) - clog(1 - z ** 2) / 2


def wC(z):
    return -clog(1 - ldiv(1, z ** 2)) / 2


def Gy(n, a, mu, om, th, P, x):
    L = clog(1 - x ** 2)
    return mp.exp(-(n * PhiC(x))) * yfac(x) * mp.exp(I_ * mu * (th - om * L)) * mp.exp(a * L) * mp.exp(P)


def Gs(n, a, mu, om, th, P, x):
    L = clog(1 - x ** 2)
    return mp.exp(-(n * PhiC(x))) * sfac(n, x) * mp.exp(I_ * mu * (th - om * L)) * mp.exp(a * L) * mp.exp(P)


def Yin(a, mu, om, th, P, xi):
    return (mp.exp(-ldiv(1, 2 * xi ** 2)) * cpow(xi ** 2, a) * mp.exp(P)
            * mp.exp(I_ * mu * (th - 2 * om * clog(xi))))


def kappa(s, n, a, mu, om):
    return (-2 * mp.exp(-(s * (n * PI / 2 * I_))) * mp.exp(-(s * (PI * a * I_))) * cpow(mp.mpf(n), a - I_ * mu * om)
            * mp.exp(-(s * (PI * mu * om))))


def bound(n, xi, c):
    r4 = n * abs(xi) ** 4
    return 1 / r4 + 3 * abs(c) / (n * abs(xi) ** 2) * (1 + 1 / r4)


def in_slit(z):
    return z.real > 0 or z.imag != 0


def in_V(z):
    return in_slit(z) and in_slit(1 - z ** 2)


# G0: q = 1 + cos, Π = sin, p = cos, a = ω = 1 (so q = a + ω p and Π' = p)
def q0(y):
    return 1 + mp.cos(y)


def Pi0(y):
    return mp.sin(y)


def amp(q, Pi, mu, om, th, x):
    t0 = th - om * mp.log(1 - x ** 2)
    itg = mp.quad(lambda t: 2 * t * q(t0 + om * mp.log(1 - t ** 2)) / (1 - t ** 2), [0, x])
    return mp.exp(I_ * mu * t0) * mp.exp(Pi(t0)) * (x / (1 - x)) * mp.exp(-itg)


def yout(n, q, Pi, mu, om, th, x):
    A = amp(q, Pi, mu, om, th, x)
    return mp.exp(-(n * (mp.log(x) - mp.log(1 - x ** 2) / 2))) * (A - (1 - x) / (1 + x) * A)


def sout(n, q, Pi, mu, om, th, x):
    A = amp(q, Pi, mu, om, th, x)
    return mp.sqrt(n) * mp.exp(-(n * (mp.log(x) - mp.log(1 - x ** 2) / 2))) * (A + (1 - x) / (1 + x) * A)


def wit(name, hyp_mut, concl_mut, hyp_true, concl_true, detail):
    """Pass: the mutated statement fails here (hypotheses hold, conclusion fails) and the true one holds."""
    global WIT
    WIT += 1
    if MUT == "wit":
        ok = hyp_true and not concl_true
    else:
        ok = hyp_mut and not concl_mut and (not hyp_true or concl_true)
    check(ok, "%-20s %s" % (name, detail))


def gap(a, b):
    return mp.nstr(abs(a - b), 3)


# sq_sub_one_ne, x = 2
x = mp.mpc(2)
wit("sq_sub_one_ne", x != 1 and x != -1, x ** 2 - 4 != 0, x != 1 and x != -1, x ** 2 - 1 != 0, "x² − 4 = 0 at x = 2")
# fast_y, x = 2
lm, lt = x / (1 - x) * (1 + (1 - x) / (1 + x)), x / (1 - x) * (1 - (1 - x) / (1 + x))
wit("fast_y", True, eq(lm, yfac(x)), True, eq(lt, yfac(x)),
    "A + B: %s, yfac 2: %s" % (mp.nstr(lm.real, 6), mp.nstr(yfac(x).real, 6)))
# fast_sigma, n = 1, x = 2
lm, lt = mp.sqrt(1) * (x / (1 - x) * (1 - (1 - x) / (1 + x))), mp.sqrt(1) * (x / (1 - x) * (1 + (1 - x) / (1 + x)))
wit("fast_sigma", True, eq(lm, sfac(1, x)), True, eq(lt, sfac(1, x)),
    "A − B: %s, sfac 1 2: %s" % (mp.nstr(lm.real, 6), mp.nstr(sfac(1, x).real, 6)))
# yfac_eq, x = 2, m = 4
m = mp.mpc(4)
h = eq(x ** 2, m) and m != 0 and m != 1
wit("yfac_eq", h, eq(yfac(x), 2 / (1 - 1 / m)), h, eq(yfac(x), -2 / (1 - 1 / m)), "yfac 2 = −8/3, 2(1 − 1/4)⁻¹ = 8/3")
# yfac_hasSum, x = 2, m = 4
sm = mp.nsum(lambda k: -2 * (1 / m) ** (k + 1), [0, mp.inf])
st = mp.nsum(lambda k: -2 * (1 / m) ** k, [0, mp.inf])
h = eq(x ** 2, m) and abs(m) > 1
wit("yfac_hasSum", h, eq(sm, yfac(x)), h, eq(st, yfac(x)),
    "Σ_{k≥0} −2 m^{−k−1} = %s, yfac 2 = %s" % (mp.nstr(sm.real, 6), mp.nstr(yfac(x).real, 6)))
# yfac_sub_le, x = 2, m = 4
lhs = abs(yfac(x) + 2 * (1 + 1 / m))
h = eq(x ** 2, m) and abs(m) >= 2
wit("yfac_sub_le", h, lhs <= 4 * abs(1 / m) ** 3, h, lhs <= 4 * abs(1 / m) ** 2,
    "left %s, 4/4³ = %s" % (mp.nstr(lhs, 6), mp.nstr(4 * abs(1 / m) ** 3, 6)))
# log_eq_of_exp_eq, u = 1, v = 2πi
u, v = mp.mpc(1), mp.mpc(0, 2 * PI)
hb = abs(mp.arg(u) - v.imag)
wit("log_eq_of_exp_eq", eq(mp.exp(v), u) and hb < 3 * PI, eq(clog(u), v), eq(mp.exp(v), u) and hb < 2 * PI,
    eq(clog(u), v), "exp(2πi) = 1, |arg 1 − 2π| = 2π, log 1 = 0 ≠ 2πi")
# ne_zero_of_re_pos, ξ = 0
xi = mp.mpc(0)
wit("ne_zero_of_re_pos", xi.real >= 0, xi != 0, xi.real > 0, xi != 0, "Re 0 ≥ 0 and ξ = 0")
# log_sq, ξ = −i
xi = mp.mpc(0, -1)
wit("log_sq", xi.real >= 0, eq(clog(xi ** 2), 2 * clog(xi)), xi.real > 0, eq(clog(xi ** 2), 2 * clog(xi)),
    "log((−i)²) = %s, 2 log(−i) = %s" % (mp.nstr(clog(xi ** 2), 6), mp.nstr(2 * clog(xi), 6)))
# norm_t, n = 1, ξ = 2
n, xi = mp.mpf(1), mp.mpc(2)
lhs = abs(ldiv(1, n * xi ** 2))
wit("norm_t", n > 0, eq(lhs, 1 / (n * abs(xi))), n > 0, eq(lhs, 1 / (n * abs(xi) ** 2)), "1/4 against 1/2")
# sqrt_mul_sq, n = 1, ξ = 2
lhs = (mp.sqrt(n) * xi) ** 2
wit("sqrt_mul_sq", n > 0, eq(lhs, n * xi), n > 0, eq(lhs, n * xi ** 2), "(1·2)² = 4 against 2")
# P0: n = 100, s = 1, ξ = 1 + i
n, s, xi = mp.mpf(100), 1, mp.mpc(1, 1)
X = mp.sqrt(n) * xi
hP0 = n > 0 and s in (1, -1) and xi.real > 0 and s * xi.imag > 0 and n * abs(xi) ** 2 >= 2
tt = ldiv(1, n * xi ** 2)
lhs = clog(1 - X ** 2)
rm = mp.log(n) + 2 * clog(xi) + s * PI * I_ + clog(1 - tt)
rt = mp.log(n) + 2 * clog(xi) - s * PI * I_ + clog(1 - tt)
wit("log_one_sub_sq", hP0, eq(lhs, rm), hP0, eq(lhs, rt), "difference %s (2π = %s)" % (gap(lhs, rm), mp.nstr(2 * PI, 6)))
om, th = 1, 0
lhs = th - om * clog(1 - X ** 2)
rm = th - 2 * om * clog(xi) - om * mp.log(n) - I_ * s * PI * om - om * clog(1 - tt)
rt = th - 2 * om * clog(xi) - om * mp.log(n) + I_ * s * PI * om - om * clog(1 - tt)
wit("label_eq", hP0, eq(lhs, rm), hP0, eq(lhs, rt), "ω = 1, θ = 0: difference %s" % gap(lhs, rm))
a = mp.mpf(1) / 2
lhs = mp.exp(a * clog(1 - X ** 2))
common = cpow(n, a) * cpow(xi ** 2, a) * mp.exp(a * clog(1 - tt))
rm, rt = mp.exp(s * (PI * a * I_)) * common, mp.exp(-(s * (PI * a * I_))) * common
wit("gravity_eq", hP0, eq(lhs, rm), hP0, eq(lhs, rt), "a = 1/2: ratio %s" % mp.nstr(lhs / rm, 6))
# gauge_integral, G0, θ₀ = 0, x = 1/2
a0, om0 = 1, 1
t0, xr = mp.mpf(0), mp.mpf(1) / 2
hG = 0 <= xr < 1
lhs = mp.quad(lambda t: 2 * t * q0(t0 + om0 * mp.log(1 - t ** 2)) / (1 - t ** 2), [0, xr])
Lx = mp.log(1 - xr ** 2)
rm = -(a0 * Lx) + (Pi0(t0 + om0 * Lx) - Pi0(t0))
rt = -(a0 * Lx) - (Pi0(t0 + om0 * Lx) - Pi0(t0))
wit("gauge_integral", hG, eq(lhs, rm), hG, eq(lhs, rt), "θ₀ = 0, x = 1/2: difference %s" % gap(lhs, rm))
# gauge_exp, θ₀ = π/2, x = 1/2
t0 = PI / 2
ig = mp.quad(lambda t: 2 * t * q0(t0 + om0 * mp.log(1 - t ** 2)) / (1 - t ** 2), [0, xr])
lhs = mp.exp(-ig)
rm = mp.exp(a0 * Lx) * mp.exp(Pi0(t0 + om0 * Lx)) * mp.exp(Pi0(t0))
rt = mp.exp(a0 * Lx) * mp.exp(Pi0(t0 + om0 * Lx)) / mp.exp(Pi0(t0))
wit("gauge_exp", hG, eq(lhs, rm), hG, eq(lhs, rt), "θ₀ = π/2: ratio %s (e² = %s)"
    % (mp.nstr(rm / lhs, 6), mp.nstr(mp.e ** 2, 6)))
# amp_split, G0, μ = θ = 0, x = 1/2
mu, th = 0, 0
A = amp(q0, Pi0, mu, om0, th, xr)
Lc = clog(1 - mp.mpc(xr) ** 2)
pre = mp.exp(I_ * mu * (th - om0 * Lc)) * mp.exp(a0 * Lc) * mp.exp(Pi0(th))
rm, rt = pre * (xr / (1 + xr)), pre * (xr / (1 - xr))
wit("amp_split", 0 < xr < 1, eq(A, rm), 0 < xr < 1, eq(A, rt),
    "Amp %s, with x/(1 + x) %s" % (mp.nstr(A.real, 6), mp.nstr(rm.real, 6)))
# Yout_eq, Sout_eq: n = 1, G0, μ = θ = 0, x = 1/2
yo, so = yout(1, q0, Pi0, 0, om0, 0, xr), sout(1, q0, Pi0, 0, om0, 0, xr)
gm, gt = Gy(1, a0 + 1, 0, om0, 0, Pi0(0), mp.mpc(xr)), Gy(1, a0, 0, om0, 0, Pi0(0), mp.mpc(xr))
wit("Yout_eq", 0 < xr < 1, eq(yo, gm), 0 < xr < 1, eq(yo, gt), "ratio %s" % mp.nstr(gm / yo, 6))
gm, gt = Gs(1, a0 + 1, 0, om0, 0, Pi0(0), mp.mpc(xr)), Gs(1, a0, 0, om0, 0, Pi0(0), mp.mpc(xr))
wit("Sout_eq", 0 < xr < 1, eq(so, gm), 0 < xr < 1, eq(so, gt), "ratio %s" % mp.nstr(gm / so, 6))
# sq_ne_one_of_mem_V, z = i
z = mp.mpc(0, 1)
wit("sq_ne_one_of_mem_V", in_V(z), z ** 2 + 1 != 0, in_V(z), z ** 2 - 1 != 0, "i ∈ V and i² + 1 = 0")
# Gy_differentiableOn / Gs_differentiableOn on ℂ: a function differentiable at 1 is bounded near 1; these are not
eps = [mp.mpf(10) ** -k for k in (4, 8, 12)]
gy = [abs(Gy(0, 0, 0, 0, 0, 0, mp.mpc(1 - e))) for e in eps]
gs = [abs(Gs(1, 0, 0, 0, 0, 0, mp.mpc(1 - e))) for e in eps]
unb_y = all(g >= e ** mp.mpf(-0.4) for g, e in zip(gy, eps))
unb_s = all(g >= e ** mp.mpf(-0.4) for g, e in zip(gs, eps))
wit("Gy_differentiableOn", True, not unb_y, True, not in_V(mp.mpc(1)),
    "n = 0: |Gy(1 − ε)| = %s at ε = 1e-4, 1e-8, 1e-12; 1 ∉ V" % ", ".join(mp.nstr(g, 3) for g in gy))
wit("Gs_differentiableOn", True, not unb_s, True, not in_V(mp.mpc(1)),
    "n = 1: |Gs(1 − ε)| = %s, 2(1 − x²)^{−1/2} = %s at ε = 1e-12" % (", ".join(mp.nstr(g, 3) for g in gs),
                                                                       mp.nstr(2 / mp.sqrt(1 - (1 - eps[-1]) ** 2), 3)))
# eqOn_of_real: U = D(0, 1) ∪ D(5i, 1), f = 0, g = 0 on D(0, 1) and 1 on D(5i, 1)
c1, c2 = mp.mpc(0), mp.mpc(0, 5)
no_real = abs(c2.imag) > 1                      # D(5i, 1) has no real point, so f = g at the real points of U
wit("eqOn_of_real", no_real, eq(mp.mpf(0), mp.mpf(1)), abs(c2 - c1) < 2, True,
    "D(5i, 1) has no real point; f(5i) = 0 ≠ 1 = g(5i); the discs are disjoint, so U is not connected")


def cont_hyps(G, Out):
    """U = D(1/2, 1/4) ⊆ V (Re > 1/4 and |z| < 3/4); g = G 1 1 0 1 0 0 equals Out at its real points."""
    inV = 1 / mp.mpf(4) > 0 and mp.mpf(3) / 4 < 1
    pts = [mp.mpf(k) / 20 for k in (6, 8, 10, 12, 14)]
    same = all(eq(G(1, 1, 0, 1, 0, Pi0(0), mp.mpc(t)), Out(1, q0, Pi0, 0, 1, 0, t)) for t in pts)
    return inV and same


h = cont_hyps(Gy, yout)
g, gm = Gy(1, 1, 0, 1, 0, 0, mp.mpc(xr)), Gy(1, 2, 0, 1, 0, Pi0(0), mp.mpc(xr))
wit("continuation_Gy", h, eq(g, gm), h, eq(g, Gy(1, 1, 0, 1, 0, Pi0(0), mp.mpc(xr))),
    "g = Yout at 5 real points of U; at 1/2 the ratio is %s" % mp.nstr(gm / g, 6))
h = cont_hyps(Gs, sout)
g, gm = Gs(1, 1, 0, 1, 0, 0, mp.mpc(xr)), Gs(1, 2, 0, 1, 0, Pi0(0), mp.mpc(xr))
wit("continuation_Gs", h, eq(g, gm), h, eq(g, Gs(1, 1, 0, 1, 0, Pi0(0), mp.mpc(xr))),
    "g = Sout at 5 real points of U; at 1/2 the ratio is %s" % mp.nstr(gm / g, 6))
# Phi_sign, s = 1, x = 2 + i
z = mp.mpc(2, 1)
h = z.real > 0 and z.imag > 0
wit("Phi_sign", h, eq(PhiC(z), wC(z) - PI / 2 * I_), h, eq(PhiC(z), wC(z) + PI / 2 * I_),
    "Φ − w = %s" % mp.nstr(PhiC(z) - wC(z), 6))


def r_of(lhs, rhs_no_r):
    return lhs / rhs_no_r - 1


# kappa_core and kappa_sigma at P0, a = 0, μ = ω = 1, θ = P = 0
a, mu, om, th, P = 0, 1, 1, 0, 0
c = a - 1 - I_ * mu * om
hK = hP0 and n * abs(xi) ** 4 >= 1 and 3 * abs(c) <= 2 * n * abs(xi) ** 2
B = bound(n, xi, c)
gy = Gy(n, a, mu, om, th, P, X)
rm, rt = r_of(gy, Yin(a, mu, om, th, P, xi) * kappa(-s, n, a, mu, om)), r_of(gy, Yin(a, mu, om, th, P, xi)
                                                                              * kappa(s, n, a, mu, om))
wit("kappa_core", hK, abs(rm) <= B, hK, abs(rt) <= B, "|r| with κ^{−1}: %s, with κ^{1}: %s, bound %s; κ^{−1}/κ^{1} = %s"
    % (mp.nstr(abs(rm), 4), mp.nstr(abs(rt), 4), mp.nstr(B, 4),
       mp.nstr(kappa(-s, n, a, mu, om) / kappa(s, n, a, mu, om), 6)))
xi2 = mp.mpc(2)
h = xi2.real > 0 and 1 * xi2 ** 2 != 1
wit("sfac_eq", h, eq(sfac(1, xi2), cpow(xi2 ** 2, mp.mpf(1) / 2) * yfac(xi2)), h,
    eq(sfac(1, xi2), cpow(xi2 ** 2, -mp.mpf(1) / 2) * yfac(xi2)),
    "sfac 1 2 = %s, 4^{1/2} yfac 2 = %s" % (mp.nstr(sfac(1, xi2).real, 6),
                                            mp.nstr((cpow(xi2 ** 2, mp.mpf(1) / 2) * yfac(xi2)).real, 6)))
gs = Gs(n, a, mu, om, th, P, X)
base = Yin(a, mu, om, th, P, xi) * kappa(s, n, a, mu, om)
rm, rt = r_of(gs, base * cpow(xi ** 2, mp.mpf(1) / 2)), r_of(gs, base * cpow(xi ** 2, -mp.mpf(1) / 2))
wit("kappa_sigma", hK, abs(rm) <= B, hK, abs(rt) <= B,
    "|r| with z^{1/2}: %s, with z^{−1/2}: %s, bound %s" % (mp.nstr(abs(rm), 4), mp.nstr(abs(rt), 4), mp.nstr(B, 4)))
# kappa_small, n = 1, ξ = 1, C = 1
nn, x1, C = 1, 1, 1
lhs = 1 / (nn * x1 ** 4) + 3 * C / (nn * x1 ** 2) * (1 + 1 / (nn * x1 ** 4))
h = 1 <= nn * x1 ** 4 and x1 <= 1 and C >= 0
wit("kappa_small", h, lhs <= (1 + 5 * C) / (nn * (x1 ** 2) ** 2), h, lhs <= (1 + 6 * C) / (nn * (x1 ** 2) ** 2),
    "left %s, (1 + 5C) = 6" % lhs)
# kappa_ne_zero, s = 1, n = 4, a = μ = ω = 0
k4 = kappa(1, 4, 0, 0, 0)
wit("kappa_ne_zero", True, not eq(k4, -2), True, k4 != 0, "κ = %s" % mp.nstr(k4, 6))
# Yin_ne_zero, ξ = 0, a = 1
y0 = Yin(1, 0, 0, 0, 0, mp.mpc(0))
wit("Yin_ne_zero", mp.mpc(0) != 1, y0 != 0, mp.mpc(0) != 0, y0 != 0, "Yin at ξ = 0, a = 1: %s" % mp.nstr(y0, 3))
# lemmaB51_34 and _sigma: P0, G0, μ = 1, θ = 0, U = V, g = Gy (Gs). V = ℂ \ ((−∞, 0] ∪ [1, ∞)) is open and connected
# (the half planes meet through (0, 1)); g = Yout at its real points (0 < x < 1), sampled.
a, mu, om, th = 1, 1, 1, 0
c = a - 1 - I_ * mu * om
B = bound(n, xi, c)
pts = [mp.mpf(k) / 10 for k in (1, 3, 5, 7, 9)]
for nm, G, Out, zf in (("lemmaB51_34", Gy, yout, 1), ("lemmaB51_34_sigma", Gs, sout, cpow(xi ** 2, -mp.mpf(1) / 2))):
    real_ok = all(eq(G(n, a, mu, om, th, Pi0(th), mp.mpc(t)), Out(n, q0, Pi0, mu, om, th, t)) for t in pts)
    h = (hP0 and n * abs(xi) ** 4 >= 1 and 3 * abs(c) <= 2 * n * abs(xi) ** 2 and in_V(X) and in_V(mp.mpc(xr))
         and real_ok)
    gX = G(n, a, mu, om, th, Pi0(th), X)
    yk = Yin(a, mu, om, th, Pi0(th), xi)
    rm, rt = r_of(gX, yk * kappa(-s, n, a, mu, om) * zf), r_of(gX, yk * kappa(s, n, a, mu, om) * zf)
    wit(nm, h, abs(rm) <= B, h, abs(rt) <= B, "|r| with κ^{−1}: %s, with κ^{1}: %s, bound %s"
        % (mp.nstr(abs(rm), 4), mp.nstr(abs(rt), 4), mp.nstr(B, 4)))
wit("one_add_I_ne_zero", True, (1 + I_) != (1 + I_), True, (1 + I_) != 0, "1 + i = 1 + i")
C, R = 2, mp.mpf(1) / 400 + mp.mpf(3) * 2 / 200 * (1 + mp.mpf(1) / 400)
h = C <= 2 and R <= mp.mpf(1) / (100 * 4) + 3 * mp.mpf(C) / (100 * 2) * (1 + mp.mpf(1) / (100 * 4))
wit("bound_num", h, R <= mp.mpf(1) / 100, h, R <= mp.mpf(1) / 2, "R = %s" % mp.nstr(R, 6))
Y = k = u = r0 = rr = mp.mpc(1)
h = Y != 0 and k != 0 and eq(Y * k * (1 + r0), Y * (k * u) * (1 + rr))
wit("ratio_of_two", h, eq(1 + r0, u * (1 - rr)), h, eq(1 + r0, u * (1 + rr)), "2 against 0")
wit("norm_one_add_I_sq", True, eq(abs(1 + I_) ** 2, 1), True, eq(abs(1 + I_) ** 2, 2), "|1 + i|² = 2")
print("  %d witnesses" % WIT)
check(WIT == 38, "38 witnesses, one per mutated statement")
mp.mp.dps = 60
