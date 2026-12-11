import sys, time; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
p = Par(arb(1)/3)
zs, which = float(sys.argv[1]), int(sys.argv[2])
sign = -1 if len(sys.argv) < 4 else int(sys.argv[3])
cs, us, lam = sonic_series(zs, 28, p, which)
print('sonic', [float(x.mid()) for x in us], 'lam', float(lam))
rad = radius_est(cs, 28); h = rad * 10 ** (-24 / 28) * 0.8
print('sonic radius', rad)
l = 0.0
u = [mid(evalpoly(cs[i], arb(sign * h))) for i in range(4)]; l += sign * h
for it in range(60):
    c = step_series(u, 28, p)
    rad = radius_est(c, 28); h = rad * 10 ** (-24 / 28) * 0.8
    Dt = forms([arb_series([x], prec=1) for x in u], p)[0].coeffs()[0]
    print('l=%8.4f w=%.5g V=%.5g z=%.5g q=%.5g Dt=%.3g rad=%.3g C=%.1e' % (l, *[float(x.mid()) for x in u], float(Dt.mid()), rad, float(constraint(u, p).mid())))
    if h < 1e-6: break
    u = [mid(evalpoly(c[i], arb(sign * h))) for i in range(4)]; l += sign * h
