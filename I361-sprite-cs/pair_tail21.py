import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_pair import *
lam=0.2646; M=21; J=46
S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M21_J46.npy",lam=lam)
print("M",M,"J",J,"nit",len(h),flush=True)
al,be=pair_blocks(S,v); nh=S.Mo//2; mu=S.mu.astype(float)
for s in (0.0,0.35):
  for rho in (0.02,0.035):
    rt=rho/lam**2
    N=pair_norm(al,be,rt,s,mu,J,True)
    print("s %.2f rho %.3f balanced, mb=21 | "%(s,rho)+" ".join("jb%d:%.3f"%(jb,pair_tail(N,jb,21,nh)) for jb in (8,16,24,32,40)),flush=True)
    print("s %.2f rho %.3f balanced, mb=9  | "%(s,rho)+" ".join("jb%d:%.3f"%(jb,pair_tail(N,jb,9,nh)) for jb in (8,16,24,32,40)),flush=True)
