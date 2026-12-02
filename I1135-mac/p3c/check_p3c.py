"""Independent check of lean/DSS/Proposition3Cons.lean (#1135, row 7: Proposition 3, consequences (i) and (iii)).
Runs no Lean. From this folder, with venv-314 (mpmath, sympy, numpy, scipy):

    python3 check_p3c.py [--mutate=jac|sign|ode|centre|wit]

Profile of the paper and of solver/largeD_fast_transport.py: F = 2.72 sin θ + 0.22 sin 3θ, ω = 2π/1.64389375.
  1. The substitution: ∫₀ˣ 2tF(θ(t))²/(1 − t²) dt by quadrature in t against (1/ω)∫ from θ(x) to θ₀ of F² by
     quadrature in θ (θ(t) = θ₀ + ω ln(1 − t²)), x in (−1, 1).
  2. The light cone: ⟨F²⟩ by quadrature against (2.72² + 0.22²)/2; R = ∫₀ˣ … + ⟨F²⟩ ln(1 − x²) against
     (H(θ₀) − H(θ(x)))/ω with H in closed form, and |R| ≤ 2 max|H|/|ω| up to 1 − x = 1e-12 (at 40 digits).
  3. The fast mode: A(x, θ) = A₀(θ − ω ln(1 − x²)) g solves eq:transport (residual by numerical derivatives);
     δp − δm = e^(−nΦ)(A − A(1 − x)/(1 + x)) from its definition gives x^(n−2)(δp − δm) → 2A₀(θ₀) and
     δp − δm = 2A₀ x^(2−n)(1 − x²)^(n/2 − 1 + ⟨F²⟩) e^ψ with ψ = −R.
  4. The paper's "about 40 over 0.72 ≤ x ≤ 0.9": the ratio of max|A(0.72, ·)| with and without gravity, transported
     inward from A₀ = e^(iθ) + 0.3e^(−3iθ) at x = 0.9, against solver/largeD_fast_transport.py's `transported`; and
     the range over θ₀ of the factor exp(∫ from 0.72 to 0.9 of the kernel) along one characteristic.
  5. Witnesses: each statement of review/MustFail1135zb.lean is false at the point its docstring names.
Shared with the Lean proof: the definitions of the characteristic, the kernel, g, Φ, Bof and the fast mode as
transcribed from DSS/Proposition3.lean, and the form of the claims. Not shared: the substitution (part 1 integrates
in t and θ separately), the periodic bound (part 2 uses H in closed form), the transport equation (part 3 checks it by
numerical derivatives, not through `transport_iff_formula`).
"""
import sys

import mpmath as mp

mp.mp.dps = 30
MUT = ""
for a in sys.argv[1:]:
    if a.startswith("--mutate="):
        MUT = a.split("=", 1)[1]
        assert MUT in ("jac", "sign", "ode", "centre", "wit"), MUT

a1, b3 = mp.mpf("2.72"), mp.mpf("0.22")
W = 2 * mp.pi / mp.mpf("1.64389375")


def Fp(t):
    return a1 * mp.sin(t) + b3 * mp.sin(3 * t)


AVG = (a1 ** 2 + b3 ** 2) / 2
HB = a1 ** 2 / 4 + 2 * a1 * b3 * (mp.mpf(1) / 4 + mp.mpf(1) / 8) + b3 ** 2 / 12  # bound on |H|


def Hcl(t):
    """H(θ) = ∫₀^θ F² − ⟨F²⟩θ in closed form."""
    return (-a1 ** 2 * mp.sin(2 * t) / 4 + 2 * a1 * b3 * (mp.sin(2 * t) / 4 - mp.sin(4 * t) / 8)
            - b3 ** 2 * mp.sin(6 * t) / 12)


def chr_(w, th0, x):
    return th0 + w * mp.log(1 - x ** 2)


def kern(F, w, th0, t):
    return 2 * t * F(chr_(w, th0, t)) ** 2 / (1 - t ** 2)


def pts(x, ds=mp.mpf("0.25")):
    """0, the points where −ln(1 − t²) crosses multiples of ds, and x (|x| < 1)."""
    s = -mp.log(1 - x ** 2)
    out = [mp.mpf(0)]
    k = 1
    while k * ds < s:
        out.append(mp.sign(x) * mp.sqrt(1 - mp.exp(-k * ds)))
        k += 1
    return out + [x]


