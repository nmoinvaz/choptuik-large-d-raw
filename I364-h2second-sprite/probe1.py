import sys, time
sys.path.insert(0, '/home/sprite/w364w/solver/proof')
import lemma6_sector_M as LS
import fixed_point_M as FPM
from flint import arb, acb, ctx
t=time.time()
for box in ("0","1e-9"):
    ctx.prec=320
    xs = LS.xs_of(3, box)
    sa,N,P,Q,C,R = FPM.setup_M(xs, 3, "0.110", 320, None, None)
    print(box, "N",N, "time", time.time()-t)
    for z in (0.002, 0.0086):
        zz = acb(z)*acb(0.5,0.866)
        for mu in sa.odd:
            v=P[mu](zz); print(" P",mu, v.real.str(8), "rad", float(v.real.rad()))
        for nu in sa.even:
            v=C[nu](zz); print(" C",nu, v.real.str(8), "rad", float(v.real.rad()))
    print("w", sa.w.str(10), "odd", sa.odd, "even", sa.even)
