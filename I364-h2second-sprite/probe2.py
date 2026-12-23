import sys, time
sys.path.insert(0, '/home/sprite/w364w/solver/proof')
import lemma6_sector_M as LS
import fixed_point_M as FPM
from flint import arb, acb, ctx
t=time.time()
ctx.prec=320
xs = LS.xs_of(3, "1e-9")
sa,N,P,Q,C,R = FPM.setup_M(xs, 3, "0.110", 320, 44, None)
print("N",N, "time", time.time()-t)
for z in (0.002, 0.0086):
    zz = acb(z)*acb(0.5,0.866)
    for mu in sa.odd:
        v=P[mu](zz); print(" P",mu, "rad", float(v.real.rad()), float(abs(v.real.mid())))
    for nu in sa.even:
        v=C[nu](zz); print(" C",nu, "rad", float(v.real.rad()))
