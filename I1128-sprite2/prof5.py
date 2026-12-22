import sys,time,os
sys.path.insert(0,'solver/lit_gaps_dss')
import slaving_bound as sb, numpy as np
meta,y=sb.load(os.path.expanduser('~/states/release_ls_h31_D250.0000.npz'))
fl=sb.fields(meta,y)
n1=247.0; om=2*np.pi/y[-1]
for name,x,p,m,c,q in fl[:2]+fl[-1:]:
    t=time.time(); print(name,sb.strip_check(q,n1,om,0.25),time.time()-t,flush=True)
