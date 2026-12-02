"""Lean text for the family nu of mu = nu, from gen_c.json (written by gen_c.py).

Prints the Lean definitions PfC (formal numerator, I a free atom), qC (Pf = PR + I PI + q (I^2 + 1)), PRr and PIr
(PR = p PRr, PI = p PIi), and the monomial lists of famNu, wrapped at 116 characters."""
import json, re, sys
import sympy as sp
J, nu, w, i, p = sp.symbols('J nu w i p')
s, u = sp.symbols('s u')
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'gen_c.json'))
loc = dict(J=J, nu=nu, w=w, i=i, p=p)
Pf, q, PR, PI = (sp.sympify(d[k], locals=loc) for k in ('Pf', 'q', 'PR', 'PI'))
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
    for sg, b in out[1:]:
        s += f' {sg} {b}'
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
C = dict(zip((J, nu, w, i, p), ('J', 'nu', 'w', 'I', 'p')))
print('def PfC (J nu w p : ℂ) : ℂ :=')
print(wrap(lean(Pf, C)))
print('\ndef qC (J nu w p : ℂ) : ℂ :=')
print(wrap(lean(q, C)))
R = dict(zip((J, nu, w), ('j', 'nu', 'w')))
print('\ndef PRr (j nu w : ℝ) : ℝ :=')
print(wrap(lean(sp.expand(PR / p), R)))
print('\ndef PIr (j nu w : ℝ) : ℝ :=')
print(wrap(lean(sp.expand(PI / p), R)))
def mono(L):
    return '[' + ', '.join(f'({c}, {a}, {b}, {k})' for c, a, b, k in L) + ']'
print('\nnR :=', mono(d['nR']))
print('nI :=', mono(d['nI']))
for c in (0, -1, 1, -2, 2):
    F = sp.expand((2 + c * s * u) ** 2 + u ** 2 * w ** 2)
    print('F', c, mono([(int(cc), a, b, k) for (a, b, k), cc in sp.Poly(F, s, u, w).terms()]))
