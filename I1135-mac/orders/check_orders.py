"""Independent check of lean/DSS/Proposition3Orders.lean (#1135, FORMAL.md row 7): Proposition 3 (iii) at every WKB
order, in exact arithmetic with sympy.

    python3 check_orders.py [--mutate=e3|order|phi|wit] [--lean=DIR]      (exit 0 iff every part passes)

DIR is a checkout's lean/ folder, which holds review/MustFail1135zr.lean and zs.lean; the default is two folders above
this file, as in lean/scratch1135/orders.

(1) The derivation. eq:E12, eq:E3 and eq:E4 as the paper writes them (paper/math/main.tex, lines 219-221), each as
    left side minus right side, are linearized by sympy's own derivative along (p, m, b, c) + t(δp, δm, δb, δc) at
    t = 0, with δf = e^{-nΦ} Σ_{j ≤ K} h^j f_j(x, θ), n = 1/h², Φ of eq:Phi and Φ' by sympy. The background is
    p = Σ_{1 ≤ i ≤ K} h^i P_i, m likewise, b = 1 + Σ_{3 ≤ i ≤ K} h^i β_i, c = 1 - h²F(θ)²(1 - x²) + Σ_{3 ≤ i ≤ K} h^i γ_i,
    every P_i, M_i, β_i, γ_i, U_j, V_j, B_j, C_j a generic function of (x, θ), K = 6. The four series h²e^{nΦ}δE_i
    are solved order by order for j0 = 0 and 1 (U_j = V_j = 0 for j < j0):
    (a) orders k ≤ j0 + 2 of δE12 are a linear system for (B_k, C_k) with a non-zero determinant and no source, so
        B_k = C_k = 0; at order j0 + 3 the source of B is not zero;
    (b) order j0 of δE3, δE4 is a homogeneous system for (U_j0, V_j0) with determinant 0, rank 1 and the null vector
        (1, (1 - x)/(1 + x));
    (c) order j0 + 1 is the same system for (U_{j0+1}, V_{j0+1}), with no source;
    (d) at order j0 + 2, with V_j0 = U_j0(1 - x)/(1 + x), (1 + x)δE3 - (1 - x)δE4 holds no U, V of orders j0 + 1 and
        j0 + 2 and equals -2/(1 + x) times x(1 - x²)A_x - 2ωx²A_θ - (1 + x - 2x²F²)A, eq:transport with every term
        on its left, A = U_j0.
(2) The waves of `control_n2` and `control_order0`: at F = 0, ω = 0, p = m = 0, b = c = 1, the wave U_k0 = x/(1 - x),
    V_k0 = x/(1 + x), every other term 0, makes the four series of (1) vanish at every order, k0 = 0 and 1; its fast
    mode e^{-2Φ}(U_k0 - V_k0) is 2.
(3) The controls on the derivation: with b = 1 + h²β_2 + ... (`control_b2`), (1a)-(1c) still hold at j0 = 0 and the
    combination of (1d) moves by a non-zero multiple of β_2 U_0; with p and m of order h⁰ (`control_p0`),
    B_2 = 2(P_0U_0 + M_0V_0)/(1 - xΦ') ≠ 0.
(4) The Lean definitions, transcribed from Proposition3.lean and Proposition3Orders.lean: dP = Φ'; E1-E4 are the
    paper's equations; lin_i is the derivative of E_i along u + tδ (`hasDerivAt_E1`, ...); S_i = h² lin_i at
    n = 1/h² with `pert12`, `pert34` (`S1_link`-`S4_link`); S_i with the truncated series of (1) is the derivation's
    series term by term to order K; `S3_expand`, `S4_expand` are identities; the statements of `coeffS1`, `coeffS2`
    (k ≤ K) and `coeffS3`, `coeffS4` (with T30-T41 transcribed; j = 0, 1, 2) hold on the derivation.
(5) Each statement of review/MustFail1135zr.lean and zs.lean is false at the point its docstring names, and the true
    statement holds there (or its hypotheses fail); the tested names are exactly the files' breaks.
Mutations: e3 (+cp in place of -cp in eq:E3: (1), (2), (4) must fail), order (the gravity term of c at order h in
place of h²: (1) must fail), phi (Φ = ln x + ½ln(1 - x²): (1), (2), (4) must fail), wit (each mutated statement judged
by its true statement's test: (5) must fail).
Shared with the Lean: parts (1)-(3) share only the transcription of eq:E12-eq:E4, eq:Phi and eq:transport from the
paper. Part (4) checks the transcribed Lean definitions (E_i, lin_i, S_i, pert12, pert34, dP, T30-T41) against (1);
part (5) evaluates the transcribed definitions at the witnesses. Not shared: the linearization (sympy's derivative,
not lin_i), the expansion in h (sympy, not Mathlib's power series), the solution order by order, and none of the proof
(the induction on the order, `leading_B`, `solv_identity`, `consequence_iii`)."""
import os
import re
import sys
import time
from collections import namedtuple

import sympy as sp

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
assert MUT in ("", "e3", "order", "phi", "wit"), MUT
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--lean=")),
                            os.path.join(HERE, "..", "..")))
REVIEW = {s: open(os.path.join(ROOT, "review", "MustFail1135%s.lean" % s), encoding="utf-8").read() for s in ("zr", "zs")}
T0 = time.time()
fails = []


def rep(part, name, ok, info=""):
    print("  [%s] %-40s %s  %s" % (part, name, "PASS" if ok else "FAIL", info), flush=True)
    if not ok:
        fails.append((part, name))


