"""Lean text for gen_c2.json and gen_c.json: Pab (atoms J a b i w p), the quotient cab inline (J nu w p, I), and
PRg, PIg over any commutative ring (PRr = PR/p, PIr = PI/p of gen_c.py). Wrapped at 116 characters."""
import json, re, sys
import sympy as sp
J, nu, w, i, p, a, b = sp.symbols('J nu w i p a b')
d = json.load(open('gen_c.json'))
d2 = json.load(open('gen_c2.json'))
loc = dict(J=J, nu=nu, w=w, i=i, p=p, a=a, b=b)
PR, PI = (sp.sympify(d[k], locals=loc) for k in ('PR', 'PI'))
Pab, cab = (sp.sympify(d2[k], locals=loc) for k in ('Pab', 'cab'))
def lean(e, names):
    out = []
    for mon, c in sp.Poly(e, *names.keys()).terms():
        c = sp.Rational(c)
        fac = [f'{v}' if k == 1 else f'{v} ^ {k}' for v, k in zip(names.values(), mon) if k]
        mag = abs(c)
        cs = str(mag) if mag.q == 1 else f'({mag.p} / {mag.q})'
        body = ' * '.join(([cs] if mag != 1 or not fac else []) + fac)
        out.append(('-' if c < 0 else '+', body))
    s = out[0][1] if out[0][0] == '+' else '-' + out[0][1]
    for sg, bd in out[1:]:
        s += f' {sg} {bd}'
    return s
def wrap(s, ind=4):
    terms = re.split(r' (?=[+-] )', s)
    lines, cur = [], ' ' * ind + terms[0]
    for t in terms[1:]:
        if len(cur) + 1 + len(t) > 116:
            lines.append(cur)
            cur = ' ' * ind + t
        else:
            cur += ' ' + t
    return '\n'.join(lines + [cur])
print('def Pab (J a b i w p : ℂ) : ℂ :=')
print(wrap(lean(Pab, dict(zip((J, a, b, i, w, p), 'J a b i w p'.split())))))
R = dict(zip((J, nu, w), ('j', 'nu', 'w')))
print('\ndef PRg {R : Type*} [CommRing R] (j nu w : R) : R :=')
print(wrap(lean(sp.expand(PR / p), R)))
print('\ndef PIg {R : Type*} [CommRing R] (j nu w : R) : R :=')
print(wrap(lean(sp.expand(PI / p), R)))
print('\n-- cab')
print(wrap(lean(cab, dict(zip((J, nu, w, i, p), 'J nu w I p'.split()))), 6))
