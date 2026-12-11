import sys, time; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
from fluid_css_core import _resid
p = Par(arb(1)/3)
for which in (0, 1):
    t0 = time.time()
    coeffs, us, lam = sonic_series(0.4, 24, p, which)
    print('root', which, 'lam', mp.nstr(lam, 10), 'time %.1fs' % (time.time()-t0))
    for i in range(4): print('  ', [c.str(8) for c in coeffs[i][:6]], '...', coeffs[i][-1].str(5))
    # check the ODE: residual of regularized eqs at orders 2..n-1 with the final series
    n = len(coeffs[0])
    worst = 0
    for m in range(2, n-1):
        r = _resid(coeffs, m, p, False)
        worst = max(worst, max(abs(float(x.mid())) for x in r))
    print('  worst regularized residual', worst)
    # radius
    print('  radius est', radius_est(coeffs, 24))
t0 = time.time()
cs = centre_series(5, 16, p)
print('centre series time %.1f' % (time.time()-t0))
for i in range(4): print('  ', [c.str(8) for c in cs[i][:7]])