x, th, w, h, t = sp.symbols("x theta omega h t")
half = sp.Rational(1, 2)
K = int(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--K=")), "6"))
assert K >= 4, K
F = sp.Function("F")(th)
Ef = sp.Function("E")(x)                                                        # e^{-nΦ}
NS = sp.Symbol("n")                                                             # n = 1/h², replaced by order


def Phi_paper(mut=MUT):
    """eq:Phi."""
    return sp.log(x) + (1 if mut == "phi" else -1) * sp.log(1 - x ** 2) / 2


PHI = Phi_paper()
DPHI = sp.diff(PHI, x)


def fn(name):
    return sp.Function(name)(x, th)


U = [fn("U%d" % j) for j in range(K + 1)]
V = [fn("V%d" % j) for j in range(K + 1)]
B = [fn("B%d" % j) for j in range(K + 1)]
C = [fn("C%d" % j) for j in range(K + 1)]
P = [fn("P%d" % i) for i in range(K + 1)]
M = [fn("M%d" % i) for i in range(K + 1)]
BE = [fn("beta%d" % i) for i in range(K + 1)]
GA = [fn("gamma%d" % i) for i in range(K + 1)]


def ser(fs, lo=0):
    return sum(h ** j * fs[j] for j in range(lo, K + 1))


def eqs(p, m, b, c, F_, w_, n, mut=MUT):
    """eq:E12, eq:E3, eq:E4 of the paper, each as left side minus right side."""
    G = (n - 1) * c * (b - 1)
    e1 = x * sp.diff(c, x) - (n - 1) * c * (b - 1)
    e2 = x * sp.diff(b, x) - (b * (p ** 2 + m ** 2) - (n - 1) * b * (b - 1))
    cp = c * p if mut == "e3" else -c * p
    e3 = x * (x - c) * sp.diff(p, x) - (-w_ * x * sp.diff(p, th) + G * p + cp + n / 2 * c * (p + m))
    e4 = x * (x + c) * sp.diff(m, x) - (-w_ * x * sp.diff(m, th) - G * m + c * m - n / 2 * c * (p + m))
    return [e1, e2, e3, e4]


def derive(p, m, b, c, dp, dm, db, dc, F_=F, w_=w, dphi=None):
    """The four series h²e^{nΦ}δE_i: sympy's derivative at t = 0 along the background plus t times
    E·(δp, δm, δb, δc), E = e^{-nΦ}, ∂ₓE = -nΦ'E; returns {k: coefficient of h^k}, one dict per equation."""
    dphi = DPHI if dphi is None else dphi
    out = []
    for e in eqs(p + t * Ef * dp, m + t * Ef * dm, b + t * Ef * db, c + t * Ef * dc, F_, w_, NS):
        L = sp.diff(e, t).subs(t, 0)
        L = L.subs(sp.Derivative(Ef, x), -NS * dphi * Ef)
        Q = sp.expand(h ** 2 * L / Ef)                       # NS stands for n = 1/h², so no h enters a denominator
        assert not Q.has(Ef), "not linear in δ"
        co = {}
        for term in sp.Add.make_args(Q):
            c1, a = term.as_coeff_exponent(h)
            c2, b_ = c1.as_coeff_exponent(NS)
            assert not c2.has(h) and not c2.has(NS) and a.is_integer and b_.is_integer, term
            co[a - 2 * b_] = co.get(a - 2 * b_, 0) + c2
        out.append(co)
    return out


def symb(e):
    """The function values and derivatives of e as plain symbols, for exact zero tests of rational functions."""
    e = sp.sympify(e)
    atoms = sorted(e.atoms(sp.Derivative), key=sp.default_sort_key, reverse=True)
    rep_ = {a: sp.Symbol("d_" + re.sub(r"\W+", "_", str(a))) for a in atoms}
    e = e.xreplace(rep_)
    fa = sorted(e.atoms(sp.core.function.AppliedUndef), key=sp.default_sort_key)
    e = e.xreplace({a: sp.Symbol("f_" + re.sub(r"\W+", "_", str(a))) for a in fa})
    return e


def zero(e):
    return sp.cancel(sp.together(symb(e))) == 0


def sy(f):
    return symb(f)


def coef(co, k, sub):
    return sp.sympify(co.get(k, 0)).subs(sub).doit()


def linsys(eqs_, unknowns):
    """eqs_ = A·unknowns + rhs; returns A (cancelled) and rhs, with every other function value a symbol."""
    us = [sy(u) for u in unknowns]
    es = [sp.expand(sy(e)) for e in eqs_]
    A = sp.Matrix([[sp.cancel(sp.together(sp.diff(e, u))) for u in us] for e in es])
    rhs = sp.Matrix([sp.cancel(sp.together(e.subs({u: 0 for u in us}))) for e in es])
    lin = all(sp.diff(A[i, j], u) == 0 for i in range(A.rows) for j in range(A.cols) for u in us)
    return A, rhs, lin


def background(c_order=2, b_lo=3, p_lo=1):
    if MUT == "order":
        c_order = 1
    p = ser(P, p_lo)
    m = ser(M, p_lo)
    b = 1 + ser(BE, b_lo)
    c = 1 - h ** c_order * F ** 2 * (1 - x ** 2) + ser(GA, 3)
    return p, m, b, c


def transport_lhs(A):
    """eq:transport with every term on its left."""
    return x * (1 - x ** 2) * sp.diff(A, x) - 2 * w * x ** 2 * sp.diff(A, th) - (1 + x - 2 * x ** 2 * F ** 2) * A


NULL = (1 - x) / (1 + x)


def solve_orders(co, j0, tag, part=1, expect=True):
    """(1a)-(1d) on the series co for the lowest order j0; returns the order-(j0 + 2) combination minus the target."""
    sub = {}
    for j in range(j0):
        sub[U[j]] = 0
        sub[V[j]] = 0
    ok_a = True
    for k in range(j0 + 3):
        A, rhs, lin = linsys([coef(co[0], k, sub), coef(co[1], k, sub)], [B[k], C[k]])
        det = sp.cancel(A.det())
        ok = lin and det != 0 and all(r == 0 for r in rhs)
        ok_a &= ok
        if not ok:
            print("    order %d: det %s, rhs %s" % (k, det, list(rhs)))
        sub[B[k]] = 0
        sub[C[k]] = 0
    A, rhs, lin = linsys([coef(co[0], j0 + 3, sub), coef(co[1], j0 + 3, sub)], [B[j0 + 3], C[j0 + 3]])
    sol = A.LUsolve(-rhs)
    b3 = sp.cancel(sp.together(sol[0]))
    if expect:
        rep(part, "%s (a) B, C = 0 to order j0 + 2" % tag, ok_a, "j0 = %d; B_{j0+3} = %s" % (j0, b3))
        rep(part, "%s (a) B_{j0+3} ≠ 0" % tag, lin and b3 != 0)
    # (b)
    A, rhs, lin = linsys([coef(co[2], j0, sub), coef(co[3], j0, sub)], [U[j0], V[j0]])
    det = sp.cancel(A.det())
    nul = [sp.cancel(sp.together(A[i, 0] + A[i, 1] * NULL)) for i in range(2)]
    ok_b = lin and all(r == 0 for r in rhs) and det == 0 and A != sp.zeros(2, 2) and nul == [0, 0]
    A0 = A
    # (c)
    sub[V[j0]] = U[j0] * NULL
    A1, rhs1, lin1_ = linsys([coef(co[2], j0 + 1, sub), coef(co[3], j0 + 1, sub)], [U[j0 + 1], V[j0 + 1]])
    ok_c = lin1_ and all(r == 0 for r in rhs1) and (A1 - A0).applyfunc(sp.cancel) == sp.zeros(2, 2)
    # (d)
    e3 = coef(co[2], j0 + 2, sub)
    e4 = coef(co[3], j0 + 2, sub)
    comb = sp.cancel(sp.together(sy((1 + x) * e3 - (1 - x) * e4)))
    others = {sy(f) for f in (U[j0 + 1], V[j0 + 1], U[j0 + 2], V[j0 + 2])}
    free_ok = not (comb.free_symbols & others)
    diff = sp.cancel(sp.together(comb - sy(-2 / (1 + x) * transport_lhs(U[j0]))))
    if expect:
        rep(part, "%s (b) V_j0 = U_j0(1 - x)/(1 + x)" % tag, ok_b, "det %s; matrix %s" % (det, list(A0)))
        rep(part, "%s (c) order j0 + 1 homogeneous, same matrix" % tag, ok_c,
            "source %s" % [sp.factor(r) for r in rhs1])
        rep(part, "%s (d) = -2/(1 + x) eq:transport" % tag, free_ok and diff == 0,
            "no U, V of orders j0 + 1, j0 + 2: %s; difference %s" % (free_ok, sp.factor(diff)))
    return ok_a and ok_b and ok_c and free_ok, diff


# ---------------------------------------------------------------- part 1
print("part 1: the derivation from eq:E12-eq:E4, K = %d" % K, flush=True)
pb, mb, bb, cb = background()
CO = derive(pb, mb, bb, cb, ser(U), ser(V), ser(B), ser(C))
print("    derived in %.1f s" % (time.time() - T0), flush=True)
for j0 in (0, 1):
    solve_orders(CO, j0, "j0 = %d" % j0)

# ---------------------------------------------------------------- part 2
print("part 2: the free waves", flush=True)
fU_ = x / (1 - x)
fV_ = x / (1 + x)
for k0 in (0, 1):
    cw = derive(sp.Integer(0), sp.Integer(0), sp.Integer(1), sp.Integer(1), h ** k0 * fU_, h ** k0 * fV_,
                sp.Integer(0), sp.Integer(0), F_=sp.Integer(0), w_=sp.Integer(0))
    bad = {(i, k): sp.factor(v) for i, co in enumerate(cw) for k, v in co.items() if sp.cancel(sp.together(v)) != 0}
    rep(2, "the wave at order %d solves every order" % k0, not bad, "non-zero orders %s" % bad)
fast2 = sp.simplify(sp.exp(-2 * PHI) * (fU_ - fV_))
fast3 = sp.simplify(sp.exp(-3 * PHI) * (fU_ - fV_))
rep(2, "e^{-2Φ}(U - V) = 2", sp.simplify(fast2 - 2) == 0,
    "%s; at n = 3 it is %s, unbounded as x → 0: %s" % (fast2, fast3, sp.limit(fast3, x, 0, "+")))

# ---------------------------------------------------------------- part 3
print("part 3: the controls on the derivation", flush=True)
pb2, mb2, bb2, cb2 = background(b_lo=2)
co2 = derive(pb2, mb2, bb2, cb2, ser(U), ser(V), ser(B), ser(C))
ok2, diff2 = solve_orders(co2, 0, "b = 1 + O(h²)", part=3, expect=False)
b2s = sy(BE[2])
rep(3, "control_b2: (1a)-(1c) hold, (1d) moves", ok2 and diff2 != 0 and sp.cancel(diff2.subs(b2s, 0)) == 0,
    "difference %s" % sp.factor(diff2))
pb0, mb0, bb0, cb0 = background(p_lo=0)
co0 = derive(pb0, mb0, bb0, cb0, ser(U), ser(V), ser(B), ser(C))
sub0 = {}
okz = True
for k in range(2):
    A, rhs, lin = linsys([coef(co0[0], k, sub0), coef(co0[1], k, sub0)], [B[k], C[k]])
    okz &= lin and sp.cancel(A.det()) != 0 and all(r == 0 for r in rhs)
    sub0[B[k]] = 0
    sub0[C[k]] = 0
A, rhs, lin = linsys([coef(co0[0], 2, sub0), coef(co0[1], 2, sub0)], [B[2], C[2]])
B2 = sp.cancel(sp.together(A.LUsolve(-rhs)[0]))
target = sy(2 * (P[0] * U[0] + M[0] * V[0]) / (1 - x * DPHI))
rep(3, "control_p0: B_2 = 2(P0U0 + M0V0)/(1 - xΦ')", okz and B2 != 0 and sp.cancel(sp.together(B2 - target)) == 0,
    "B_2 = %s" % sp.factor(B2))

# ---------------------------------------------------------------- part 4
print("part 4: the Lean definitions against the derivation", flush=True)
Pt12 = namedtuple("Pt12", "p m b bx c cx")
Pt = namedtuple("Pt", "p px pt m mx mt b c")


def P12(**kw):
    return Pt12(**{f: kw.get(f, 0) for f in Pt12._fields})


def PT(**kw):
    return Pt(**{f: kw.get(f, 0) for f in Pt._fields})


def inv(a):
    """Lean's 1/a, with 1/0 = 0."""
    a = sp.sympify(a)
    return sp.Integer(0) if a == 0 else 1 / a


def dP(x_):
    return inv(x_ * (1 - x_ ** 2))


def E1(n_, x_, u):
    return x_ * u.cx - (n_ - 1) * u.c * (u.b - 1)


def E2(n_, x_, u):
    return x_ * u.bx - u.b * (u.p ** 2 + u.m ** 2) + (n_ - 1) * u.b * (u.b - 1)


def E3(n_, x_, w_, u):
    return (x_ * (x_ - u.c) * u.px + w_ * x_ * u.pt - (n_ - 1) * u.c * (u.b - 1) * u.p + u.c * u.p
            - n_ / 2 * u.c * (u.p + u.m))


def E4(n_, x_, w_, u):
    return (x_ * (x_ + u.c) * u.mx + w_ * x_ * u.mt + (n_ - 1) * u.c * (u.b - 1) * u.m - u.c * u.m
            + n_ / 2 * u.c * (u.p + u.m))


def line(u, d, t_):
    return type(u)(*[a + t_ * b for a, b in zip(u, d)])


def smul(E, d):
    return type(d)(*[E * a for a in d])


def lin1(n_, x_, u, d):
    return x_ * d.cx - (n_ - 1) * (d.c * (u.b - 1) + u.c * d.b)


def lin2(n_, x_, u, d):
    return x_ * d.bx - d.b * (u.p ** 2 + u.m ** 2) - 2 * u.b * (u.p * d.p + u.m * d.m) + (n_ - 1) * d.b * (2 * u.b - 1)


def lin3(n_, x_, w_, u, d):
    return (x_ * (x_ - u.c) * d.px - x_ * d.c * u.px + w_ * x_ * d.pt - (n_ - 1) * (d.c * (u.b - 1) + u.c * d.b) * u.p
            - (n_ - 1) * u.c * (u.b - 1) * d.p + d.c * u.p + u.c * d.p - n_ / 2 * d.c * (u.p + u.m)
            - n_ / 2 * u.c * (d.p + d.m))


def lin4(n_, x_, w_, u, d):
    return (x_ * (x_ + u.c) * d.mx + x_ * d.c * u.mx + w_ * x_ * d.mt + (n_ - 1) * (d.c * (u.b - 1) + u.c * d.b) * u.m
            + (n_ - 1) * u.c * (u.b - 1) * d.m - d.c * u.m - u.c * d.m + n_ / 2 * d.c * (u.p + u.m)
            + n_ / 2 * u.c * (d.p + d.m))


def pert12(h_, dPhi, u, v, be, bex, ga, gax):
    k = inv(h_ ** 2) * dPhi
    return Pt12(u, v, be, -k * be + bex, ga, -k * ga + gax)


def pert34(h_, dPhi, u, ux, ut, v, vx, vt, be, ga):
    k = inv(h_ ** 2) * dPhi
    return Pt(u, -k * u + ux, ut, v, -k * v + vx, vt, be, ga)


def S1(X, x_, dPhi, b, c, be, ga, gax):
    return x_ * (X ** 2 * gax - dPhi * ga) - (1 - X ** 2) * (ga * (b - 1) + c * be)


def S2(X, x_, dPhi, p, m, b, u, v, be, bex):
    return (x_ * (X ** 2 * bex - dPhi * be) - X ** 2 * be * (p ** 2 + m ** 2) - 2 * X ** 2 * b * (p * u + m * v)
            + (1 - X ** 2) * be * (2 * b - 1))


def S3(X, x_, w_, dPhi, p, px, m, b, c, u, ux, ut, v, be, ga):
    return (x_ * (x_ - c) * (X ** 2 * ux - dPhi * u) - X ** 2 * x_ * ga * px + X ** 2 * (w_ * x_) * ut
            - (1 - X ** 2) * (ga * (b - 1) + c * be) * p - (1 - X ** 2) * c * (b - 1) * u + X ** 2 * (ga * p + c * u)
            - half * ga * (p + m) - half * c * (u + v))


def S4(X, x_, w_, dPhi, p, m, mx, b, c, u, v, vx, vt, be, ga):
    return (x_ * (x_ + c) * (X ** 2 * vx - dPhi * v) + X ** 2 * x_ * ga * mx + X ** 2 * (w_ * x_) * vt
            + (1 - X ** 2) * (ga * (b - 1) + c * be) * m + (1 - X ** 2) * c * (b - 1) * v - X ** 2 * (ga * m + c * v)
            + half * ga * (p + m) + half * c * (u + v))


def S3_expand_rhs(X, x_, w_, dPhi, p_, px, m_, b_, c, u, ux, ut, v, be_, ga_, mut=False):
    cu = c * v if mut else c * u
    return (x_ * (x_ - c) * (X ** 2 * ux - dPhi * u) + X ** 2 * (w_ * x_) * ut + X ** 2 * cu - half * c * (u + v)
            + X ** 3 * (-(X ** 2 * x_ * ga_ * px) - (1 - X ** 2) * (ga_ * X ** 3 * b_ + c * be_) * X * p_
                        - (1 - X ** 2) * c * b_ * u + X ** 2 * ga_ * X * p_ - half * ga_ * (X * p_ + X * m_)))


def S4_expand_rhs(X, x_, w_, dPhi, p_, m_, mx, b_, c, u, v, vx, vt, be_, ga_, mut=False):
    cv = -c * v if mut else c * v
    return (x_ * (x_ + c) * (X ** 2 * vx - dPhi * v) + X ** 2 * (w_ * x_) * vt - X ** 2 * cv + half * c * (u + v)
            + X ** 3 * (X ** 2 * x_ * ga_ * mx + (1 - X ** 2) * (ga_ * X ** 3 * b_ + c * be_) * X * m_
                        + (1 - X ** 2) * c * b_ * v - X ** 2 * ga_ * X * m_ + half * ga_ * (X * p_ + X * m_)))


def T30(J):
    return -J["x"] * (J["x"] - 1) * J["dPhi"] * J["A"] - (J["A"] + J["B"]) * half


def T40(J):
    return -J["x"] * (J["x"] + 1) * J["dPhi"] * J["B"] + (J["A"] + J["B"]) * half


def T31(J):
    return (-J["x"] * (J["x"] - 1) * J["dPhi"] * J["a1"] - (J["a1"] + J["b1"]) * half - J["x"] * J["G1"] * J["dPhi"] * J["A"]
            + J["x"] * (J["x"] - 1) * J["Ax"] + J["w"] * J["x"] * J["At"] + J["A"] + J["G1"] * (J["A"] + J["B"]) * half)


def T41(J):
    return (-J["x"] * (J["x"] + 1) * J["dPhi"] * J["b1"] + (J["a1"] + J["b1"]) * half + J["x"] * J["G1"] * J["dPhi"] * J["B"]
            + J["x"] * (J["x"] + 1) * J["Bx"] + J["w"] * J["x"] * J["Bt"] - J["B"] - J["G1"] * (J["A"] + J["B"]) * half)


def coeffs(e, X=h):
    e = sp.expand(e)
    return lambda k: e.coeff(X, k)


rep(4, "dP = Φ' of eq:Phi", sp.cancel(sp.together(dP(x) - DPHI)) == 0, "Φ' = %s" % sp.factor(DPHI))
ps = sp.symbols("p px pt m mx mt b bx c cx")
sp_, spx, spt, sm, smx, smt, sb, sbx, sc, scx = ps
ds = sp.symbols("dp dpx dpt dm dmx dmt db dbx dc dcx")
dp_, dpx, dpt, dm, dmx, dmt, db, dbx, dc, dcx = ds
ns, xs, ws, hs = sp.symbols("n_ x_ w_ h_")
u12, d12 = Pt12(sp_, sm, sb, sbx, sc, scx), Pt12(dp_, dm, db, dbx, dc, dcx)
u34, d34 = Pt(sp_, spx, spt, sm, smx, smt, sb, sc), Pt(dp_, dpx, dpt, dm, dmx, dmt, db, dc)
pf, mf, bf, cf = (sp.Function(s_)(x, th) for s_ in "pmbc")
pt_rep = {sp.Derivative(pf, x): spx, sp.Derivative(pf, th): spt, sp.Derivative(mf, x): smx, sp.Derivative(mf, th): smt,
          sp.Derivative(bf, x): sbx, sp.Derivative(cf, x): scx}
paper = [e.subs(pt_rep).subs({pf: sp_, mf: sm, bf: sb, cf: sc}).subs({x: xs, w: ws})
         for e in eqs(pf, mf, bf, cf, F, w, ns)]                                # the same transcription as (1)
assert not any(e.has(sp.Derivative) or e.has(x) for e in paper)
lean_E = [E1(ns, xs, u12), E2(ns, xs, u12), E3(ns, xs, ws, u34), E4(ns, xs, ws, u34)]
rep(4, "E1-E4 are eq:E12-eq:E4", all(sp.expand(a - b) == 0 for a, b in zip(paper, lean_E)))
ders = [sp.diff(E1(ns, xs, line(u12, d12, t)), t).subs(t, 0), sp.diff(E2(ns, xs, line(u12, d12, t)), t).subs(t, 0),
        sp.diff(E3(ns, xs, ws, line(u34, d34, t)), t).subs(t, 0),
        sp.diff(E4(ns, xs, ws, line(u34, d34, t)), t).subs(t, 0)]
lins = [lin1(ns, xs, u12, d12), lin2(ns, xs, u12, d12), lin3(ns, xs, ws, u34, d34), lin4(ns, xs, ws, u34, d34)]
rep(4, "lin_i = d/dt E_i(u + tδ) at 0", all(sp.expand(a - b) == 0 for a, b in zip(ders, lins)))
qs = sp.symbols("u ux ut v vx vt be bex ga gax dPhi")
qu, qux, qut, qv, qvx, qvt, qbe, qbex, qga, qgax, qdPhi = qs
links = [
    S1(hs, xs, qdPhi, sb, sc, qbe, qga, qgax) - hs ** 2 * lin1(1 / hs ** 2, xs, u12, pert12(hs, qdPhi, qu, qv, qbe, qbex, qga, qgax)),
    S2(hs, xs, qdPhi, sp_, sm, sb, qu, qv, qbe, qbex)
    - hs ** 2 * lin2(1 / hs ** 2, xs, u12, pert12(hs, qdPhi, qu, qv, qbe, qbex, qga, qgax)),
    S3(hs, xs, ws, qdPhi, sp_, spx, sm, sb, sc, qu, qux, qut, qv, qbe, qga)
    - hs ** 2 * lin3(1 / hs ** 2, xs, ws, u34, pert34(hs, qdPhi, qu, qux, qut, qv, qvx, qvt, qbe, qga)),
    S4(hs, xs, ws, qdPhi, sp_, sm, smx, sb, sc, qu, qv, qvx, qvt, qbe, qga)
    - hs ** 2 * lin4(1 / hs ** 2, xs, ws, u34, pert34(hs, qdPhi, qu, qux, qut, qv, qvx, qvt, qbe, qga))]
rep(4, "S_i = h² lin_i(1/h², pert) (S1_link-S4_link)", all(sp.cancel(sp.together(e)) == 0 for e in links))
a_ = sp.symbols("p1 m1 b1 be1 ga1")
rep(4, "S3_expand, S4_expand are identities",
    sp.expand(S3(h, xs, ws, qdPhi, h * a_[0], spx, h * a_[1], 1 + h ** 3 * a_[2], sc, qu, qux, qut, qv, h ** 3 * a_[3],
                 h ** 3 * a_[4])
              - S3_expand_rhs(h, xs, ws, qdPhi, a_[0], spx, a_[1], a_[2], sc, qu, qux, qut, qv, a_[3], a_[4])) == 0
    and sp.expand(S4(h, xs, ws, qdPhi, h * a_[0], h * a_[1], smx, 1 + h ** 3 * a_[2], sc, qu, qv, qvx, qvt,
                     h ** 3 * a_[3], h ** 3 * a_[4])
                  - S4_expand_rhs(h, xs, ws, qdPhi, a_[0], a_[1], smx, a_[2], sc, qu, qv, qvx, qvt, a_[3], a_[4])) == 0)


def dxs(f):
    return sp.diff(f, x)


def dts(f):
    return sp.diff(f, th)


serU, serV, serB, serC = ser(U), ser(V), ser(B), ser(C)
SL = [S1(h, x, dP(x), bb, cb, serB, serC, dxs(serC)),
      S2(h, x, dP(x), pb, mb, bb, serU, serV, serB, dxs(serB)),
      S3(h, x, w, dP(x), pb, dxs(pb), mb, bb, cb, serU, dxs(serU), dts(serU), serV, serB, serC),
      S4(h, x, w, dP(x), pb, mb, dxs(mb), bb, cb, serU, serV, dxs(serV), dts(serV), serB, serC)]
bad = []
for i, e in enumerate(SL):
    c_ = coeffs(e)
    for k in range(K + 1):
        if not zero(c_(k) - CO[i].get(k, 0)):
            bad.append((i + 1, k))
rep(4, "S_i on the series of (1) = the derivation, orders ≤ K", not bad, "differing (i, k): %s" % bad[:12])
ok1 = ok2_ = True
for k in range(K + 1):
    jj = max(0, k - 2)
    sub = {f: 0 for f in B[:k] + C[:k] + U[:jj] + V[:jj]}
    ok1 &= zero(coef(CO[0], k, sub) - (-x * dP(x) * C[k] - B[k]))
    ok2_ &= zero(coef(CO[1], k, sub) - (1 - x * dP(x)) * B[k])
rep(4, "coeffS1, coeffS2 hold on the derivation", ok1 and ok2_, "k = 0..%d, j = max(0, k - 2)" % K)
ok3 = True
for j in (0, 1, 2):
    sub = {f: 0 for f in B[:j + 3] + C[:j + 3] + U[:j] + V[:j]}
    J = dict(x=x, w=w, dPhi=dP(x), G1=F ** 2 * (1 - x ** 2), A=U[j], Ax=dxs(U[j]), At=dts(U[j]), B=V[j], Bx=dxs(V[j]),
             Bt=dts(V[j]), a1=U[j + 2], b1=V[j + 2])
    ok3 &= zero(coef(CO[2], j, sub) - T30(J)) and zero(coef(CO[2], j + 2, sub) - T31(J))
    ok3 &= zero(coef(CO[3], j, sub) - T40(J)) and zero(coef(CO[3], j + 2, sub) - T41(J))
rep(4, "coeffS3, coeffS4 hold on the derivation", ok3, "j = 0, 1, 2")
print("    parts 1-4 in %.1f s" % (time.time() - T0), flush=True)

# ---------------------------------------------------------------- part 5
print("part 5: the mutated statements at their points", flush=True)
W = {}


def Wt(name, true_ok, mut_false, info=""):
    """true_ok: the true statement holds at the point (or its hypotheses fail); mut_false: the mutated one fails."""
    if MUT == "wit":
        mut_false = not true_ok
    W[name] = bool(true_ok) and bool(mut_false)
    rep(5, name, W[name], info)


R = sp.Rational
Z = sp.Integer(0)
q0 = (half, Z)


def in_strip(q):
    return 0 < q[0] < 1


# hasDerivAt_E1: u.b = u.c = 1, d.b = 1
u, d = P12(b=1, c=1), P12(b=1)
der = sp.diff(E1(ns, xs, line(u, d, t)), t).subs(t, 0)
Wt("hasDerivAt_E1", sp.expand(der - lin1(ns, xs, u, d)) == 0, sp.expand(der - lin1(ns + 1, xs, u, d)).is_nonzero,
   "derivative %s, mutated %s" % (sp.expand(der), sp.expand(lin1(ns + 1, xs, u, d))))
u, d = P12(b=1), P12(b=1)
der = sp.diff(E2(2, xs, line(u, d, t)), t).subs(t, 0)
Wt("hasDerivAt_E2", der == lin2(2, xs, u, d), der != 2 * lin2(2, xs, u, d), "derivative %s, mutated %s"
   % (der, 2 * lin2(2, xs, u, d)))
u, d = P12(b=1, c=1), P12(b=1)
l_ = lin1(2, xs, u, smul(2, d))
Wt("lin1_smul", l_ == 2 * lin1(2, xs, u, d), l_ != 4 * lin1(2, xs, u, d), "%s against %s" % (l_, 4 * lin1(2, xs, u, d)))
u, d = P12(b=1), P12(b=1)
l_ = lin2(2, xs, u, smul(0, d))
Wt("lin2_smul", l_ == 0 * lin2(2, xs, u, d), l_ != 1 * lin2(2, xs, u, d), "%s against %s" % (l_, lin2(2, xs, u, d)))
H = sp.Integer(2)
s_ = S1(H, 0, 0, 1, 1, 1, 0, 0)
l_ = lin1(1 / H ** 2, 0, P12(b=1, c=1), pert12(H, 0, 0, 0, 1, 0, 0, 0))
Wt("S1_link", s_ == H ** 2 * l_, s_ != H * l_, "%s against %s" % (s_, H * l_))
s_ = S2(H, 0, 0, 0, 0, 1, 0, 0, 1, 0)
u = P12(b=1)
dd = pert12(H, 0, 0, 0, 1, 0, 0, 0)
Wt("S2_link", s_ == H ** 2 * lin2(1 / H ** 2, 0, u, dd), s_ != H ** 2 * lin2(1 / H, 0, u, dd),
   "%s against %s" % (s_, H ** 2 * lin2(1 / H, 0, u, dd)))
H = Z
s_ = S3(H, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
r_ = H ** 2 * lin3(inv(H ** 2), 0, 0, PT(b=1, c=1), pert34(H, 0, 1, 0, 0, 0, 0, 0, 0, 0))
Wt("S3_link", not (H != 0), (H != 1) and s_ != r_, "S3 = %s, h²·lin3 = %s" % (s_, r_))
H = sp.Integer(1)
s_ = S4(H, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
dd = pert34(H, 0, 1, 0, 0, 0, 0, 0, 0, 0)
Wt("S4_link", s_ == H ** 2 * lin4(1 / H ** 2, 0, 0, PT(b=1, c=1), dd),
   s_ != H ** 2 * lin4(1 / H ** 2 + 1, 0, 0, PT(b=1, c=1), dd), "%s against %s"
   % (s_, H ** 2 * lin4(1 / H ** 2 + 1, 0, 0, PT(b=1, c=1), dd)))
s_ = S1(0, 0, 1, 0, 0, 0, 1, 0)
Wt("S1_map", s_ == S1(0, 0, 1, 0, 0, 0, 1, 0), s_ != S1(0, 1, 1, 0, 0, 0, 1, 0),
   "%s against %s" % (s_, S1(0, 1, 1, 0, 0, 0, 1, 0)))
s_ = S2(1, 0, 0, 1, 0, 1, 1, 0, 0, 0)
Wt("S2_map", s_ == S2(1, 0, 0, 1, 0, 1, 1, 0, 0, 0), s_ != S2(1, 0, 0, 1, 0, 1, 0, 1, 0, 0),
   "%s against %s" % (s_, S2(1, 0, 0, 1, 0, 1, 0, 1, 0, 0)))
s_ = S3(0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
m_ = S3(0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0)
Wt("S3_map", True, s_ != m_, "%s against %s" % (s_, m_))
s_ = S4(0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
m_ = S4(0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0)
Wt("S4_map", True, s_ != m_, "%s against %s" % (s_, m_))
H = sp.Integer(2)
s_ = S3(H, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
l_ = lin3(1 / H ** 2, 0, 0, PT(b=1, c=1), pert34(H, 0, 1, 0, 0, 0, 0, 0, 0, 0))
Wt("S3_trunc", s_ == H ** 2 * l_, s_ != H * l_, "%s against %s" % (s_, H * l_))
X0 = Z
s_ = S3(X0, 0, 0, 0, 0, 0, 0, 1, 1, X0 ** 0 * 1, 0, 0, 0, 0, 0)
Wt("S3_shift", s_ == X0 ** 0 * S3(X0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0),
   s_ != X0 ** 1 * S3(X0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0), "%s against 0" % s_)
s_ = S4(X0, 0, 0, 0, 0, 0, 0, 1, 1, 0, X0 ** 1 * 1, 0, 0, 0, 0)
r_ = X0 ** 0 * S4(X0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0)
Wt("S4_shift", S4(X0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0) == r_, s_ != r_, "%s against %s" % (s_, r_))
c_ = coeffs(S1(h, 0, 0, 1, 1, 1, 0, 0))(0)
Wt("coeffS1", c_ == -0 * 0 * 0 - 1, c_ != -0 * 0 * 0 + 1, "%s against 1" % c_)
c_ = coeffs(S2(h, 0, 0, h, h, 1, 1, 0, 0, 0))(3)
Wt("coeffS2", not (3 < 0 + 3), (3 < 0 + 4) and c_ != (1 - 0) * 0, "order 3 of S2 = %s" % c_)
lhs = S3(h, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0)
Wt("S3_expand", sp.expand(lhs - S3_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0)) == 0,
   coeffs(lhs)(2) != coeffs(S3_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, mut=True))(2),
   "%s against %s" % (coeffs(lhs)(2), coeffs(S3_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, mut=True))(2)))
lhs = S4(h, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0)
Wt("S4_expand", sp.expand(lhs - S4_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0)) == 0,
   coeffs(lhs)(2) != coeffs(S4_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, mut=True))(2),
   "%s against %s" % (coeffs(lhs)(2), coeffs(S4_expand_rhs(h, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, mut=True))(2)))
c_ = coeffs(S3(h, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0))(0)
Wt("coeff0S3", c_ == -(0 + 1) * half, c_ != -(0 - 1) * half, "%s against %s" % (c_, half))
c_ = coeffs(S3(h, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0))(2)
Wt("coeff2S3", c_ == 1, c_ != -1, "%s against -1" % c_)
c_ = coeffs(S4(h, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0))(0)
Wt("coeff0S4", c_ == -1 * 2 * 1 * 1 + half, c_ != -1 * 0 * 1 * 1 + half, "%s against %s" % (c_, half))
c_ = coeffs(S4(h, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0))(2)
Wt("coeff2S4", c_ == -1, c_ != 1, "%s against 1" % c_)
J0 = dict(x=0, w=0, dPhi=0, G1=0, A=1, Ax=0, At=0, B=0, Bx=0, Bt=0, a1=0, b1=0)
cs = coeffs(S3(h, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0))
Wt("coeffS3", cs(0) == T30(J0) and cs(2) == T31(J0), cs(0) == T30(J0) and cs(1) != T31(J0),
   "order 1 = %s, T31 = %s" % (cs(1), T31(J0)))
J0 = dict(x=0, w=0, dPhi=0, G1=0, A=0, Ax=0, At=0, B=0, Bx=0, Bt=0, a1=0, b1=0)
cs = coeffs(S4(h, 0, 0, 0, h, 0, 0, 1, 1, 0, 0, 0, 0, 0, h))
Wt("coeffS4", True, cs(0) == T40(J0) and cs(2) != T41(J0), "order 2 = %s, T41 = %s (X³ does not divide γ = X)"
   % (cs(2), T41(J0)))
# zs
Wt("isOpen_strip", in_strip(q0), all(in_strip((R(1, k + 1), 0)) for k in range(1, 50)) and not in_strip((0, 0)),
   "(1/(k + 1), 0) → (0, 0)")
Wt("mem_strip", not (0 < 0 < 1), (0 <= 0 <= 1) and not in_strip((0, 0)), "x = 0")
Wt("dvd_mk", not all(1 == 0 for i in range(1)), all(1 == 0 for i in range(0)) and 1 != 0, "k = 1, f = 1")
fdx = sp.diff((x - half) ** 2, x).subs(x, R(3, 4))
Wt("dxt_zero", R(1, 16) != 0, all(sp.Max(xv - half, 0) ** 2 == 0 for xv in (R(1, 8), R(1, 4), R(3, 8))) and fdx != 0,
   "∂ₓf(3/4, 0) = %s" % fdx)
Wt("dvd_ser", (R(1, 4) - half) != 0, (half - half) == 0 and sp.diff(x - half, x) != 0, "every ∂ₓfᵢ = 1")
Wt("xdP", half * dP(half) == 1 / (1 - half ** 2), half * dP(half) != 1 / (1 + half ** 2),
   "%s against %s" % (half * dP(half), 1 / (1 + half ** 2)))
Wt("xdP_ne", not (0 < 0), Z * dP(Z) == 0, "x = 0: xΦ' = 0")
xr = 1 / sp.sqrt(2)
Wt("one_sub_xdP", sp.simplify(1 - xr * dP(xr)) != 0, sp.simplify(2 - xr * dP(xr)) == 0, "xΦ' = %s" % sp.simplify(xr * dP(xr)))
Wt("dP_mul", half * (1 - half ** 2) * dP(half) == 1, half * (1 + half ** 2) * dP(half) != 1,
   "%s" % (half * (1 + half ** 2) * dP(half)))


def wave_ok(k0, fu, fv, fvx=None):
    """The four series S_i of the wave at x (symbolic): every coefficient 0."""
    fvx = sp.diff(fv, x) if fvx is None else fvx
    u_, ux_, v_, vx_ = h ** k0 * fu, h ** k0 * sp.diff(fu, x), h ** k0 * fv, h ** k0 * fvx
    S = [S1(h, x, dP(x), 1, 1, 0, 0, 0), S2(h, x, dP(x), 0, 0, 1, u_, v_, 0, 0),
         S3(h, x, 0, dP(x), 0, 0, 0, 1, 1, u_, ux_, 0, v_, 0, 0), S4(h, x, 0, dP(x), 0, 0, 0, 1, 1, u_, v_, vx_, 0, 0, 0)]
    return all(sp.cancel(sp.together(c)) == 0 for e in S for c in sp.Poly(sp.expand(e), h).all_coeffs()), S


bg0_ok = all([0 % 1 == 0, 0 == 0, 1 - 1 == 0, 1 == 1, 0 == 0, 0 == -(0 ** 2 * (1 - x ** 2))])
solves0, _ = wave_ok(0, fU_, fV_)
U0q = fU_.subs(x, half)
V0q = fV_.subs(x, half)
Wt("bc_vanish", bg0_ok and solves0, bg0_ok and solves0 and U0q != 0, "the wave solves: %s; U₀(1/2, 0) = %s"
   % (solves0, U0q))
Jw = dict(x=half, w=0, dPhi=dP(half), G1=0, A=U0q, Ax=sp.diff(fU_, x).subs(x, half), At=0, B=V0q,
          Bx=sp.diff(fV_, x).subs(x, half), Bt=0, a1=0, b1=0)
Ts = [T30(Jw), T31(Jw), T40(Jw), T41(Jw)]
Wt("orders_vanish", all(v == 0 for v in Ts), all(v == 0 for v in Ts) and U0q != 0, "T30, T31, T40, T41 = %s" % Ts)
tr = sp.simplify(x * (1 - x ** 2) * sp.diff(fU_, x) - (1 + x) * fU_)
Wt("lowest", V0q == U0q * (1 - half) / (1 + half) and tr == 0, V0q != U0q, "%s against %s" % (V0q, U0q))
fastl = sp.simplify((sp.exp(-2 * (sp.log(x) - sp.log(1 - x ** 2) / 2)) * (fU_ - fV_)))
Wt("no_fast_mode", not (2 < 2), (2 <= 2) and fastl == 2 and solves0 and U0q != 0, "fast mode %s, U₀(1/2, 0) = %s"
   % (fastl, U0q))
Wt("wave_off", not (0 != 0), (0 != 0 + 1) and 1 != 0, "j = k₀ = 0, f = 1")
Wt("mono_eq", h ** 0 * 1 == 1, h ** 1 * 1 != 1, "1 against X")
Wt("ser_wave", h ** 0 * 1 == 1, h ** 1 * 1 != 1, "1 against X")
dxU = sp.diff(fU_, x).subs(x, half)
Wt("serx_wave", dxU == sp.diff(fU_, x).subs(x, half), dxU != U0q, "%s against %s" % (dxU, U0q))
Wt("sert_wave", sp.diff(fU_, th) == 0, sp.diff(fU_, th).subs(x, half) != dxU, "0 against %s" % dxU)
Wt("ser_zero", True, 1 != 0, "coefficient 0 of the series is 1")
lim = sp.limit(fU_, x, 1, "-")
Wt("fU_diff", not (0 < 1 < 1), (0 < 1 < 2) and lim == sp.oo, "x/(1 - x) → %s as x → 1⁻" % lim)
Wt("dx_fU", dxU == 1 / (1 - half) ** 2, dxU != 1 / (1 - half), "%s against %s" % (dxU, 1 / (1 - half)))
dxV = sp.diff(fV_, x).subs(x, half)
Wt("dx_fV", dxV == 1 / (1 + half) ** 2, dxV != 1 / (1 + half), "%s against %s" % (dxV, 1 / (1 + half)))
okw, _ = wave_ok(0, fU_, fV_)
_, Sm = wave_ok(0, fU_, x / (1 - x), fvx=sp.diff(fV_, x))
c3 = sp.simplify(coeffs(Sm[2])(0).subs(x, half))
Wt("wave_S3", okw, c3 != 0, "order 0 of S3 = %s" % c3)
_, Sm = wave_ok(0, fU_, fV_, fvx=1 / (1 - x) ** 2)
c4 = sp.simplify(coeffs(Sm[3])(2).subs(x, half))
Wt("wave_S4", okw, c4 != 0, "order 2 of S4 = %s" % c4)
_, Sm = wave_ok(0, fV_, fU_)
c3 = sp.simplify(coeffs(Sm[2])(0).subs(x, half))
Wt("wave_solves", okw, c3 != 0, "order 0 of S3 = %s" % c3)
Wt("bg0", 0 == -(0 ** 2 * (1 - half ** 2)), 0 != -(1 ** 2 * (1 - half ** 2)), "0 against %s" % (-(1 - half ** 2)))
ab = sp.Abs(x - half)
lq, rq = sp.limit((ab - 0) / (x - half), x, half, "-"), sp.limit((ab - 0) / (x - half), x, half, "+")
Wt("wave_diff", lq != rq, sp.limit(ab, x, half) == ab.subs(x, half) and lq != rq,
   "|x - 1/2| at 1/2: one-sided slopes %s, %s" % (lq, rq))
PhiL = sp.log(half) - sp.log(1 - half ** 2) / 2
v2 = sp.simplify(sp.exp(-2 * PhiL) * (U0q - V0q))
v3 = sp.simplify(sp.exp(-3 * PhiL) * (U0q - V0q))
Wt("free_fast", v2 == 2, v3 != 2, "%s against 2" % v3)

names = []
for suf in ("zr", "zs"):
    for l in REVIEW[suf].split("\n"):
        mm = re.match(r"theorem wrong_(\S+)", l)
        if mm:
            names.append(mm.group(1))
same = sorted(names) == sorted(W)
rep(5, "tested names = the files' breaks", same, "%d breaks, %d witnesses; missing %s, extra %s"
    % (len(names), len(W), sorted(set(names) - set(W)), sorted(set(W) - set(names))))
parts = sorted({p for p, _ in fails})
print("%s (%d failures; parts %s); mutate=%s; %.1f s" % ("FAIL" if fails else "PASS", len(fails), parts, MUT or "none",
                                                          time.time() - T0))
sys.exit(1 if fails else 0)
