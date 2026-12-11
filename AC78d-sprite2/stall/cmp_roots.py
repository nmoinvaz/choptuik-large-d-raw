# sonic-side state at z_m = z_s/2 on slope root 1 and on root 0 at the same (k, y): do they converge as 2 lam1 - lam0 -> 0 ?
import sys, json, os
sys.path.insert(0, os.path.expanduser('CHECKOUT/solver/matter'))
os.environ['ECHMIN'] = '1e-12'
import fluid_css_ec_cont as ec
import fluid_css_core as fc
from flint import arb, ctx
ctx.prec = 512
ec.HMIN = 1e-12
for f in sys.argv[1:]:
    for line in open(f):
        d = json.loads(line)
        k, y = arb(d['k']), arb(d['y'])
        out = []
        for which in (1, 0):
            os.environ['ECROOT'] = str(which)
            p = ec.make_p(k)
            try:
                u, dl, lam, us = ec.sonic_side(k, y, 0.5, p)
                out.append((float(u[0].mid()), float(u[1].mid()), float(u[3].mid()), float(lam), dl))
            except Exception as e:
                out.append(None)
        if out[0] and out[1]:
            print('k=%.6f y=%.6f  root1 (w,V,q) = %.9f %.9f %.9f  root0 = %.9f %.9f %.9f  |dw|=%.2e |dV|=%.2e  lam1 %.6f lam0 %.6f' % (
                float(k.mid()), float(y.mid()), out[0][0], out[0][1], out[0][2], out[1][0], out[1][1], out[1][2], abs(out[0][0] - out[1][0]), abs(out[0][1] - out[1][1]), out[0][3], out[1][3]), flush=True)
        else:
            print('k=%.6f failed %s' % (float(k.mid()), out), flush=True)
