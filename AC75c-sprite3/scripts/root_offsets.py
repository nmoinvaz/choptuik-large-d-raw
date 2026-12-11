# real secant for E_l from several start offsets around a planted exact mode; usage: root_offsets.py N ELL
import sys, os, json
sys.path.insert(0, os.path.expanduser('~/wac75c/solver/harmony/implosion'))
import euler_nonradial_checks as C
from flint import arb, acb
import argparse
n = int(sys.argv[1]); l = int(sys.argv[2])
a = argparse.Namespace(S0_guess='auto', n=n, K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2)
M, S, P = C.polars(a, '', [l]); R = P[l]; q = M.q
for name, lam in (('translation q', q), ('boost q-1', q - 1)):
    for off in ('-0.01', '-0.005', '0.005', '0.01'):
        r = C.real_root(R, lam + arb(off))
        d = abs(r - lam)
        print(json.dumps({'n': n, 'l': l, 'mode': name, 'start_offset': off, 'root': r.str(22, radius=False), 'abs_diff': d.str(3, radius=False), 'ok': bool(d < arb('1e-10'))}), flush=True)
