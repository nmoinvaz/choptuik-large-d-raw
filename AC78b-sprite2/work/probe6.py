import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
from scipy.optimize import brentq
np.set_printoptions(linewidth=200, precision=6)
for res in ['R1','R2']:
    for kmax in [8.0, 64.0]:
        t0=time.time()
        m, sol = fd.build_model('/home/sprite/outac78/ec/ec_k13_za05_d20.json',res,None,kmax)
        t1=time.time()
        f=lambda x: (lambda s,l:(s[0].real*np.exp(l[0]-0)))(*m.W(np.array([x+0j])))
        z1=brentq(f,0.9,1.2,xtol=1e-14); z2=brentq(f,2.7,2.9,xtol=1e-14)
        t2=time.time()
        ks=np.array([20+10j, 40-20j, 60+5j])
        s,l=m.W(ks)
        print(res,kmax,'build %.1fs zeros %.12f %.12f'%(t1-t0,z1,z2),'steps',len(m.steps),'l_start %.3f'%m.l_start, 'W(large)', np.round(np.log(np.abs(s))+l,3), np.round(np.angle(s),4),'t %.1f'%(time.time()-t2))
