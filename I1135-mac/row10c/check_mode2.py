"""Independent check of FORMAL.md row 10 (c), the lambda = 2 mode (Lambda2Linear.lean), in sympy.

(A) Phi solves the linearized inner equations at lambda = 2 modulo the inner system: the three equations are solved for
    the pivots y_theta, sigma_theta, c_xi, every derivative of a pivot is replaced by the derivative of its solution,
    and LinE_k(Phi) must reduce to 0 for generic y, sigma, c, P (no combination coefficients are used).
(B) The family derivative: for concrete y, sigma, c, P, the eps-derivative at 0 of the inner fields of
    Y(s + eps, T(t)), S(s + eps, T(t)), T'(t) C(s + eps, T(t)), T = t + eps eta, eta = P(theta(t))/(-t), times t^2,
    must equal Phi_y, Phi_sigma, Phi_c at random points (mpmath, 50 digits, tolerance 1e-40).
(C) LinE_k is the eps-derivative at 0 of E_k at (y, sigma, c) + eps e^{l theta/omega}(u, v, w), divided by
    e^{l theta/omega}, for generic fields (exact).
(D) The exact solution y = sqrt 2, sigma = 0, c = xi solves the inner system, and with P = 0 its mode has
    LinE1 = (2 - l) sqrt(2)/xi, so it fails at l = 1 (control_lambda_one).

--mutate=etaprime (P - omega P' in Phi_c), sigw (xi sigma_xi - sigma in Phi_sigma), lam (l = 1 in (A)), minus
(T = t - eps eta in (B)), cubic (y^2/2 - 1 for 3y^2/2 - 1 in LinE2), lterm (no l xi u in LinE1): each must fail.
"""
import argparse
import random
import sys

import mpmath as mp
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument("--mutate", default="", choices=["", "etaprime", "sigw", "lam", "minus", "cubic", "lterm"])
mut = ap.parse_args().mutate

x, th, w, l, eps = sp.symbols('xi theta omega l eps')
R = sp.Rational
fails = []


def L(f):
    return x**2*sp.diff(f, x) + w*x*sp.diff(f, th)


def E(y, s, c):
    return (L(y) - c*s,
            L(s) - (c*x*sp.diff(y, x) + c*(y**2/2 - 1)*y),
            x*sp.diff(c, x) - c*y**2/2)


def Phi(y, s, c, P):
    X = lambda f: x*sp.diff(f, x) + w*sp.diff(f, th)
    sw = 1 if mut == "sigw" else 2
    sg = -1 if mut == "etaprime" else 1
    return ((x*sp.diff(y, x) - y)/x**2 + P*X(y),
            (x*sp.diff(s, x) - sw*s)/x**2 + P*X(s),
            sp.diff(c, x)/x + (P + sg*w*sp.diff(P, th))*c + P*X(c))


def LinE(lam, y, s, c, u, v, ww):
    """The Lean definitions LinE1, LinE2, LinE3, transcribed."""
    k = (R(1, 2) if mut == "cubic" else R(3, 2))
    lt = 0 if mut == "lterm" else 1
    return (L(u) + lt*lam*x*u - (ww*s + c*v),
            L(v) + lam*x*v - (ww*(x*sp.diff(y, x) + (y**2/2 - 1)*y) + c*(x*sp.diff(u, x) + (k*y**2 - 1)*u)),
            x*sp.diff(ww, x) - (ww*y**2/2 + c*y*u))


# (A) reduction modulo the inner system, generic fields
yF, sF, cF, PF = sp.Function('y'), sp.Function('sigma'), sp.Function('c'), sp.Function('P')
y, s, c, P = yF(x, th), sF(x, th), cF(x, th), PF(th)
piv = {yF: (th, (c*s - x**2*sp.diff(y, x))/(w*x)),
       sF: (th, (c*x*sp.diff(y, x) + c*(y**2/2 - 1)*y - x**2*sp.diff(s, x))/(w*x)),
       cF: (x, c*y**2/(2*x))}


def reduce(e):
    for _ in range(50):
        rep = {}
        for d in e.atoms(sp.Derivative):
            f = d.expr.func
            if f not in piv:
                continue
            var, sol = piv[f]
            vc = dict(d.variable_count)
            if vc.get(var, 0) == 0:
                continue
            vc[var] -= 1
            rest = [(v, n) for v, n in vc.items() if n > 0]
            rep[d] = sp.diff(sol, *rest) if rest else sol
        if not rep:
            return e
        e = e.xreplace(rep)
    raise RuntimeError("reduction did not terminate")


