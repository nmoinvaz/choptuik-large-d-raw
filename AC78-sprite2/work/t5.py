import sys, time; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
from fluid_css_core import *
import fluid_css_core as fc
kk = sys.argv[1]; y = float(sys.argv[2]); za = float(sys.argv[3]); fc.CN[0] = int(sys.argv[4])
p = Par(arb(kk))
zs = y * float(p.sk.mid())
cs, us, lam = sonic_series(zs, 28, p, 0)
print('sonic', [float(x.mid()) for x in us], 'lam', float(lam))
u, dl, steps, status = integrate_to_z(cs, us, za, p, n=28)
print(status, steps, 'dl', float(dl.mid()), [float(x.mid()) for x in u] if u else None)
if status == 'reach':
    w_t, V_t = u[0], u[1]
    print('w_t/za^2 =', float(w_t.mid())/za**2, 'V_t/za =', float(V_t.mid())/za)
    x, uu = reg_point(arb(w_t.mid())/za**2, za, p, fc.CN[0])
    print('reg point at R0 guess:', float(x.mid()), [float(a.mid()) for a in uu])
    print(defect(w_t, V_t, za, p, n=fc.CN[0]))
