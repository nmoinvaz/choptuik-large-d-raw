"""Print each jac.py record's residual, r1 and its step with a given S. summ.py S.json NAME ..."""
import json, sys
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 40
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
S = matrix([[mpf(x) for x in r] for r in json.load(open(sys.argv[1]))['S']])
for n in sys.argv[2:]:
    j = json.load(open(f'jac9_{n}.json'))
    r = matrix([mid(x) for x in j['r1']])
    d = -lu_solve(S, r)
    print(f"{n:10s} gmax {float(max(abs(mid(s)) for s in j['g'])):.1e} sH {float(max(abs(mid(s)) for s in j['sH'])):.1e} "
          f"r1 {mp.nstr(r[0], 10)} {mp.nstr(r[1], 10)} step {float(d[0]):+.4e} {float(d[1]):+.4e}")
