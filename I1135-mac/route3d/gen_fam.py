"""Generator for route 3's six families other than nu of mu = nu (#1135 item 10, hC), from the Lean definitions
(Route3Split's Cg, Route3Cancel's near, far, single) with I a formal symbol.

For each family (mu = nu + dm, input k, label lr) it forms Cg with atoms a = al w nu, b = be w nu, c = al w lr,
d = be w lr (al and be of other labels written out), and checks that Pab = Cg * Prod is a polynomial for
Prod = (J + a)(J + b)(J + c - 1)(J + d - 1)(J + d - 2). With the relations a = (1 + i nu w)/2, ... and i^2 = -1,
K0 Pab = p (PR + i PI) + q (i^2 + 1), and PR = j^3 nu^d nR(s, u, w) with s = 1/nu, u = nu/j (same for PI).
Writes gen_fam.json."""
import json
import sympy as sp

J, a, b, c, d, i, w, p, nu = sp.symbols('J a b c d i w p nu')
s, u = sp.symbols('s u')
TRIP = {-2: [(0, 0, 2), (0, 2, 0), (2, 0, 0)],
        0: [(0, 1, 2), (1, 0, 2), (0, 2, 1), (1, 2, 0), (2, 0, 1), (2, 1, 0)],
        2: [(1, 1, 2), (1, 2, 1), (2, 1, 1)]}
FAMS = [('m2', -2, 2), ('m0', -2, 0), ('z1', 0, 1), ('z0', 0, 0), ('p2', 2, 2), ('p1', 2, 1)]
DEG = [0, 0, 1]


def lab(dm):
    return [sp.Integer(1), sp.Integer(-1), nu + dm]


AMP = [-i, i, p]


def family(dm, k):
    L = lab(dm)
    lr = L[k]
    al = lambda x: a if x == nu else c if x == lr else (1 + i * x * w) / 2
    be = lambda x: b if x == nu else d if x == lr else (2 + i * x * w) / 2
    T1 = lambda x: al(x) * be(x)
    cj = 2 * (J + b) / (4 * (J + 1))
    r0 = (J + 1) / ((J + a) * (J + b))
    A1 = (J + (c - 1)) * (J + (d - 1)) / J
    A2 = (J + (c - 2)) * (J + (d - 2)) / (J - 1)
    r1 = r0 / A1
    r2 = r0 / (A1 * A2)

    def near(lp, lq, dp, dq, dr):
        t = T1(lq) + T1(lp)
        return (-(cj * (dp * dq / 8) * 2 * (J + (c - 1)) * dr * r1) - dp * dq / 8 * dr * r0
                - cj * (dp * dq * t / 16) * 2 * (J + (c - 2)) * dr * r2 - dp * dq * t / 16 * dr * r1)

    far = lambda dp, dq, dr: -(dr * dp * dq) / (8 * (J + 1)) * r0
    # F2 at input k: pairs (P, Q) with deg P + deg Q + deg k = 1 and lab P + lab Q = nu - lr
    F2 = sum(AMP[P] * AMP[Q] / 4 for P in range(3) for Q in range(3)
             if DEG[P] + DEG[Q] + DEG[k] == 1 and sp.expand(L[P] + L[Q] - (nu - lr)) == 0)
    F2 = sp.expand(sp.expand(F2).subs(i ** 2, -1))
    single = F2 * AMP[k] * (2 * J + a + d) / (2 * (J + a) * (J + b))
    terms = []
    for (P, Q, R) in TRIP[dm]:
        if R == k:
            terms.append(('near', P, Q, R))
        if Q == k:
            terms.append(('far', P, Q, R))
        if P == k:
            terms.append(('far', P, Q, R))
    Cg = single
    for t in terms:
        _, P, Q, R = t
        Cg += near(L[P], L[Q], AMP[P], AMP[Q], AMP[R]) if t[0] == 'near' else far(AMP[P], AMP[Q], AMP[R])
    return lr, F2, terms, Cg


out = {}
for name, dm, k in FAMS:
    lr, F2, terms, Cg = family(dm, k)
    Prod = (J + a) * (J + b) * (J + (c - 1)) * (J + (d - 1)) * (J + (d - 2))
    Pab = sp.expand(sp.cancel(sp.together(Cg * Prod)))
    sp.Poly(Pab, J, a, b, c, d, i, w, p, nu)
    assert sp.expand(sp.together(Cg * Prod - Pab)) == 0
    rel = {a: (1 + i * nu * w) / 2, b: (2 + i * nu * w) / 2, c: (1 + i * lr * w) / 2, d: (2 + i * lr * w) / 2}
    E = sp.expand(Pab.subs(rel, simultaneous=True))
    qq, rr = sp.div(sp.Poly(E, i), sp.Poly(i ** 2 + 1, i))
    rr = rr.as_expr()
    PRf = sp.expand(rr.coeff(i, 0))
    PIf = sp.expand(rr.coeff(i, 1))
    assert sp.expand(rr - PRf - i * PIf) == 0
    assert sp.expand(PRf.subs(p, 0)) == 0 and sp.expand(PIf.subs(p, 0)) == 0
    PR1, PI1 = sp.expand(PRf / p), sp.expand(PIf / p)
    dens = [sp.Rational(cf).q for P_ in (PR1, PI1) for cf in sp.Poly(P_, J, nu, w).coeffs()]
    K0 = sp.ilcm(*dens)
    PR, PI = sp.expand(K0 * PR1), sp.expand(K0 * PI1)
    q = sp.expand(K0 * qq.as_expr())
    dd = 1 if k == 2 else 2
    degs = [(m[0], m[1]) for P_ in (PR, PI) for m in sp.Poly(P_, J, nu, w).monoms()]
    ok = all(x <= 3 and x + y <= dd + 3 for x, y in degs)

    def tolist(P_):
        e = sp.expand(P_.subs({J: 1 / (s * u), nu: 1 / s}) * (s * u) ** 3 * s ** dd)
        return [(int(cf), A_, B_, C_) for (A_, B_, C_), cf in sp.Poly(e, s, u, w).terms()]

    nR, nI = (tolist(PR), tolist(PI)) if ok else (None, None)
    # |2j + kk + i X w|^2 = j^2 ((2 + kk s u)^2 + (X/j)^2 w^2)
    Xs = [(1, nu), (2, nu), (-1, lr), (0, lr), (-2, lr)]
    Fs = []
    for kk, X in Xs:
        Xj = sp.expand(X.subs(nu, 1 / s) * s * u)
        F = sp.expand((2 + kk * s * u) ** 2 + Xj ** 2 * w ** 2)
        Fs.append([(int(cf), A_, B_, C_) for (A_, B_, C_), cf in sp.Poly(F, s, u, w).terms()])
    print(name, 'lr', lr, 'F2', F2, 'terms', terms, 'Pab', len(sp.Add.make_args(Pab)), 'q', len(sp.Add.make_args(q)),
          'K0', K0, 'scale ok', ok, 'max (x, x+y)', max(x for x, y in degs), max(x + y for x, y in degs),
          'nR', len(nR or []), 'nI', len(nI or []), flush=True)
    out[name] = dict(dm=dm, k=k, lr=str(lr), F2=str(F2), terms=terms, Pab=str(Pab), q=str(q), PR=str(PR), PI=str(PI),
                     K0=int(K0), d=dd, nR=nR, nI=nI, Fs=Fs)
json.dump(out, open('gen_fam.json', 'w'), indent=1)
