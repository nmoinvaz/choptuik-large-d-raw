"""The zero one Newton step from a tuned jac.py record, as a run record that zeros_by_M.mp_zero reads: (A, w) + d
with d = -S^-1 r1, S of fdS.json, the harmonics p + sH + C d. PREV.json is the record before it at the same (A, w):
its r1 shows whether the inner state has stopped moving. zero.py REC.json PREV.json fdS.json OUT.json
Exit 1 unless max|d| <= 1e-8 and max|S^-1 (r1 - r1_prev)| <= 1e-8. The control is a pair of records at another point,
which must exit 1."""
import json, sys
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
j, prev = (json.load(open(a)) for a in sys.argv[1:3])
S = matrix([[mpf(x) for x in r] for r in json.load(open(sys.argv[3]))['S']])
assert j['M'] == prev['M'] and j['path'] == prev['path'], 'records of different M or path'
assert max(abs(mpf(j['p'][k]) - mpf(prev['p'][k])) for k in (0, 1)) <= mpf('1e-40'), 'records at different (A, w)'
r1, r0 = (matrix([mid(x) for x in rec['r1']]) for rec in (j, prev))
d = -lu_solve(S, r1)
moved = lu_solve(S, r1 - r0)
z = [mpf(j['p'][0]) + d[0], mpf(j['p'][1]) + d[1]]
z += [mpf(a) + mid(b) + mid(c[0]) * d[0] + mid(c[1]) * d[1] for a, b, c in zip(j['p'][2:], j['sH'][2:], j['C'])]
json.dump({"M": j['M'], "path": j['path'], "num_tol": j.get('num_tol'), "from": [sys.argv[1], sys.argv[2]],
           "p": j['p'], "step": [mp.nstr(v, 20) for v in (d[0], d[1])],
           "moved": [mp.nstr(v, 20) for v in (moved[0], moved[1])], "H_step": j['H_step'],
           "zero": [mp.nstr(v, 60) for v in z]}, open(sys.argv[4], 'w'), indent=1)
size = lambda v: max(abs(v[0]), abs(v[1]))
ok = size(d) <= mpf('1e-8') and size(moved) <= mpf('1e-8')
print(f"rho {j['path'][2]} A {mp.nstr(z[0], 12)} w {mp.nstr(z[1], 12)} step dA {mp.nstr(d[0], 4)} dw {mp.nstr(d[1], 4)} "
      f"moved {mp.nstr(size(moved), 3)} H step {j['H_step']:.1e}", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
