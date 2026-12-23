"""Next (A, w) for M = 9: Newton on r1 with the M = 7 Jacobian of jac7_z7.json, Broyden-updated over the given tune
records in order. chord_next.py REC1.json [REC2.json ...]; prints "A w" to 60 digits, the step on stderr."""
import json, sys
import mpmath as mp
mp.mp.dps = 80
m = lambda s: mp.mpf(s.strip('[]').split('+/-')[0])
S = mp.matrix([[m(x) for x in r] for r in json.load(open('jac7_z7.json'))['S']])
prev = None
for f in sys.argv[1:]:
    d = json.load(open(f))
    z = mp.matrix([mp.mpf(d['A']), mp.mpf(d['w'])])
    r = mp.matrix([m(d['r1'][0]), m(d['r1'][1])])
    if prev:
        dz, dr = z - prev[0], r - prev[1]
        S = S + (dr - S * dz) * dz.T * (1 / (dz.T * dz)[0])
    prev = (z, r)
    st = -mp.inverse(S) * r
    h = d['history'][-1]
    print(f, 'r1', mp.nstr(r[0], 4), mp.nstr(r[1], 4), 'r1 change %.1e' % h.get('r1_change', 1), 'step', mp.nstr(st[0], 4), mp.nstr(st[1], 4), file=sys.stderr)
z, r = prev
n = z - mp.inverse(S) * r
json.dump({"S": [[mp.nstr(S[i, j], 40) for j in (0, 1)] for i in (0, 1)]}, open("S_broyden.json", "w"))
print(mp.nstr(n[0], 60), mp.nstr(n[1], 60))
