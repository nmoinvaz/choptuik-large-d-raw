"""The state at another (A, w) to second order: p + sH + C d + d'(dC)d/2, dC from the C of two offset jac.py records
(mixed derivatives averaged). predict2.py BASE.json AREC.json WREC.json A W OUT.txt"""
import json, sys
from mpmath import mp, mpf
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
o, a, b = (json.load(open(f)) for f in sys.argv[1:4])
d = [mpf(sys.argv[4]) - mpf(o['p'][0]), mpf(sys.argv[5]) - mpf(o['p'][1])]
hA, hw = mpf(a['p'][0]) - mpf(o['p'][0]), mpf(b['p'][1]) - mpf(o['p'][1])
p = [mpf(o['p'][0]) + d[0], mpf(o['p'][1]) + d[1]]
for i, (x, s) in enumerate(zip(o['p'][2:], o['sH'][2:])):
    C = [mid(c) for c in o['C'][i]]
    dA = [(mid(a['C'][i][k]) - C[k]) / hA for k in (0, 1)]
    dw = [(mid(b['C'][i][k]) - C[k]) / hw for k in (0, 1)]
    q = dA[0] * d[0]**2 + (dA[1] + dw[0]) * d[0] * d[1] + dw[1] * d[1]**2
    lin = C[0] * d[0] + C[1] * d[1]
    print(i, 'linear', mp.nstr(lin, 4), 'quadratic', mp.nstr(q / 2, 4))
    p.append(mpf(x) + mid(s) + lin + q / 2)
open(sys.argv[6], 'w').write(','.join(mp.nstr(v, 60) for v in p))