def Ik(F, w, th0, x):
    """∫₀ˣ kern by quadrature in t."""
    return mp.quad(lambda t: kern(F, w, th0, t), pts(x))


def gfun(F, w, th0, x, grav=True):
    return x / (1 - x) * (mp.exp(-Ik(F, w, th0, x)) if grav else 1)


def Phi(x):
    return mp.log(x) - mp.log(1 - x ** 2) / 2


def fastdiff(n, Afun, x, th):
    Ax = Afun(x, th)
    return mp.exp(-n * Phi(x)) * (Ax - Ax * (1 - x) / (1 + x))


res = []


def rec(part, name, ok, info=""):
    res.append((part, name, bool(ok)))
    print("%s %-4s %-46s %s" % ("PASS" if ok else "FAIL", part, name, info), flush=True)


# ---- 1. the substitution
for th0 in (mp.mpf(0), mp.mpf("1.3"), mp.mpf("4.4")):
    for x in (mp.mpf("-0.6"), mp.mpf("0.3"), mp.mpf("0.72"), mp.mpf("0.9"), mp.mpf("0.99")):
        It = Ik(Fp, W, th0, x)
        c = chr_(W, th0, x)
        Ith = mp.quad(lambda t: Fp(t) ** 2, mp.linspace(c, th0, 40))
        rhs = Ith * W if MUT == "jac" else Ith / W
        d = abs(It - rhs)
        rec("1", "θ₀ %s, x %s" % (mp.nstr(th0, 3), mp.nstr(x, 3)), d < mp.mpf("1e-22") * (1 + abs(It)),
            "∫ = %s, gap %s" % (mp.nstr(It, 12), mp.nstr(d, 3)))

# ---- 2. the light cone
mp.mp.dps = 40  # 1 − x² at x = 1 − 1e-12 keeps dps − 12 digits; R's gap scales as eps/(1 − x) (3.8e-20 at 30)
avg_q = mp.quad(lambda t: Fp(t) ** 2, mp.linspace(0, 2 * mp.pi, 9)) / (2 * mp.pi)
rec("2", "⟨F²⟩ by quadrature", abs(avg_q - AVG) < mp.mpf("1e-25"), "%s against %s" % (mp.nstr(avg_q, 20), AVG))
Hq = mp.quad(lambda t: Fp(t) ** 2, [0, 1, 2, mp.mpf("2.5")]) - AVG * mp.mpf("2.5")
rec("2", "H(2.5): quadrature against closed form", abs(Hq - Hcl(mp.mpf("2.5"))) < mp.mpf("1e-25"), mp.nstr(Hq, 15))
hmax = max(abs(Hcl(2 * mp.pi * k / 20000)) for k in range(20000))
rec("2", "max|H| on a grid ≤ the coefficient bound", hmax <= HB, "%s ≤ %s" % (mp.nstr(hmax, 8), mp.nstr(HB, 8)))
CB = 2 * HB / abs(W)
XS = [mp.mpf("0.3"), mp.mpf("0.9"), mp.mpf("0.999"), 1 - mp.mpf("1e-6"), 1 - mp.mpf("1e-12")]
TH0 = [mp.mpf(0), mp.mpf("1.3"), mp.mpf("2.9"), mp.mpf("4.4")]
Rtab = {}
rmax = 0
for th0 in TH0:
    for x in XS:
        I = Ik(Fp, W, th0, x)
        s = -1 if MUT == "sign" else 1
        R = I + s * AVG * mp.log(1 - x ** 2)
        Rtab[(th0, x)] = (I, R)
        pred = (Hcl(th0) - Hcl(chr_(W, th0, x))) / W
        rmax = max(rmax, abs(R))
        rec("2", "θ₀ %s, 1 − x %s" % (mp.nstr(th0, 3), mp.nstr(1 - x, 3)),
            abs(R - pred) < mp.mpf("1e-20") and abs(R) <= CB,
            "R = %s, (H(θ₀) − H(θ(x)))/ω = %s, bound %s" % (mp.nstr(R, 12), mp.nstr(pred, 12), mp.nstr(CB, 6)))
