import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
np.set_printoptions(linewidth=200, precision=3)
fd.RES['R2x']=dict(fd.RES['R2']); fd.RES['R2x'].update(xm=1.0, lfrac=0.3, tn=1.5)
sol='/home/sprite/outac78/ec/ec_k13_za05_d20.json'
ks=np.array([0.5,1.5,3+2j,10+5j,20+10j,40-20j,60+5j,30+24j,0.02+7j,14+7j])
out={}
for res in ['R1','R2x']:
    m,_=fd.build_model(sol,res,None,64.0)
    s,l=m.W(ks); out[res]=s*np.exp(l)
    # also truncated versions
print('kappa', ks)
r=out['R1']/out['R2x']
print('|W1/W2x|-1 (should be ~0 if the same function):', np.abs(r-1))
print('log|W| R1', np.log(np.abs(out['R1'])))
