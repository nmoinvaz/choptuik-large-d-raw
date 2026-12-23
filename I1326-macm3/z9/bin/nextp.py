"""The state one inner Newton step on from a jac.py record: p + sH. nextp.py IN.json OUT.txt"""
import json, sys
from mpmath import mp, mpf
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
j = json.load(open(sys.argv[1]))
p = [mpf(j['p'][0]), mpf(j['p'][1])] + [mpf(a) + mid(b) for a, b in zip(j['p'][2:], j['sH'][2:])]
open(sys.argv[2], 'w').write(','.join(mp.nstr(v, 60) for v in p))
