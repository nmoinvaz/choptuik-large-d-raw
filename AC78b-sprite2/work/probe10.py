import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
import fluid_css_modes as fm
sol=sys.argv[1]; kmax=float(sys.argv[2])
r=dict(fd.RES['R1'])
bg, s, rr = fm.build(sol, tol=26.0, nsonic=r['nsonic_bg'], nstep=r['nstep_bg'], ncentre=r['ncentre_bg'])
m=fd.Model.__new__(fd.Model)
m.bg=bg; m.res=r; m.mutate=None; m.kmax=kmax; m.k=bg.k
m.c=float(bg.c.mid()); m.xa=float(bg.xa.mid()); m.dl=float(bg.dl.mid())
m.pieces=[(float(l0.mid()),[fd.fcoef(c) for c in cs],float(h),fd.fc.radius_est(cs,len(cs[0]))) for (l0,cs,h) in bg.pieces]
K=48; circ=np.exp(2j*np.pi*np.arange(K)/K)
for l in [m.dl, m.dl/2, -1.0, -0.5, -0.2, -0.05]:
    i=m.piece_at(l)
    f=m.fields_piece(i,(l-m.pieces[i][0])+0.1*circ[:1])
    Ab0,Ab1=m.Abar(f)
    print('l %.3f x %.4g  |Ab0| %.3g |Ab1| %.3g'%(l, m.c*np.exp(l), np.linalg.norm(Ab0[0],2), np.linalg.norm(Ab1[0],2)))
