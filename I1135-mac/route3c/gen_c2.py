"""Generator, version 2, for the family nu of mu = nu: the identity in Lean's atoms, then its reduction mod I^2 + 1.

Step 1 (formal, no I^2 = -1): with a = al w nu, b = be w nu, i = I free atoms and T1 w (-1) + T1 w 1 = 1 - w^2/2,
  Cg * (J + a)(J + b)(J + a - 1)(J + b - 1)(J + b - 2) = Pab(J, a, b, i, w, p).
Step 2 (mod i^2 + 1): 64 nu^2 Pab(J, (1 + i nu w)/2, (2 + i nu w)/2, i, w, p) - p (PRr + i PIr) = cab (i^2 + 1),
with PRr, PIr from gen_c.json. Writes gen_c2.json."""
import json
import sympy as sp
J, a, b, i, w, p, nu = sp.symbols('J a b i w p nu')
t = 1 - w**2/2
cj = 2*(J + b)/(4*(J + 1))
A0 = (J + a)*(J + b)/(J + 1)
A1 = (J + (a - 1))*(J + (b - 1))/J
A2 = (J + (a - 2))*(J + (b - 2))/(J - 1)
r0, r1, r2 = 1/A0, 1/(A0*A1), 1/(A0*A1*A2)
def near(dp, dq, dr):
    return (-(cj*(dp*dq/8)*(2*(J + (a - 1)))*dr*r1) - dp*dq/8*dr*r0
            - cj*(dp*dq*t/16)*(2*(J + (a - 2)))*dr*r2 - dp*dq*t/16*dr*r1)
far = lambda dp, dq, dr: -(dr*dp*dq)/(8*(J + 1))*r0
single = 1*(sp.Rational(1, 2)/2)*p*(1/(J + a) + 1/(J + b))
Cg = (near(-i, i, p) + near(i, -i, p) + far(-i, p, i) + far(i, p, -i) + far(p, -i, i) + far(p, i, -i) + single)
Prod = (J + a)*(J + b)*(J + (a - 1))*(J + (b - 1))*(J + (b - 2))
Pab = sp.expand(sp.cancel(sp.together(Cg*Prod)))
sp.Poly(Pab, J, a, b, i, w, p)  # raises PolynomialError if Pab has a denominator
assert sp.expand(sp.together(Cg*Prod - Pab)) == 0
d = json.load(open('gen_c.json'))
loc = dict(J=J, nu=nu, w=w, i=i, p=p)
PR, PI = (sp.sympify(d[k], locals=loc) for k in ('PR', 'PI'))
E = sp.expand(64*nu**2*Pab.subs({a: (1 + i*nu*w)/2, b: (2 + i*nu*w)/2}, simultaneous=True) - (PR + i*PI))
qq, rr = sp.div(sp.Poly(E, i), sp.Poly(i**2 + 1, i))
assert rr.is_zero, rr
cab = sp.expand(qq.as_expr())
print('Pab terms', len(sp.Add.make_args(Pab)), 'cab terms', len(sp.Add.make_args(cab)))
json.dump({'Pab': str(Pab), 'cab': str(cab)}, open('gen_c2.json', 'w'), indent=1)
