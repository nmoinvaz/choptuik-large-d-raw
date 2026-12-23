"""The Newton point from a jac.py record with the S of fdS.json: prints A w of (record's A, w) - S^-1 r1. newton.py
REC.json fdS.json"""
import json, sys
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
j = json.load(open(sys.argv[1]))
S = matrix([[mpf(x) for x in r] for r in json.load(open(sys.argv[2]))['S']])
d = -lu_solve(S, matrix([mid(x) for x in j['r1']]))
print(mp.nstr(mpf(j['p'][0]) + d[0], 60), mp.nstr(mpf(j['p'][1]) + d[1], 60))
