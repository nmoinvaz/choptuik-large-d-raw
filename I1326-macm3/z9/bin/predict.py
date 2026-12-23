"""The state at another (A, w) from a jac.py record: p + sH + C (dA, dw). predict.py IN.json A W OUT.txt"""
import json, sys
from mpmath import mp, mpf
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
j = json.load(open(sys.argv[1]))
A, w = mpf(sys.argv[2]), mpf(sys.argv[3])
dz = [A - mpf(j['p'][0]), w - mpf(j['p'][1])]
p = [A, w] + [mpf(a) + mid(b) + mid(c[0]) * dz[0] + mid(c[1]) * dz[1] for a, b, c in zip(j['p'][2:], j['sH'][2:], j['C'])]
open(sys.argv[4], 'w').write(','.join(mp.nstr(v, 60) for v in p))
