import json, sympy as sp
from fractions import Fraction as Fr
rows = json.load(open('n2rows.json'))
u, m, x = sp.symbols('u m x')
def peval(r, v): return sum(c*v**l for l, c in enumerate(r))
N2x = sum(peval(r, u)*x**k for k, r in enumerate(rows))
# structural check of the planned Lean steps
NGu = lambda m: 8*(-u**2-5*u-7)*m**3 + 4*(u+1)*(4*u+15)*m**2 + 2*(-7*u**2-12*u-2)*m + 3*u*(u+1)*(u+2)
dq = lambda m: u*(4*m+3)*(2*m-u)*(2*m-u-1)*(2*m-u-2)
phN = lambda m: -2*u*(4*m+3); phD = lambda m: (2*m+1+u)*(2*m+2+u)
A1 = lambda m: NGu(m-1)*(4*m+3)*(2*m-u)*(2*m-u-1) - NGu(m)*(4*m-1)*(2*m-u-3)*(2*m-u-4)
B1 = lambda m: u*(4*m-1)*(4*m+3)*(2*m-u)*(2*m-u-1)*(2*m-u-2)*(2*m-u-3)*(2*m-u-4)
P = lambda m, a, b: sp.prod([(2*m-u-c) for c in range(a, b+1)])
D2 = -u**2*(4*m-5)*(4*m-1)**2*(4*m+3)**2*P(m, 0, 6)
Ka = (4*m+3)**2*(2*m-u)*(2*m-u-1)/2
Kb = (4*m-5)*(4*m-1)*(2*m-u-5)*(2*m-u-6)/2
E1 = lambda m: B1(m)*phN(m)
print('B1 = dq(m-1)*k1', sp.expand(B1(m) - dq(m-1)*(4*m+3)*(2*m-u)*(2*m-u-1)))
print('B1 = dq(m)*k0', sp.expand(B1(m) - dq(m)*(4*m-1)*(2*m-u-3)*(2*m-u-4)))
print('D2 = Ka E1(m-1)', sp.expand(D2 - Ka*E1(m-1)))
print('D2 = Kb E1(m)', sp.expand(D2 - Kb*E1(m)))
N2 = sp.expand(m**10*N2x.subs(x, 1/m))
print('N2 = C1(m-1)Ka - C1(m)Kb', sp.expand(N2 - (A1(m-1)*phD(m-1)*Ka - A1(m)*phD(m)*Kb)))
Qr = lambda m: NGu(m)/dq(m)
Q1r = lambda m: (Qr(m-1)-Qr(m))/(phN(m)/phD(m))
G2r = Q1r(m-1) - Q1r(m)
print('G2r direct', sp.simplify(G2r - N2/D2))
def pabs(r, W): return sum(abs(Fr(c))*W**l for l, c in enumerate(r))
def pabs2(rs, W, X): return sum(pabs(r, W)*X**k for k, r in enumerate(rs))
def DL(X): 
    v = 16*(4-5*X)*(4-X)**2
    for c in range(7): v *= (2-c*X)
    return v
def bound(J, WL, WH, S):
    X = Fr(1, J+2)
    assert S**2 >= WH**4 + 11*WH**2 + 49
    return Fr(1,8)*(16384*S + X*pabs2(rows[1:], WH, X))/(WL**2*DL(X))
import math
for (WL, WH) in [(Fr(3822,1000), Fr(3823,1000)), (Fr(378,100), Fr(387,100)), (Fr(37,10), Fr(39,10))]:
    S = Fr(math.ceil(math.sqrt(WH**4+11*WH**2+49)*1000), 1000)
    print(WL, WH, 'S ok', S**2 >= WH**4+11*WH**2+49, float(S - (WH**4+11*WH**2+49)**0.5))
    for J in (200, 800, 1600):
        print(' J', J, float(bound(J, WL, WH, S)))
