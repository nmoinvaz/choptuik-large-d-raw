# which numerics component makes W of R1 and of its partner differ at k = 0.0700?  usage: res_variants.py SOL.json VARIANT
import sys, os
sys.path.insert(0, os.path.expanduser('CHECKOUT/solver/matter'))
import numpy as np
from flint import ctx
import fluid_css_det as fd
import fluid_css_count as cnt
ctx.prec = int(os.environ.get('FCS_PREC', 512))
sol, var = sys.argv[1], sys.argv[2]
r = dict(fd.RES['R1'])
base = dict(fd.RES['R1'])
R2 = fd.RES['R2']
if var == 'base':
    pass
elif var == 'R2':
    r = dict(R2); r.update(xm=base['xm'], lfrac=base['lfrac'], tn=base['tn'])
else:
    keys = var.split('+')
    for kk in keys:
        r[kk] = R2[kk]
fd.RES['V'] = r
kmax = float(np.hypot(64.0, 24.0)) + 3.0
m, _ = fd.build_model(sol, 'V', None, kmax)
pts = np.array([0.5 + 0j, 3.0 + 0j, 8.0 + 2j, 14.0 - 5j, 19.0 + 6j, -0.25 + 6j])
s, l = cnt.eval_W(m, pts)
print(var, ' '.join('%.10f%+.10fj/%.6f' % ((s[i] * np.exp(l[i] - l[0])).real, (s[i] * np.exp(l[i] - l[0])).imag, l[0]) if i == 0 else '%.6e%+.6ej' % ((s[i] * np.exp(l[i] - l[0])).real, (s[i] * np.exp(l[i] - l[0])).imag) for i in range(len(pts))))
