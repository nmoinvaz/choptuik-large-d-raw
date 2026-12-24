import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_pair import *
lam=0.2646; M=7; J=130
S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M7_J46.npy",lam=lam)
print("M",M,"J",J,"nit",len(h),flush=True)
al,be=pair_blocks(S,v); nh=S.Mo//2; mu=S.mu.astype(float)
for rho in (0.02,0.035):
    rt=rho/lam**2
    N=pair_norm(al,be,rt,0.0,mu,J,True)
    print("rho %.3f balanced | "%rho+" ".join("jb%d:%.3f"%(jb,pair_tail(N,jb,M,nh)) for jb in (8,16,24,32,40,60,80,100,120)),flush=True)
