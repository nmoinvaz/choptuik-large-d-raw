# the l = 1 roots near 0.7188 and q, q-1 and the l = 2, 3 real zeros of the scan, at both resolutions (xi_m 0.5 and 0.6)
import sys, json
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
R1 = dict(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
R2 = dict(K=80, prec=300, xi_m='0.6', xi_c='0.25', delta='0.03', frac=0.15, S0_guess='auto')
targets = {1: ['-0.2042203018669609', '-0.0735631555757593', '0.7188230980035892', '0.9264368444242406'],
           2: ['-0.2331729076824584'], 3: ['-0.4433814103432311']}
for name, R in (('res1', R1), ('res2', R2)):
    a = argparse.Namespace(**R)
    M, S, P = C.polars(a, '', [1, 2, 3])
    for l, ts in targets.items():
        for t in ts:
            r = C.real_root(P[l], arb(t) + arb('0.001'))
            print(json.dumps({'res': name, 'l': l, 'start': t, 'root': r.str(24, radius=False)}), flush=True)
