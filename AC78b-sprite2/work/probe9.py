import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
import fluid_css_modes as fm
sol=sys.argv[1]; kmax=float(sys.argv[2])
r=dict(fd.RES['R1'])
bg, s, rr = fm.build(sol, tol=26.0, nsonic=r['nsonic_bg'], nstep=r['nstep_bg'], ncentre=r['ncentre_bg'])
pieces=[(float(l0.mid()),[fd.fcoef(c) for c in cs],float(h),fd.fc.radius_est(cs,len(cs[0]))) for (l0,cs,h) in bg.pieces]
print('radii', [round(p[3],3) for p in pieces])
print('l0', [round(p[0],3) for p in pieces], 'dl', float(bg.dl.mid()))
