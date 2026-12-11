# refine the complex root of E_l from a start, at both resolutions (xi_m 0.5 and 0.6); usage: complex_roots.py ELL RE IM
import sys, json
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
l = int(sys.argv[1]); z0 = acb(arb(sys.argv[2]), arb(sys.argv[3]))
for name, R in (('res1', dict(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2)),
                ('res2', dict(K=80, prec=300, xi_m='0.6', xi_c='0.25', delta='0.03', frac=0.15))):
    a = argparse.Namespace(S0_guess='auto', **R)
    M, S, P = C.polars(a, '', [l]); E = P[l].E
    za = z0; zb = z0 + acb('0.01', '0.01'); fa = E(za); fb = E(zb)
    for it in range(60):
        zc = (zb - fb * (zb - za) / (fb - fa)).mid()
        za, fa, zb = zb, fb, zc; fb = E(zb)
        if abs(zb - za) < arb('1e-24'): break
    print(json.dumps({'ell': l, 'res': name, 're': zb.real.str(22, radius=False), 'im': zb.imag.str(22, radius=False), 'last_step': abs(zb - za).str(3, radius=False)}), flush=True)