print("   max|R| over the grid %s; ⟨F²⟩ ln(1 − x²) at 1 − x = 1e-12: %s" % (
    mp.nstr(rmax, 6), mp.nstr(AVG * mp.log(1 - XS[-1] ** 2), 6)))
mp.mp.dps = 30


# ---- 3. the fast mode
def A0r(t):
    return mp.mpf("0.5") + mp.cos(t) + mp.mpf("0.3") * mp.cos(3 * t)


def Asol(x, th):
    th0 = th - W * mp.log(1 - x ** 2)
    return A0r(th0) * gfun(Fp, W, th0, x, grav=(MUT != "ode"))


mp.mp.dps = 40
for (x, th) in ((mp.mpf("0.3"), mp.mpf("1.0")), (mp.mpf("0.72"), mp.mpf("2.0")), (mp.mpf("0.9"), mp.mpf("4.0"))):
    Ax = mp.diff(lambda y: Asol(y, th), x)
    At = mp.diff(lambda t: Asol(x, t), th)
    lhs = x * (1 - x ** 2) * Ax - 2 * W * x ** 2 * At
    rhs = (1 + x - 2 * x ** 2 * Fp(th) ** 2) * Asol(x, th)
    r = abs(lhs - rhs) / (abs(rhs) + abs(x * (1 - x ** 2) * Ax))
    rec("3", "eq:transport at x %s, θ %s" % (mp.nstr(x, 3), mp.nstr(th, 3)), r < mp.mpf("1e-20"),
        "relative residual %s" % mp.nstr(r, 3))
mp.mp.dps = 30
for n in (mp.mpf(3), mp.mpf("7.5"), mp.mpf(20)):
    for th0 in (mp.mpf("0.4"), mp.mpf("2.9")):
        a0 = A0r(th0)
        for x in (mp.mpf("1e-2"), mp.mpf("1e-4"), mp.mpf("1e-6")):
            fd = fastdiff(n, Asol, x, chr_(W, th0, x))
            p = n - 1 if MUT == "centre" else n - 2
            v = x ** p * fd
            tol = (n + 20) * x ** 2 * abs(2 * a0)
            rec("3", "centre n %s, θ₀ %s, x %s" % (mp.nstr(n, 3), th0, mp.nstr(x, 2)), abs(v - 2 * a0) <= tol,
                "x^(n−2)(δp − δm) = %s, 2A₀ = %s" % (mp.nstr(v, 12), mp.nstr(2 * a0, 12)))
psimax = 0
for th0 in TH0:
    a0 = A0r(th0)
    for x in XS:
        I, R = Rtab[(th0, x)]
        for n in (mp.mpf(3), mp.mpf(20)):
            fd = mp.exp(-n * Phi(x)) * a0 * x / (1 - x) * mp.exp(-I) * (1 - (1 - x) / (1 + x))
            base = 2 * a0 * x ** (2 - n) * (1 - x ** 2) ** (n / 2 - 1 + AVG)
            psi = mp.log(fd / base)
            psimax = max(psimax, abs(psi))
            rec("3", "(i) θ₀ %s, 1 − x %s, n %s" % (mp.nstr(th0, 3), mp.nstr(1 - x, 3), mp.nstr(n, 3)),
                abs(psi + R) < mp.mpf("1e-18") and abs(psi) <= CB, "ψ = %s" % mp.nstr(psi, 12))
print("   max|ψ| %s, bound 2 max|H|/|ω| %s" % (mp.nstr(psimax, 6), mp.nstr(CB, 6)))
for n in (mp.mpf(2), mp.mpf(3)):
    row = [fastdiff(n, Asol, x, chr_(W, mp.mpf("0.4"), x)) for x in (mp.mpf("1e-2"), mp.mpf("1e-4"), mp.mpf("1e-6"))]
    print("   n %s, θ₀ 0.4, δp − δm at x = 1e-2, 1e-4, 1e-6: %s" % (n, ", ".join(mp.nstr(v, 8) for v in row)))

