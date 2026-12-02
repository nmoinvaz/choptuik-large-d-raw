"""Generator for the family nu of mu = nu (Cg (M3 nu p) w nu id 2 J), from the Lean definitions with I a formal symbol.

Prints: Pf (formal numerator), q with Pf = PR + i PI + q (i^2 + 1), PR and PI, and the lists nR, nI in (s, u, w) with
PR = j^3 nu^3 nR(1/nu, nu/j, w)."""
import sympy as sp
J, nu, w, i, p = sp.symbols('J nu w i p')
s, u = sp.symbols('s u')
al = lambda lam: (1 + i*lam*w)/2
be = lambda lam: (2 + i*lam*w)/2
A = lambda lam, l: (l + al(lam))*(l + be(lam))/(l + 1)
cj = (2*J + 2 + i*nu*w)/(4*(J + 1))
r0 = 1/A(nu, J)
r1 = 1/(A(nu, J)*A(nu, J - 1))
r2 = 1/(A(nu, J)*A(nu, J - 1)*A(nu, J - 2))
T1 = lambda lam: al(lam)*be(lam)
def near(lp, lq, dp, dq, dr):
    return (-(cj*(dp*dq/8)*(2*J - 1 + i*nu*w)*dr*r1) - dp*dq/8*dr*r0
            - cj*(dp*dq*(T1(lq) + T1(lp))/16)*(2*J - 3 + i*nu*w)*dr*r2
            - dp*dq*(T1(lq) + T1(lp))/16*dr*r1)
far = lambda dp, dq, dr: -(dr*dp*dq)/(8*(J + 1))*r0
single = sp.Rational(1, 2)/2*p*(1/(J + al(nu)) + 1/(J + be(nu)))
Cg = (near(1, -1, -i, i, p) + near(-1, 1, i, -i, p) + far(-i, p, i) + far(i, p, -i) + far(p, -i, i) + far(p, i, -i)
      + single)
gs = [2*J + c + i*nu*w for c in (0, -1, 1, -2, 2)]
Q = 2*nu**2*sp.prod(gs)
Pf = sp.cancel(sp.together(Cg*Q))
Pf = sp.expand(Pf)
assert sp.denom(sp.together(Pf)) == 1, 'Pf is not a polynomial'
assert sp.expand(sp.together(Cg*Q - Pf)) == 0
Pfp = sp.Poly(Pf, i)
PR = sp.expand(sum(c*(-1)**(k//2) for (k,), c in Pfp.terms() if k % 2 == 0))
PI = sp.expand(sum(c*(-1)**(k//2) for (k,), c in Pfp.terms() if k % 2 == 1))
qq, rr = sp.div(sp.Poly(Pf, i), sp.Poly(i**2 + 1, i))
assert sp.expand(rr.as_expr() - PR - i*PI) == 0
q = sp.expand(qq.as_expr())
print('Pf terms', len(sp.Add.make_args(Pf)), 'q terms', len(sp.Add.make_args(q)))
print('Pf =', Pf)
print('q =', q)
print('PR =', PR)
print('PI =', PI)
print('PR terms', len(sp.Add.make_args(PR)), 'PI terms', len(sp.Add.make_args(PI)))
# scale: PR(j, nu, w) = j^3 nu^3 nR(1/nu, nu/j, w)
def tolist(P):
    e = sp.expand(P.subs({J: 1/(s*u), nu: 1/s})/((1/(s*u))**3*(1/s)**3))
    e = sp.expand(sp.simplify(e))
    out = []
    for (a, b, k), c in sp.Poly(e, s, u, w).terms():
        out.append((int(c), a, b, k))
    return out
assert sp.expand(PR.subs(p, 0)) == 0 and sp.expand(PI.subs(p, 0)) == 0
nR, nI = tolist(sp.expand(PR/p)), tolist(sp.expand(PI/p))
print('nR', nR)
print('nI', nI)
# |g_c|^2 = (2j + c)^2 + nu^2 w^2 = j^2 ((2 + c s u)^2 + u^2 w^2)
for c in (0, -1, 1, -2, 2):
    F = sp.expand((2 + c*s*u)**2 + u**2*w**2)
    print('F', c, [(int(cc), a, b, k) for (a, b, k), cc in sp.Poly(F, s, u, w).terms()])
import json
json.dump({'Pf': str(Pf), 'q': str(q), 'PR': str(PR), 'PI': str(PI), 'nR': nR, 'nI': nI},
          open('gen_c.json', 'w'), indent=1)
