#!/usr/bin/env python3
"""The map from hp's fields (p, m, a, c; hp/src/model.rs) to the variables of C. Ecker, F. Ecker, D. Grumiller,
"Angle of null energy condition lines in critical spacetimes", PRD 112, L021505 (2025), arXiv:2411.09233 (#1150).

Their line element (D dimensions): ds^2 = e^{-2 tau} ( e^w ((x^2 - f^2) dtau^2 - 2x dtau dx + dx^2) + x^2 dOmega^2 ),
U = k x/f u.d psi, V = k x/f v.d psi with v = d_tau + (f + x) d_x, u = d_tau - (f - x) d_x. Their equations:
    (w)  x w_x = (D-3)(1 - e^w) + (U^2 + V^2)/2
    (f)  x f_x = (D-3)(e^w - 1) f
    (U)  (2x/f) v.d U = (D - 2 + 2(3 - D) e^w) U + (D - 2) V
    (V)  (2x/f) u.d V = (2 - D + 2(D - 3) e^w) V + (2 - D) U
and at x = 0: w = w2 x^2, f = f0 + f2 x^2, U = v1 x - v2 x^2, V = v1 x + v2 x^2 with
    w2 = v1^2/(D-1),  f2 = (D-3) f0 v1^2/(2(D-1)),  v2 = (v1 + v1')/((D-1) f0).
hp (n = D - 2, d/dtau = omega d/dtheta):
    x c_x = (n-1)(c a^2 - c);  2x a_x = a(p^2 + m^2) + (n-1)(a - a a^2);
    x(x - c) p_x = -x p_tau + G p - c p + (n/2) c (p + m);  x(x + c) m_x = -x m_tau - G m + c m - (n/2) c (p + m),
    G = (n-1) c (a^2 - 1).
The map:  x, tau the same (both put the self-similar horizon at x = 1 with f = c = 1),  f = c,  e^w = a^2,
          U = -sqrt(2) m,  V = sqrt(2) p,  so v1 = sqrt(2) p1 (p = p1 x + O(x^2)).
Check 1: each of their four x-equations equals a stated factor times one of hp's (difference 0, sympy).
Check 2: hp's equations solved to O(x^2) at the centre give their w2, f2, v2 under the map.
Exit 1 if a check fails. Controls (each must FAIL):
    --mutate=sign    V = -sqrt(2) p
    --mutate=factor  U = -m, V = p (no sqrt(2))
    --mutate=dim     D = n + 3 instead of n + 2
    --mutate=tau     tau reversed (hp's d/dtau taken as -d/dtau)
"""
import sys

import sympy as sp

mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
assert mut in (None, "sign", "factor", "dim", "tau"), mut
x, tau, n = sp.symbols("x tau n", positive=True)
p, m, a, c = (sp.Function(s)(x, tau) for s in ("p", "m", "a", "c"))
r2 = 1 if mut == "factor" else sp.sqrt(2)
D = n + (3 if mut == "dim" else 2)
ts = -1 if mut == "tau" else 1                    # orientation of hp's tau relative to theirs

# hp's equations (each "= 0"), tau derivative with orientation ts
G = (n - 1) * c * (a ** 2 - 1)
hp = {
    "c": x * sp.diff(c, x) - (n - 1) * (c * a ** 2 - c),
    "a": 2 * x * sp.diff(a, x) - (a * (p ** 2 + m ** 2) + (n - 1) * (a - a * a ** 2)),
    "p": x * (x - c) * sp.diff(p, x) - (-x * ts * sp.diff(p, tau) + G * p - c * p + n / 2 * c * (p + m)),
    "m": x * (x + c) * sp.diff(m, x) - (-x * ts * sp.diff(m, tau) - G * m + c * m - n / 2 * c * (p + m)),
}
# the map
f = c
w = 2 * sp.log(a)
U = -r2 * m
V = (-r2 if mut == "sign" else r2) * p
vd = lambda e: sp.diff(e, tau) + (f + x) * sp.diff(e, x)
ud = lambda e: sp.diff(e, tau) - (f - x) * sp.diff(e, x)
eeg = {
    "w": x * sp.diff(w, x) - ((D - 3) * (1 - sp.exp(w)) + (U ** 2 + V ** 2) / 2),
    "f": x * sp.diff(f, x) - (D - 3) * (sp.exp(w) - 1) * f,
    "U": 2 * x / f * vd(U) - ((D - 2 + 2 * (3 - D) * sp.exp(w)) * U + (D - 2) * V),
    "V": 2 * x / f * ud(V) - ((2 - D + 2 * (D - 3) * sp.exp(w)) * V + (2 - D) * U),
}
pairs = [("w", "a", 1 / a), ("f", "c", 1), ("U", "m", -2 * sp.sqrt(2) / c), ("V", "p", 2 * sp.sqrt(2) / c)]
ok = True
for e, h, fac in pairs:
    res = sp.simplify(sp.expand(eeg[e] - fac * hp[h]))
    print(f"check 1: theirs ({e}) - ({sp.sstr(fac)}) * hp ({h}) = {res}")
    ok &= res == 0

# check 2: centre series of hp's equations to O(x^2)
p1, s2, a2, c0, c2, p3, a4, c4 = (sp.Function(s)(tau) for s in ("p1", "s2", "a2", "c0", "c2", "p3", "a4", "c4"))
ser = {p: p1 * x + s2 / 2 * x ** 2 + p3 * x ** 3, m: -p1 * x + s2 / 2 * x ** 2 - p3 * x ** 3,
       a: 1 + a2 * x ** 2 + a4 * x ** 4, c: c0 + c2 * x ** 2 + c4 * x ** 4}


def sub(e):
    return sp.expand(e.subs(ser).doit())


# lowest orders: a at x^2, c at x^2, m (equivalently p) at x^2 -> a2, c2, s2
eq_a = sub(hp["a"]).coeff(x, 2)
eq_c = sub(hp["c"]).coeff(x, 2)
sol_a2 = sp.solve(eq_a, a2)[0]
sol_c2 = sp.solve(eq_c.subs(a2, sol_a2), c2)[0]
eq_pm = sub(hp["p"] - hp["m"]).coeff(x, 2)       # the O(x^2) relation of E3 - E4 fixes s2
sol_s2 = sp.solve(eq_pm, s2)[0]
v1 = r2 * p1
Dn = n + 2                                        # their D in check 2 is the true one; the mutation acts via the map
w2_hp = sp.series(sp.log((1 + sol_a2 * x ** 2) ** 2), x, 0, 3).removeO().coeff(x, 2)
f2_hp = sol_c2
v2_hp = (sp.expand((V - U).subs(ser).doit()).coeff(x, 2) / 2).subs(s2, sol_s2)
want = {"w2": v1 ** 2 / (D - 1), "f2": (D - 3) * c0 * v1 ** 2 / (2 * (D - 1)),
        "v2": (v1 + sp.diff(v1, tau)) / ((D - 1) * c0)}
got = {"w2": w2_hp, "f2": f2_hp, "v2": v2_hp}
for k in ("w2", "f2", "v2"):
    res = sp.simplify(got[k] - want[k])
    print(f"check 2: hp's {k} = {sp.sstr(sp.simplify(got[k]))}; theirs - hp's = {sp.sstr(sp.simplify(-res))}")
    ok &= res == 0
print("PASS" if ok else "FAIL", f"(mutation: {mut})" if mut else "")
sys.exit(0 if ok else 1)
