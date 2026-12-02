"""Cg(M3 nu p) w nu id 2 J for mu = nu from the Lean definitions of Route3Cancel/Route3Split, in sympy.

Checks Cg * 2 nu^2 prod g_k = p * Ntilde with route3_bound.py's N (families('0')[nu]) homogenized."""
import sympy as sp
J, nu, w = sp.symbols('J nu w', positive=True)
p = sp.Symbol('p')
I = sp.I
al = lambda lam: (1 + I*lam*w)/2
be = lambda lam: (2 + I*lam*w)/2
A = lambda lam, l: (l + al(lam))*(l + be(lam))/(l + 1)
cj = (2*J + 2 + I*nu*w)/(4*(J + 1))
r0 = 1/A(nu, J)
r1 = lambda lam: 1/(A(nu, J)*A(lam, J - 1))
r2 = lambda lam: 1/(A(nu, J)*A(lam, J - 1)*A(lam, J - 2))
T1 = lambda lam: al(lam)*be(lam)
def near(lp, lq, lr, dp, dq, dr):
    return (-(cj*(dp*dq/8)*(2*J - 1 + I*lr*w)*dr*r1(lr)) - dp*dq/8*dr*r0
            - cj*(dp*dq*(T1(lq) + T1(lp))/16)*(2*J - 3 + I*lr*w)*dr*r2(lr)
            - dp*dq*(T1(lq) + T1(lp))/16*dr*r1(lr))
far = lambda dp, dq, dr: -(dr*dp*dq)/(8*(J + 1))*r0
lab = [1, -1, nu]; amp = [-I, I, p]; deg = [0, 0, 1]
tot = 0
for a in range(3):
    for b in range(3):
        for c in range(3):
            if deg[a] + deg[b] + deg[c] == 1 and sp.simplify(lab[a] + lab[b] + lab[c] - nu) == 0:
                if c == 2: tot += near(lab[a], lab[b], lab[c], amp[a], amp[b], amp[c])
                if b == 2: tot += far(amp[a], amp[b], amp[c])
                if a == 2: tot += far(amp[a], amp[b], amp[c])
F2 = sum(amp[a]*amp[b]/4 for a in range(3) for b in range(3)
         if deg[a] + deg[b] + deg[2] == 1 and sp.simplify(lab[a] + lab[b]) == 0)
print('F2 =', F2)
tot += (F2/2)*p*(1/(J + al(nu)) + 1/(J + be(nu)))
g = [nu*w - 2*I*J, 1 - I*nu*w - 2*J, 1 + I*nu*w + 2*J, 2 - I*nu*w - 2*J, 2 + I*nu*w + 2*J]
NR = [(-6,3,3,1), (56,2,2,1), (9,1,3,3), (4,1,1,3), (-84,1,1,1), (-12,0,2,3), (16,0,0,1)]
NI = [(8,3,2,2), (4,3,2,0), (13,2,3,2), (-60,2,1,0), (-46,1,2,2), (-8,1,0,2), (56,1,0,0), (-2,0,3,4), (24,0,1,2)]
Nt = sum(c*nu**(3 + b - a)*J**(3 - b)*w**k for c, a, b, k in NR) + I*sum(c*nu**(3 + b - a)*J**(3 - b)*w**k for c, a, b, k in NI)
lhs = tot*2*nu**2*sp.prod(g)
print('identity residual:', sp.simplify(sp.expand(sp.together(lhs - p*Nt))))
num, den = sp.fraction(sp.together(tot))
print('den factors:', sp.factor_list(sp.expand(den)))
