import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
import fluid_css_modes as fm
sol=sys.argv[1]; kmax=float(sys.argv[2])
t0=time.time()
r=fd.RES['R1']
bg, s, rr = fm.build(sol, tol=26.0, nsonic=r['nsonic_bg'], nstep=r['nstep_bg'], ncentre=r['ncentre_bg'])
print('build bg %.1f s'%(time.time()-t0), 'pieces', len(bg.pieces), 'k', bg.k, 'xs', bg.xs, 'xa', float(bg.xa.mid()), 'dl', float(bg.dl.mid()))
for l0,cs,h in bg.pieces[:5]: print('  piece l0 %.4f h %.5f'%(float(l0.mid()),h))
t0=time.time()
orig=fd.Model.build_series
m=fd.Model.__new__(fd.Model)
import types
# time the steps plan
m.bg=bg; m.res=r; m.mutate=None; m.kmax=kmax; m.k=bg.k
m.c=float(bg.c.mid()); m.xa=float(bg.xa.mid()); m.dl=float(bg.dl.mid())
m.pieces=[(float(l0.mid()),[fd.fcoef(c) for c in cs],float(h),fd.fc.radius_est(cs,len(cs[0]))) for (l0,cs,h) in bg.pieces]
m.centre=[fd.fcoef(c) for c in bg.centre]
m.sc=float(fd.fc.centre_scale(bg.R0,bg.p.k).mid()); m.rad_c_xt=fd.fc.radius_est(bg.centre,len(bg.centre[0]))
m.build_series()
print('series %.1f s'%(time.time()-t0),'steps',len(m.steps),'l_start',m.l_start,'rad_c',m.radx,'sc',m.sc)
print('diag', m.diag)
