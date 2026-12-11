# E at the same xi_m with two settings of the series/mesh/precision: relative difference at complex lam
# usage: accuracy.py N "l1,l2" "re:im re:im ..."     (resolution A: K 60, 240 bits; B: K 80, 300 bits, delta 0.03, xi_c 0.25, frac 0.15, same xi_m 0.5)
import sys, os, json, time
sys.path.insert(0, os.path.expanduser('~/wac75c/solver/harmony/implosion'))
import euler_nonradial_checks as C
from flint import arb, acb
import argparse
n = int(sys.argv[1]); ells = [int(x) for x in sys.argv[2].split(',')]
pts = [tuple(float(y) for y in p.split(':')) for p in sys.argv[3].split()]
A = argparse.Namespace(S0_guess='auto', n=n, K=60, prec=240, xi_m='0.5', xi_c='0.2', delta='0.04', frac=0.2)
B = argparse.Namespace(S0_guess='auto', n=n, K=80, prec=300, xi_m='0.5', xi_c='0.25', delta='0.03', frac=0.15)
MA, SA, PA = C.polars(A, '', ells)
MB, SB, PB = C.polars(B, '', ells)
for l in ells:
    for (re, im) in pts:
        lam = acb(arb(str(re)), arb(str(im)))
        t0 = time.time()
        ea = PA[l].E(lam); eb = PB[l].E(lam)
        d = (abs(ea - eb) / max(abs(ea), abs(eb))).mid()
        print(json.dumps({'n': n, 'l': l, 'lam': '%g%+gi' % (re, im), 'abs_E_A': ea and abs(ea).str(5, radius=False), 'rel_diff': d.str(3, radius=False),
                          'ok': bool(d < arb('1e-12')), 'seconds': round(time.time() - t0, 1)}), flush=True)