# ---- 4. the paper's "about 40"
mp.mp.dps = 20
NT = 64
TH = [2 * mp.pi * k / NT for k in range(NT)]
x1, x2 = mp.mpf("0.9"), mp.mpf("0.72")


def A0c(t):
    return mp.exp(1j * t) + mp.mpf("0.3") * mp.exp(-3j * t)


def transported(grav):
    out = []
    for t2 in TH:
        t1 = t2 + W * (mp.log(1 - x1 ** 2) - mp.log(1 - x2 ** 2))
        def R(x):
            tc = t1 + W * mp.log((1 - x * x) / (1 - x1 ** 2))
            return (1 + x - (2 * x * x * Fp(tc) ** 2 if grav else 0)) / (x * (1 - x * x))
        out.append(A0c(t1) * mp.exp(mp.quad(R, mp.linspace(x1, x2, 8))))
    return out


mg = max(abs(v) for v in transported(True))
m0 = max(abs(v) for v in transported(False))
ratio = mg / m0
sys.path.insert(0, "../../../solver")
try:
    import largeD_fast_transport as L
    rs = float(abs(L.transported(0.9, 0.72, True)).max() / abs(L.transported(0.9, 0.72, False)).max())
    rec("4", "ratio of maxima against largeD_fast_transport.py", abs(rs - float(ratio)) < 1e-8 * float(ratio),
        "mpmath %s, scipy %.10f" % (mp.nstr(ratio, 12), rs))
except ImportError as e:
    rec("4", "largeD_fast_transport.py importable", False, str(e))
fac = []
for k in range(NT):
    th0 = 2 * mp.pi * k / NT
    fac.append(mp.exp(mp.quad(lambda t: kern(Fp, W, th0, t), mp.linspace(x2, x1, 8))))
print("   max|A(0.72)| with gravity %s, without %s, ratio %s" % (mp.nstr(mg, 10), mp.nstr(m0, 10), mp.nstr(ratio, 10)))
print("   exp(∫ from 0.72 to 0.9 of the kernel) along a characteristic, over 64 θ₀: min %s, max %s"
      % (mp.nstr(min(fac), 8), mp.nstr(max(fac), 8)))
print("   (1 − 0.72²)^(−⟨F²⟩)/(1 − 0.9²)^(−⟨F²⟩) = %s" % mp.nstr(((1 - x1 ** 2) / (1 - x2 ** 2)) ** (-AVG), 8))
rec("4", "gravity's factor ≥ 1 inward (≤ 1 outward)", min(fac) >= 1, "min %s" % mp.nstr(min(fac), 8))

# ---- 5. witnesses (T: the true statement at the same point, which must not be false)
mp.mp.dps = 30
T = MUT == "wit"
h = mp.mpf(1) / 2
one = lambda t: mp.mpf(1)
zero = lambda t: mp.mpf(0)
tol = mp.mpf("1e-20")


def w_chr_zero():
    th0 = mp.mpf("0.3")
    return abs(chr_(1, th0, 0) - (th0 + (0 if T else 1))) > tol


def w_chr_eq_iff():
    th0 = -mp.log(mp.mpf(3) / 4)
    P = abs(chr_(1, th0, h) - 0) < tol
    Q = abs(th0 - (0 + (-1 if T else 1) * mp.log(1 - h ** 2))) < tol
    return P != Q


def w_tendsto_chr():
    th0 = mp.mpf("0.3")
    return abs(chr_(W, th0, mp.mpf("1e-12")) - (th0 + (0 if T else 1))) > h


def w_uIcc_sub():
    lo = -1 if T else 0
    return not (lo < 0 < 1)


def w_kern_eq_comp():
    t = h
    lhs = kern(one, 1, 0, t)
    rhs = (-1 if T else 1) * (1 / mp.mpf(1)) * (one(chr_(1, 0, t)) ** 2 * (-(2 * 1 * t) / (1 - t ** 2)))
    return abs(lhs - rhs) > tol


def w_int_kern_eq():
    lhs = Ik(one, 2, 0, h)
    Ith = 0 - chr_(2, 0, h)
    rhs = Ith / 2 if T else Ith * 2
    return abs(lhs - rhs) > tol


