#!/usr/bin/env python3
"""#1152 probe 3: what the sonic line x = c is, in the gauge of hp/src/model.rs (checked symbolically).

    python3 p3_gauge.py                 # exit 0 if every check holds
    python3 p3_gauge.py --mutate=cross  # the cross term -2x dtau dx replaced by -x dtau dx: (a) and (b) must FAIL
    python3 p3_gauge.py --mutate=wave   # the 3+1 radial operator in (d): (d) must FAIL

hp's metric (notes/RT_FORMULATION.md section 1):
    ds^2 = e^(-2 tau) [ a^2 ((x^2 - c^2) dtau^2 - 2 x dtau dx + dx^2) + x^2 dOmega_n^2 ].
(a) With R = x e^(-tau) and t = T* - e^(-tau) it is polar-areal: -(a c)^2 dt^2 + a^2 dR^2 + R^2 dOmega^2 (no dt dR term).
(b) Radial null directions: dx/dtau = x - c or x + c. So x = c is where one family of radial null rays keeps
    R / (T* - t) fixed; at the self-similarity horizon x = c = 1 that family generates the past light cone.
(c) The p equation x (x - c) p_x = -omega x p_tau + ... is transport along V = (omega x, x (x - c)) in (tau, x);
    V does not vanish at x = c > 0, so x = c is a singular point of the march in x, not of the equation in the plane.
(d) At n = 1 (D = 3) the scalar obeys the flat 2+1 wave equation (notes/LOW_D.md section 6). Its CSS solution
    phi = -k ln(-t + sqrt(t^2 - r^2)) solves it, equals -k ln(-t) + f(x) with f = -k ln(1 + sqrt(1 - x^2)), x = r/(-t),
    is even in r at the centre, and f'(x) sqrt(1 - x^2) -> k != 0 at x -> 1: a square-root branch at the light cone in x.
    --mutate=wave uses the 3+1 operator (phi_r coefficient 2/r) for (d), which must then FAIL.
"""
import sys
import sympy as sp

mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
tau, x, a, c, om = sp.symbols("tau x a c omega", positive=True)
R, t, Ts = sp.symbols("R t T_star", positive=True)
cross = -x if mut == "cross" else -2 * x
ok = True

# metric components in (tau, x), radial part, times e^(-2 tau)
g = sp.exp(-2 * tau) * a ** 2 * sp.Matrix([[x ** 2 - c ** 2, cross / 2], [cross / 2, 1]])
# (a) change of variables (tau, x) -> (t, R): tau = -ln(T* - t), x = R / (T* - t)
TAU = -sp.log(Ts - t)
X = R / (Ts - t)
J = sp.Matrix([[sp.diff(TAU, t), sp.diff(TAU, R)], [sp.diff(X, t), sp.diff(X, R)]])
gs = sp.simplify((J.T * g.subs({tau: TAU, x: X}) * J))
checks = {
    "(a) g_tt + (a c)^2": sp.simplify(gs[0, 0] + (a * c) ** 2),
    "(a) g_tR": sp.simplify(gs[0, 1]),
    "(a) g_RR - a^2": sp.simplify(gs[1, 1] - a ** 2),
    "(a) angular: e^(-2 tau) x^2 - R^2": sp.simplify((sp.exp(-2 * tau) * x ** 2).subs({tau: TAU, x: X}) - R ** 2),
}
# (b) null directions: g(v, v) = 0 for v = (1, s), s = dx/dtau
s = sp.Symbol("s")
roots = sp.solve(sp.simplify(g[0, 0] + 2 * g[0, 1] * s + g[1, 1] * s ** 2), s)
checks["(b) null roots - {x - c, x + c}"] = 0 if set(sp.simplify(r) for r in roots) == {x - c, x + c} else roots
for k, v in checks.items():
    good = v == 0
    ok &= good
    print(f"{k}: {'0' if good else v}")
# (c) the p characteristic field at x = c
V = sp.Matrix([om * x, x * (x - c)])
Vc = V.subs(x, c)
good = Vc[0] != 0
ok &= good
print(f"(c) V at x = c: {tuple(Vc)} -> {'nonzero' if good else 'ZERO'}")
# (d) the free CSS wave at D = 3
k, T, r = sp.symbols("k T r", positive=True)                 # T = -t > r inside the light cone
phi = -k * sp.log(T + sp.sqrt(T ** 2 - r ** 2))
coef = 2 if mut == "wave" else 1
wave = sp.simplify(sp.diff(phi, T, 2) - sp.diff(phi, r, 2) - coef * sp.diff(phi, r) / r)   # d_t^2 = d_T^2
good = wave == 0
ok &= good
print(f"(d) flat 2+1 wave operator on phi: {'0' if good else wave}")
f = -k * sp.log(1 + sp.sqrt(1 - x ** 2))
good = sp.simplify(sp.expand_log(phi - (-k * sp.log(T) + f.subs(x, r / T)), force=True)) == 0
ok &= good
print(f"(d) phi = -k ln(-t) + f(r/(-t)): {'yes' if good else 'NO'}")
lim = sp.limit(sp.diff(f, x) * sp.sqrt(1 - x ** 2), x, 1, "-")
good = lim == k
ok &= good
print(f"(d) f'(x) sqrt(1 - x^2) at x -> 1: {lim} -> {'branch (1 - x)^(-1/2)' if good else 'NO BRANCH'}")
good = sp.simplify(sp.diff(f, x).subs(x, 0)) == 0 and sp.simplify(f.subs(x, -x) - f) == 0
ok &= good
print(f"(d) f even, f'(0) = 0 (regular centre): {'yes' if good else 'NO'}")
print("PASS" if ok else "FAIL", f"(mutation: {mut})" if mut else "")
sys.exit(0 if ok else 1)
