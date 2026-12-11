# Follow the roots of E(lam; L) in L = l (l+1) as a real parameter, from the radial value (L -> 0, step 1: 0.7271690447665715)
# through l = 1 (L = 2, found by the scan) to l = 2 (L = 6) and l = 3 (L = 12). Complex secant, one start per L from the previous root.
# Diagnostic of the non-integer-l continuation only: the counts use integer l.
import sys, json
sys.path.insert(0, '/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C, euler_nonradial_E as NE
from flint import arb, acb
import argparse
a = argparse.Namespace(K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2, S0_guess='auto')
M, S = C.make(a)
def root(Lval, lam0, name):
    R = NE.Polar(S, 1, '', Lreal=arb(Lval) if isinstance(Lval, str) else arb(str(Lval)))
    f = lambda z: R.E(z)
    z0 = acb(lam0); z1 = z0 + acb('1e-3')
    f0 = f(z0); f1 = f(z1)
    for it in range(60):
        z2 = (z1 - f1 * (z1 - z0) / (f1 - f0)).mid()
        z0, f0 = z1, f1; z1 = z2; f1 = f(z1)
        if abs(z1 - z0) < arb('1e-22'):
            break
    return z1, abs(f1).mid()
out = []
for tag, start, Ls in (('down_from_l1', acb('0.7188230980035892'), ['2', '1.5', '1', '0.5', '0.2', '0.1', '0.05', '0.02', '0.01', '0.001', '0.0001']),
                       ('up_from_l1', acb('0.7188230980035892'), ['2', '2.5', '3', '3.5', '4', '4.5', '5', '5.5', '6', '8', '10', '12']),
                       ('down_from_l2_pair', acb('0.6807988612912122', '0.1191924154258369'), ['6', '5.5', '5', '4.5', '4', '3.5', '3', '2.5', '2'])):
    z = start
    for Lv in Ls:
        z, fv = root(Lv, z, Lv)
        rec = {'track': tag, 'L': Lv, 'lam': z.real.str(18, radius=False), 'im': z.imag.str(3, radius=False), 'abs_E_at_root': fv.str(3, radius=False)}
        print(json.dumps(rec), flush=True); out.append(rec)
