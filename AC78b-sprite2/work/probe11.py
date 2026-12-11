import sys, time
sys.path.insert(0,'/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
fd.RES['R2x']=dict(fd.RES['R2']); fd.RES['R2x'].update(xm=1.0, lfrac=0.3, tn=1.5)
sol=sys.argv[1]; kmax=float(sys.argv[2])
ks=np.array([0.5,1.0,3+2j,8.7+0j,10+5j,14+7j,0.02+7j,kmax*0.7+0.5j*kmax*0.7])
out={}
for res in ['R1','R2x']:
    t0=time.time()
    m,_=fd.build_model(sol,res,None,kmax)
    t1=time.time()
    s,l=m.W(ks); out[res]=s*np.exp(l)
    print(res,'build %.1f s, steps %d, l_start %.4f, W() %.1f s'%(t1-t0,len(m.steps),m.l_start,time.time()-t1))
print('|W1/W2x-1|',np.abs(out['R1']/out['R2x']-1))
