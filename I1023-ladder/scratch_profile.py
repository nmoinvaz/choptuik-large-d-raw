# |omega_i| of p_1, p_3, p_5 along xi on 32 x 141
import sys; sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
import numpy as np, flint, rt_ladder as R, rt_mpsolve as mps
flint.ctx.prec=R.PREC
s=R.load_dirs('cloud/dirs/141'); R.ladder(s)
xi=np.cos(np.pi*np.arange(142)/141)
for j in (0,2,4):
    w=[np.abs(mps.to_f64(np.asarray(f).ravel()).reshape(32,142)).max(0) for f in s.rm.unpack_m(s.p[j])[:4]]
    print('p',j+1,'mu %.1e'%float(s.p[j][-1].mid()))
    for x in (-1,-.95,-.9,-.8,-.6,-.4,-.2,-.05,0,.05,.2,.4,.6,.8,1):
        i=int(np.argmin(abs(xi-x))); print('   xi %+.3f '%xi[i],' '.join('%.1e'%v[i] for v in w))
