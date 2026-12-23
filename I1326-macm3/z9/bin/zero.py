"""The zero one Newton step from a jac.py record, as a run record that zeros_by_M.mp_zero reads: (A, w) + d with
d = -S^-1 r1, the harmonics p + sH + C d. zero.py JAC.json OUT.json [--mutate=sign]
Exit 1 unless max|d| <= 1e-8. --mutate=sign flips S and must print a step twice as far from the record's state."""
import json, sys
from mpmath import mp, mpf, matrix, lu_solve
mp.dps = 70
mid = lambda s: mpf(s.strip('[]').split('+/-')[0].strip())
j = json.load(open(sys.argv[1]))
S = matrix([[mid(x) for x in r] for r in j['S']])
if '--mutate=sign' in sys.argv:
    S = -S
d = -lu_solve(S, matrix([mid(x) for x in j['r1']]))
z = [mpf(j['p'][0]) + d[0], mpf(j['p'][1]) + d[1]]
z += [mpf(a) + mid(b) + mid(c[0]) * d[0] + mid(c[1]) * d[1] for a, b, c in zip(j['p'][2:], j['sH'][2:], j['C'])]
path = j.get('path', [None, None, j['rho'], j['rho']])
json.dump({"M": j['M'], "path": path, "num_tol": j.get('num_tol'), "from": sys.argv[1], "p": j['p'],
           "step": [mp.nstr(v, 20) for v in (d[0], d[1])], "H_step": j['H_step'],
           "zero": [mp.nstr(v, 60) for v in z]}, open(sys.argv[2], 'w'), indent=1)
step = max(abs(d[0]), abs(d[1]))
print(f"rho {path[2]} A {mp.nstr(z[0], 12)} w {mp.nstr(z[1], 12)} step dA {mp.nstr(d[0], 4)} dw {mp.nstr(d[1], 4)} "
      f"H step {j['H_step']:.1e}", "PASS" if step <= mpf('1e-8') else "step above 1e-8")
sys.exit(0 if step <= mpf('1e-8') else 1)