lamA = 1 if mut == "lam" else 2
u, v, ww = Phi(y, s, c, P)
for k, Lk in enumerate(LinE(lamA, y, s, c, u, v, ww), 1):
    r = sp.simplify(sp.together(reduce(sp.expand(Lk))))
    ok = r == 0
    print(f"(A) LinE{k}(Phi) at l = {lamA} modulo the inner system: {'0' if ok else 'NONZERO'}")
    if not ok:
        fails.append(f"A{k}")

# (B) the family derivative, concrete fields at random points
ss, tt = sp.symbols('s t')
y0 = x**2*sp.sin(th) + sp.exp(x*th/3) + x
s0 = x*sp.cos(2*th) + x**3/5 + th
c0 = sp.exp(-x)*sp.cos(th) + x**2*th/7 + 2
P0 = sp.cos(th) + th**2/5 + R(1, 3)
xif = lambda a, b: sp.sqrt(2*a)/(-b)
thf = lambda b: -w*sp.log(-b)
eta = P0.subs(th, thf(tt))/(-tt)
sgn = -1 if mut == "minus" else 1
T = tt + sgn*eps*eta
sq0, tq0 = (x*sp.exp(-th/w))**2/2, -sp.exp(-th/w)
famY = sp.sqrt(ss)*y0.subs({x: xif(ss + eps, T), th: thf(T)}, simultaneous=True)/sp.sqrt(ss + eps)
famS = ss*s0.subs({x: xif(ss + eps, T), th: thf(T)}, simultaneous=True)/(ss + eps)
famC = sp.diff(T, tt)*c0.subs({x: xif(ss + eps, T), th: thf(T)}, simultaneous=True)
Py, Ps, Pc = Phi(y0, s0, c0, P0)
rnd = random.Random(1135)
mp.mp.dps = 50
worst = [0, 0, 0]
for _ in range(6):
    pt = {x: sp.Rational(rnd.randint(2, 40), 10), th: sp.Rational(rnd.randint(-30, 30), 10),
          w: sp.Rational(rnd.choice([-1, 1])*rnd.randint(3, 40), 10)}
    st = {ss: sq0.subs(pt), tt: tq0.subs(pt)}
    for i, (fam, Ph) in enumerate(((famY, Py), (famS, Ps), (famC, Pc))):
        d = sp.diff(fam, eps).subs(eps, 0).subs(pt).subs(st)
        lhs = sp.N(d*st[tt]**2, 50)
        rhs = sp.N(Ph.subs(pt), 50)
        worst[i] = max(worst[i], abs(lhs - rhs))
for name, e in zip(("y", "sigma", "c"), worst):
    ok = e < 1e-40
    print(f"(B) t^2 d/deps {name} - Phi_{name}: max {sp.N(e, 3)} over 6 points: {'OK' if ok else 'BAD'}")
    if not ok:
        fails.append(f"B{name}")

# (C) LinE_k as the eps-derivative of E_k, generic fields
uF, vF, wF = sp.Function('u'), sp.Function('v'), sp.Function('w')
uu, vv, wv = uF(x, th), vF(x, th), wF(x, th)
ex = sp.exp(l*th/w)
Ep = E(y + eps*ex*uu, s + eps*ex*vv, c + eps*ex*wv)
for k, (Ek, Lk) in enumerate(zip(Ep, LinE(l, y, s, c, uu, vv, wv)), 1):
    r = sp.simplify(sp.diff(Ek, eps).subs(eps, 0)/ex - Lk)
    ok = r == 0
    print(f"(C) d/deps E{k} / e^(l theta/omega) - LinE{k}: {'0' if ok else 'NONZERO'}")
    if not ok:
        fails.append(f"C{k}")

# (D) the exact solution and the lambda = 1 control
ye, se, ce = sp.sqrt(2) + 0*x, sp.Integer(0) + 0*x, x
res = [sp.simplify(e) for e in E(ye, se, ce)]
u, v, ww = Phi(ye, se, ce, sp.Integer(0))
L1 = sp.simplify(LinE(l, ye, se, ce, u, v, ww)[0])
okD = all(r == 0 for r in res) and sp.simplify(L1 - (2 - l)*sp.sqrt(2)/x) == 0
print(f"(D) E(sqrt 2, 0, xi) = {res}; LinE1 of its P = 0 mode at l: {L1} ({'OK' if okD else 'BAD'})")
if not okD:
    fails.append("D")

print("FAIL " + ", ".join(fails) if fails else "PASS")
sys.exit(1 if fails else 0)
