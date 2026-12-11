# follow the complex root of E_l from l = 2 (0.68080 + 0.11919 i) to larger l with integer l (secant from the previous root);
# one fresh Polar per l. Diagnostic: where does the upper-half-plane root go as l grows.
import sys, json
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
cfg = dict(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2)
a = argparse.Namespace(S0_guess='auto', **cfg)
M, S = C.make(a)
z = acb('0.6807988612912122', '0.1191924154258369')
guess = z
for l in (2, 3, 4, 5, 6, 7, 8, 10, 12):
    R = NE.Polar(S, l, '')
    za = guess; zb = guess + acb('0.01', '0.01'); fa = R.E(za); fb = R.E(zb)
    for it in range(80):
        if fb == fa: break
        zc = (zb - fb * (zb - za) / (fb - fa)).mid(); za, fa, zb = zb, fb, zc; fb = R.E(zb)
        if abs(zb - za) < arb('1e-22'): break
    print(json.dumps({'l': l, 're': zb.real.str(16, radius=False), 'im': zb.imag.str(16, radius=False), 'abs_E': abs(fb).str(3, radius=False), 'last_step': abs(zb - za).str(3, radius=False)}), flush=True)
    guess = zb
