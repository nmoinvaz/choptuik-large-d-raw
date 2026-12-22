import sys,time,os
sys.path.insert(0,'solver/lit_gaps_dss')
import importlib; sb=importlib.import_module('slaving_bound'); import numpy as np
t=time.time(); print("planted",sb.planted("")[0],time.time()-t,flush=True)
meta,y=sb.load(os.path.expanduser('~/states/release_ls_h31_D250.0000.npz'))
fl=sb.fields(meta,y); name,x,p,m,c,q=fl[0]
n1=247.0; om=2*np.pi/y[-1]
t=time.time(); print(sb.trig_range(q),time.time()-t,flush=True)
t=time.time(); Bg,Bf=sb.cont_B(q,n1,om,32); print(Bf.min(),Bf.max(),time.time()-t,flush=True)
t=time.time(); print("derive",sb.derive(""),time.time()-t,flush=True)
