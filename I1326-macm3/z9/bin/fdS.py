"""S at M = 9 by differences of r1 between jac.py records, and the Newton point. fdS.py BASE.json A.json W.json
OUT.json [--mutate=swap]. --mutate=swap gives each offset the other record's r1 and must fail. Exit 1 unless every
entry of S is within 20% of S7 (jac7_z7.json, the same directory)."""
import json, os, sys
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
args = [a for a in sys.argv[1:] if not a.startswith('--')]
base, ja, jw, out = args
R = lambda f: json.load(open(f))
o, P = R(base), [R(ja), R(jw)]
if '--mutate=swap' in sys.argv:
    P[0]['r1'], P[1]['r1'] = P[1]['r1'], P[0]['r1']
r0 = [mid(x) for x in o['r1']]
S = matrix(2, 2)
for col, j in enumerate(P):
    h = [mpf(j['p'][0]) - mpf(o['p'][0]), mpf(j['p'][1]) - mpf(o['p'][1])][col]
    if h == 0:
        sys.exit(f"FAIL: record for column {col} has no offset in that variable")
    for i in range(2):
        S[i, col] = (mid(j['r1'][i]) - r0[i]) / h
S7 = [[mid(x) for x in r] for r in R(os.path.join(os.path.dirname(base) or '.', 'jac7_z7.json'))['S']]
rel = [[float(S[i, k] / S7[i][k] - 1) for k in (0, 1)] for i in (0, 1)]
d = -lu_solve(S, matrix(r0))
z = [mpf(o['p'][0]) + d[0], mpf(o['p'][1]) + d[1]]
json.dump({"S": [[mp.nstr(S[i, k], 20) for k in (0, 1)] for i in (0, 1)], "over_S7_minus_1": rel,
           "base": base, "A_record": ja, "w_record": jw,
           "d": [mp.nstr(x, 20) for x in d], "z": [mp.nstr(x, 60) for x in z]}, open(out, 'w'), indent=1)
ok = max(abs(x) for r in rel for x in r) < 0.2
print("S", [[mp.nstr(S[i, k], 6) for k in (0, 1)] for i in (0, 1)], "S/S7-1", [[f"{x:+.4f}" for x in r] for r in rel],
      "d", mp.nstr(d[0], 8), mp.nstr(d[1], 8), "z", mp.nstr(z[0], 11), mp.nstr(z[1], 11), "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
