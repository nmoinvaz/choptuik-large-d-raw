"""Find LinE_k = sum of a_j * G_j, G_j in {E_i, d_xi E_i, d_theta E_i}, by division on pivots (scratch)."""
import sympy as sp
x, w, P, P1 = sp.symbols('x w P P1')
y, y1, y2, y11, y12, y22 = sp.symbols('y y1 y2 y11 y12 y22')
s, s1, s2, s11, s12, s22 = sp.symbols('s s1 s2 s11 s12 s22')
c, c1, c2, c11, c12, c22 = sp.symbols('c c1 c2 c11 c12 c22')
R = sp.Rational
E1 = x**2*y1 + w*x*y2 - c*s
E1x = 2*x*y1 + x**2*y11 + w*y2 + w*x*y12 - c1*s - c*s1
E1t = x**2*y12 + w*x*y22 - c2*s - c*s2
E2 = x**2*s1 + w*x*s2 - c*x*y1 - c*(y**2/2 - 1)*y
E2x = (2*x*s1 + x**2*s11 + w*s2 + w*x*s12 - (c1*x*y1 + c*y1 + c*x*y11)
       - (c1*(y**2/2 - 1)*y + c*(R(3, 2)*y**2 - 1)*y1))
E2t = x**2*s12 + w*x*s22 - (c2*x*y1 + c*x*y12) - (c2*(y**2/2 - 1)*y + c*(R(3, 2)*y**2 - 1)*y2)
E3 = x*c1 - c*y**2/2
E3x = c1 + x*c11 - (c1*y**2/2 + c*y*y1)
E3t = x*c12 - (c2*y**2/2 + c*y*y2)
Py = (x*y1 - y)/x**2 + P*(x*y1 + w*y2)
Pyx = (y1 + x*y11 - y1)/x**2 - 2*(x*y1 - y)/x**3 + P*(y1 + x*y11 + w*y12)
Pyt = (x*y12 - y2)/x**2 + P1*(x*y1 + w*y2) + P*(x*y12 + w*y22)
Ps = (x*s1 - 2*s)/x**2 + P*(x*s1 + w*s2)
Psx = (s1 + x*s11 - 2*s1)/x**2 - 2*(x*s1 - 2*s)/x**3 + P*(s1 + x*s11 + w*s12)
Pst = (x*s12 - 2*s2)/x**2 + P1*(x*s1 + w*s2) + P*(x*s12 + w*s22)
Pc = c1/x + (P + w*P1)*c + P*(x*c1 + w*c2)
Pcx = c11/x - c1/x**2 + (P + w*P1)*c1 + P*(c1 + x*c11 + w*c12)
L1 = x**2*Pyx + w*x*Pyt + 2*x*Py - (Pc*s + c*Ps)
L2 = x**2*Psx + w*x*Pst + 2*x*Ps - (Pc*(x*y1 + (y**2/2 - 1)*y) + c*(x*Pyx + (R(3, 2)*y**2 - 1)*Py))
L3 = x*Pcx - (Pc*y**2/2 + c*y*Py)
G = {'E1': E1, 'E1x': E1x, 'E1t': E1t, 'E2': E2, 'E2x': E2x, 'E2t': E2t, 'E3': E3, 'E3x': E3x, 'E3t': E3t}
order = [('E2x', s11), ('E2t', s12), ('E1x', y11), ('E1t', y12), ('E3x', c11), ('E3t', c12),
         ('E2', s1), ('E1', y1), ('E3', c1)]
for name, L in (('L1', L1), ('L2', L2), ('L3', L3)):
    rem = sp.together(L)
    num, den = sp.fraction(rem)
    num = sp.expand(num)
    qs = {}
    for g, pv in order:
        gg = sp.expand(G[g])
        q, r = sp.div(sp.Poly(num, pv), sp.Poly(gg, pv))
        qs[g] = sp.factor(q.as_expr()/den)
        num = sp.expand(r.as_expr())
    print(name, 'den', den, 'final remainder', sp.simplify(num))
    for g, q in qs.items():
        if q != 0:
            print('  ', g, ':', q)
for L, (Ex, Et, E, m) in ((L1, (E1x, E1t, E1, 2)), (L2, (E2x, E2t, E2, 3)), (L3, (E3x, E3t, E3, 2))):
    d = sp.simplify(L - ((P*x + 1/x)*Ex + P*w*Et + (P + w*P1 - sp.Integer(m)/x**2)*E))
    print('direct check', d)