def w_intervalIntegrable_sq():
    F = lambda x: 1 / x if x != 0 else mp.mpf(0)
    hyp = (not T) or abs(F(mp.mpf("1e-9")) - F(0)) < 1
    grow = [mp.quad(lambda x: F(x) ** 2, [d, 1]) for d in (mp.mpf("1e-3"), mp.mpf("1e-6"))]
    return hyp and abs(grow[1] - (mp.mpf("1e6") - 1)) < mp.mpf("1e-10") and grow[1] > 900 * grow[0]


def w_Hosc_periodic():
    F = lambda t: 1 + mp.sin(t)
    avg = mp.quad(lambda t: F(t) ** 2, [0, 2 * mp.pi]) / (2 * mp.pi)
    P = 2 * mp.pi if T else mp.pi
    d = mp.quad(lambda t: F(t) ** 2, [0, P]) - avg * P
    return abs(d) > tol


def w_continuous_Hosc():
    H = lambda t: mp.quad(lambda u: mp.sin(u) ** 2, [0, t]) - t / 2
    G = (lambda t: H(t)) if T else (lambda t: (1 / H(t)) if t != 0 else mp.mpf(0))
    return abs(G(mp.mpf("1e-6")) - G(0)) > 1


def w_Hosc_bound():
    F = lambda t: t
    hyp = (not T) or abs(F(2 * mp.pi) - F(0)) < tol
    avg = mp.quad(lambda t: t ** 2, [0, 2 * mp.pi]) / (2 * mp.pi)
    H = lambda t: mp.quad(lambda u: u ** 2, [0, t]) - avg * t
    return hyp and abs(H(1000)) > 1e8 and abs(H(1000) - (mp.mpf(1000) ** 3 / 3 - 4 * mp.pi ** 2 * 1000 / 3)) < 1e-15


def w_int_kern_light_cone():
    avg = mp.quad(lambda t: one(t) ** 2, [0, 2 * mp.pi]) / (2 * mp.pi)
    H = lambda t: mp.quad(lambda u: one(u) ** 2, [0, t]) - avg * t
    lhs = Ik(one, 1, 0, h) + (1 if T else -1) * avg * mp.log(1 - h ** 2)
    return abs(lhs - (H(0) - H(chr_(1, 0, h))) / 1) > tol


def w_light_cone_bound():
    w = 0
    hyp = (w != 0) if T else (0 <= w)
    R = lambda x: Ik(mp.sin, w, 0, x) + h * mp.log(1 - x ** 2)
    return hyp and abs(R(1 - mp.mpf("1e-25"))) > 25


def w_g_eq():
    return abs(gfun(zero, 1, 0, h) - (h / (1 - h) if T else h / (1 + h))) > tol


def w_kern_nonneg():
    t = mp.mpf(3) / 2
    hyp = (0 <= t < 1) if T else (0 <= t < 2)
    return hyp and not (kern(one, 1, 0, t) >= 0)


def w_gravity_le_one():
    f = mp.exp(-Ik(Fp, W, 0, mp.mpf(0)))
    return not (f <= 1) if T else not (f < 1)


def w_gravity_light_cone():
    e = 1 if T else 2
    psi = [mp.log(mp.exp(-Ik(one, 1, 0, x)) / (1 - x ** 2) ** e) for x in (1 - mp.mpf("1e-6"), 1 - mp.mpf("1e-12"))]
    return abs(psi[1]) > abs(psi[0]) + 5


def w_gravity_tendsto_zero():
    avg = mp.quad(lambda t: zero(t) ** 2, [0, 2 * mp.pi]) / (2 * mp.pi)
    hyp = (0 < avg) if T else (0 <= avg)
    return hyp and abs(mp.exp(-Ik(zero, 1, 0, 1 - mp.mpf("1e-10"))) - 1) < tol


def w_exp_nPhi():
    n, x = 1, h
    return abs(mp.exp(-n * Phi(x)) - x ** (-n if T else n) * (1 - x ** 2) ** (mp.mpf(n) / 2)) > tol


Afree = lambda x, th: gfun(zero, 0, 0, x)


def w_fastDiff_eq():
    n, x = 2, h
    return abs(fastdiff(n, Afree, x, 0) - (2 if T else 1) * x ** (2 - n) * (1 - x ** 2) ** (mp.mpf(n) / 2 - 1)) > tol


