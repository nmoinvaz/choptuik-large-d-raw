import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
theirs={100000:1.6439974948659,10000:1.6449309894807,4000:1.6464857939382,2000:1.6490743134971,1000:1.6542408539280,500:1.6645325568433,250:1.6849552059860,150:1.7118670270099,100:1.7450264854007}
direct={100000:1.64399749514007,10000:1.64493098975030,4000:1.64648579420010,2000:1.64907431374529,1000:1.65424085414589,250:1.68495520594156,150:1.71186702661391,100:1.74502648443282}
M=13; J=44; lam=0.25
Sinf,vinf,_=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M13_J46.npy",lam=lam)
w,a,s=Sinf.blocks(vinf); v=None
for D in (100000,10000,4000,2000,1000,500,250,150,100):
    eps=1/(D-2.0)
    S=Series(M,J,eps,scale=lam,c0const=True)
    if v is None: v=S.pack(np.array([w]),None,np.concatenate([a,np.zeros((1,S.Mo))])[None],s[None])[0]
    v,r,h=S.newton(v,verbose=False)
    d=2*np.pi/v[0]
    print("M13 J%d c0=1 D %6d Delta %.13f theirs %.13f diff %.1e ; minus direct %s (theirs %s)"%(J,D,d,theirs[D],d-theirs[D],("%.1e"%(d-direct[D])) if D in direct else "-",("%.1e"%(theirs[D]-direct[D])) if D in direct else "-"),flush=True)
