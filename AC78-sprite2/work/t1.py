import sys; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
p = Par(arb(1)/3)
us = sonic_point(0.4, p)
print([x.str(20) for x in us])
# consistency: Dt, Nw, NVs at sonic point
u = [arb_series([c], prec=1) for c in us]
Dt, Nw, NVs, Lz, Lq1 = forms(u, p)
print('Dt', Dt.coeffs()[0].str(5), 'Nw', Nw.coeffs()[0].str(5), 'NVs', NVs.coeffs()[0].str(5), 'C', constraint(us, p).str(5))
sl = slopes(us, p)
for lam, u1 in sl: print('lam', mp.nstr(lam, 12), [mp.nstr(t, 10) for t in u1])
Lw, LV, Lz_, Lq = rhs([arb_series([c], prec=1) for c in us], p) if False else (0,0,0,0)
print('Lz, Lq at s:', (Lz.coeffs()[0]).str(10), (Lq1.coeffs()[0]/(1-us[1]**2)).str(10))