def w_centre_limit():
    x = mp.mpf("1e-12")
    return abs(x * fastdiff(3, Afree, x, 0) - (2 if T else 1)) > h


def w_a0_eq_zero_of_tendsto():
    x = mp.mpf("1e-12")
    return abs(x * fastdiff(3, Afree, x, 0) - (0 if T else 2)) < mp.mpf("1e-6")


def w_regular_of_bounded():
    hyp = (2 < 2) if T else (2 <= 2)
    return hyp and all(abs(fastdiff(2, Afree, x, 0) - 2) < tol for x in (mp.mpf("1e-9"), h, mp.mpf("0.99")))


def w_regular_of_tendsto_zero():
    hyp = (2 <= 1) if T else (1 <= 1)
    return hyp and abs(fastdiff(1, Afree, mp.mpf("1e-12"), 0)) < mp.mpf("1e-11")


def sym_transport(n):
    import sympy as sp
    x, th = sp.symbols("x theta", positive=True)
    A = x / (1 - x)
    pde = sp.simplify(x * (1 - x ** 2) * sp.diff(A, x) - 0 * sp.diff(A, th) - (1 + x - 0) * A)
    fd = sp.simplify(x ** (-n) * (1 - x ** 2) ** sp.Rational(n, 2) * (A - A * (1 - x) / (1 + x)))
    return pde == 0, fd, sp.limit(fd, x, 0, "+"), A.subs(x, sp.Rational(1, 2))


def w_consequence_iii():
    hyp = (2 < 2) if T else (2 <= 2)
    pde, fd, lim, Ah = sym_transport(2)
    return hyp and pde and fd == 2 and Ah != 0


def w_consequence_iii_vanish():
    hyp = (2 <= 1) if T else (1 <= 1)
    pde, fd, lim, Ah = sym_transport(1)
    return hyp and pde and lim == 0 and Ah != 0


def w_consequence_i():
    e = 1 if T else 0
    out = []
    for x in (1 - mp.mpf("1e-6"), 1 - mp.mpf("1e-12")):
        n = mp.mpf(3)
        fd = mp.exp(-n * Phi(x)) * gfun(one, 1, 0, x) * (1 - (1 - x) / (1 + x))
        out.append(mp.log(fd / (2 * x ** (2 - n) * (1 - x ** 2) ** (n / 2 - 1 + e))))
    return abs(out[1]) > abs(out[0]) + 5


def w_integral_sin_sq_two_pi():
    return abs(mp.quad(lambda t: mp.sin(t) ** 2, [0, 2 * mp.pi]) - (mp.pi if T else 2 * mp.pi)) > tol


def w_avgF2_sin():
    return abs(mp.quad(lambda t: mp.sin(t) ** 2, [0, 2 * mp.pi]) / (2 * mp.pi) - (h if T else 1)) > tol


def w_avgF2_one():
    return abs(mp.quad(lambda t: one(t) ** 2, [0, 2 * mp.pi]) / (2 * mp.pi) - (1 if T else 2)) > tol


def w_exists_log_eq():
    a = -h
    hyp = (0 < a) if T else (-1 < a)
    m = max(mp.log(1 - x ** 2) for x in mp.linspace(-mp.mpf("0.999"), mp.mpf("0.999"), 2001))
    return hyp and m <= 0 < -a


WIT = [(k[2:], v) for k, v in list(globals().items()) if k.startswith("w_") and callable(v)]
src = open("../../review/MustFail1135zb.lean", encoding="utf-8").read()
import re
names = re.findall(r"theorem wrong_(\S+)", src)
assert sorted(names) == sorted(k for k, _ in WIT), (set(names) ^ set(k for k, _ in WIT))
for k, f in WIT:
    rec("5", "wrong_" + k, f(), "")

fails = [r for r in res if not r[2]]
parts = sorted(set(r[0] for r in res))
print("summary:", ", ".join("part %s %d/%d" % (p, sum(r[2] for r in res if r[0] == p), sum(r[0] == p for r in res))
                            for p in parts), "; mutate=%s" % (MUT or "none"))
sys.exit(1 if fails else 0)
