# where on the boundary of the box Y2 the partner numerics disagree (acc_vs_partner)
import sys, os
sys.path.insert(0, os.path.expanduser('CHECKOUT/solver/matter'))
import numpy as np
from flint import ctx
import fluid_css_det as fd
import fluid_css_count as cnt
import fluid_css_counts_run as cr
ctx.prec = int(os.environ.get('FCS_PREC', 512))
sol, res = sys.argv[1], sys.argv[2]
a, b, y = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
kmax = float(np.hypot(64.0, 24.0)) + 3.0
m, _ = fd.build_model(sol, res, None, kmax)
pres = cr.partner_res(res)
mp, _ = fd.build_model(sol, pres, None, kmax)
poles = m.poles(400)
box = cnt.Box(m, a, b, y, poles, [], [])
r = cnt.count_box(box)
pts = np.array(r['pts'])
s1, l1 = cnt.eval_W(m, pts)
s2, l2 = cnt.eval_W(mp, pts)
acc = np.abs(s1 * np.exp(l1 - l2) / s2 - 1)
order = np.argsort(-acc)[:8]
print('count', r['count'], 'npts', len(pts))
for i in order:
    print('  kappa = %.4f%+.4fi  acc = %.2e  lnW = %.1f / %.1f' % (pts[i].real, pts[i].imag, acc[i], l1[i], l2[i]))
for lo, hi in [(-0.3, 1), (1, 5), (5, 10), (10, 14), (14, 17), (17, 20.1)]:
    sel = (pts.real >= lo) & (pts.real < hi)
    if sel.any():
        print('  Re kappa in [%g, %g): %d points, max acc %.2e' % (lo, hi, sel.sum(), acc[sel].max()))
