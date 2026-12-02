import sys, time
sys.path.insert(0, '.')
import sympy as sp
import exact_sigma as es
from flint import arb, acb, ctx
jj, ww = es.jj, es.ww
u, m = sp.symbols('u m')
I = sp.I
F, G, phi = es._sym_tail()
# u = i w, w = -i u
NGu = 8*(-u**2-5*u-7)*m**3 + 4*(u+1)*(4*u+15)*m**2 + 2*(-7*u**2-12*u-2)*m + 3*u*(u+1)*(u+2)
DGu = 4*I*(2*m-u)*(2*m+u+2)*(2*m+u+1)*(2*m-u-2)*(2*m-u-1)
print('G check', sp.simplify(G.subs({jj: m, ww: -I*u}) - NGu/DGu))
ph = -2*u*(4*m+3)/((2*m+1+u)*(2*m+2+u))
print('phi check', sp.simplify(phi.subs({jj: m, ww: -I*u}) - ph))
dq = u*(4*m+3)*(2*m-u)*(2*m-u-1)*(2*m-u-2)
Qr = NGu/dq
print('Q check', sp.simplify((G/phi).subs({jj: m, ww: -I*u}) - I/8*Qr))
Q1r = (Qr.subs(m, m-1) - Qr)/ph
G2r = sp.cancel(sp.together(Q1r.subs(m, m-1) - Q1r))
N2, D2 = sp.fraction(G2r)
print('D2 =', sp.factor(D2))
print('N2 lead =', sp.factor(sp.Poly(N2, m).LC()), ' deg m', sp.Poly(N2, m).degree(), 'deg u', sp.Poly(N2, u).degree())
# compare with exact_sigma's g after 2 passes
g = G
for n in range(2):
    Q = sp.cancel(sp.together(g / phi))
    g = sp.cancel(sp.together(Q.subs(jj, jj - 1) - Q))
print('G2 check', sp.simplify(g.subs({jj: m, ww: -I*u}) - I/8*G2r))
x = sp.symbols('x')
N2x = sp.expand(N2.subs(m, 1/x) * x**10)
P = sp.Poly(N2x, x, u)
rows = []
for k in range(11):
    ck = sp.Poly(sp.expand(N2x).coeff(x, k), u)
    cs = [ck.coeff_monomial(u**l) for l in range(ck.degree() + 1)] if not ck.is_zero else [0]
    rows.append([int(c) for c in cs])
    assert all(sp.Integer(c) == c for c in cs)
print('rows (x^k, ascending u):')
for k, r in enumerate(rows): print(k, r)
D2s = sp.expand(D2)
D2ref = -u**2*(4*m-5)*(4*m-1)**2*(4*m+3)**2*sp.Mul(*[(2*m-u-c) for c in range(7)])
print('D2 form check', sp.expand(D2s - D2ref))
from fractions import Fraction as Fr
W = Fr(9555341, 2500000); WL = Fr(382213, 100000)
def pabs(cs, W):
    s = Fr(0)
    for c in reversed(cs): s = abs(c) + W * s
    return s
def pabs2(rs, W, X):
    s = Fr(0)
    for r in reversed(rs): s = pabs(r, W) + X * s
    return s
for J in (800, 1600, 200):
    X = Fr(1, J + 2)
    rest = pabs2(rows[1:], W, X)
    import math
    S2 = W**4 + 11*W**2 + 49
    S = Fr(math.isqrt(int(S2 * 10**12)) + 1, 10**6)
    assert S*S >= S2
    DL = (4 - 5*X)*(4 - X)**2*16
    for c in range(7): DL *= (2 - c*X)
    C = Fr(1, 8) * (16384*S + X*rest) / (WL**2 * DL)
    print(f'J = {J}: X*rest/16384S = {float(X*rest/(16384*S)):.4f}, C2 bound = {float(C):.6f}, S = {S}')
ctx.prec = 256
w = acb(arb(1) * 2 * arb.pi() / arb('1.64389375'))
for J in (800, 1600, 200):
    print(J, 'exact_sigma sup_in_x(g, 2, w, J+2) =', float(es.sup_in_x(g, 2, w, J + 2)))
import json
json.dump(rows, open('/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/275975d9-bf1c-497e-abbc-2f7d2a6ce51d/scratchpad/n2rows.json', 'w'))
