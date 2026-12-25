import sys,os,math
sys.path.insert(0,os.path.expanduser("~/w361ehh/solver/inner_conv")); sys.argv=["mode_cut.py"]
import numpy as np, mode_cut as mc
for slope in (2.0,3.0):
  for J in (6,10):
    C,D,om,L=mc.planted(seed=3)
    D=np.concatenate([np.where(np.arange(L)<2,0.3+0.9*np.arange(L),0.3+slope*np.arange(L)),np.where(np.arange(L)<2,0.4+0.9*np.arange(L),0.4+slope*np.arange(L))])
    n=2*L; nh=J+1; ix=np.concatenate([np.arange(nh),L+np.arange(nh)])
    Mf,_=mc.monodromy(mc.A_of(C,D,om),400); Mh,_=mc.monodromy(mc.A_of(C[np.ix_(range(9),ix,ix)],D[ix],om),400)
    E=Mf.copy(); E[np.ix_(ix,ix)]-=Mh; t=np.setdiff1d(np.arange(n),ix)
    ev=np.sort(np.abs(np.linalg.eigvals(Mh)))[::-1][:6]
    print(slope,J,"Ehh",np.linalg.norm(E[np.ix_(ix,ix)],2),"Eht",np.linalg.norm(E[np.ix_(ix,t)],2),"Eth",np.linalg.norm(E[np.ix_(t,ix)],2),"|M|",np.linalg.norm(Mf,2),"ev",ev)
