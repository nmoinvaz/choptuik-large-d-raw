import sys
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
np.set_printoptions(linewidth=200, precision=6)
for sol in ['/home/sprite/outac78/hB/B/k0.1.json','/home/sprite/outac78/hB/B/k0.05.json','/home/sprite/outac78/ec/ec_k13_za05_d20.json']:
    m,_=fd.build_model(sol,'R1',None,3.0)
    p=m.poles(6)
    print(sol.split('/')[-2:], 'poles', p)
    for kp in p[:2]:
        eps=np.array([-1e-2,-1e-3,-1e-4,1e-4,1e-3,1e-2])
        s,l=m.W(kp+eps+0j)
        w=s.real*np.exp(l)
        print('  kappa_m %.6f  W(kappa_m+eps)'%kp, w, ' W*eps', w*eps)
