import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_pair import *
lam=0.2646; M=int(sys.argv[1]); J=int(sys.argv[2])
S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M%d_J46.npy"%M,lam=lam)
print("M",M,"J",J,"nit",len(h),flush=True)
al,be=pair_blocks(S,v); nh=S.Mo//2; mu=S.mu.astype(float)
jbs=[b for b in (8,16,24,32,40,60,80,100,120) if b<J-4]
for rho in (0.02,0.035,0.05):
    rt=rho/lam**2
    for tbal in (False,True):
        N=pair_norm(al,be,rt,0.0,mu,J,tbal)
        print("rho %.3f balanced %d | whole %.3g | "%(rho,tbal,N.sum(axis=(0,1,2)).max())+" ".join("jb%d:%.3f"%(jb,pair_tail(N,jb,M,nh)) for jb in jbs),flush=True)
rho=0.02; rt=rho/lam**2
N=pair_norm(al,be,rt,0.0,mu,J,True)
for jb in (16,40):
    print("parts (target field, source field) at rho 0.02 balanced, jb",jb,{k:round(float(v),3) for k,v in pair_tail_parts(N,jb,M,nh).items()})
N=pair_norm(al,be,rt,0.0,mu,J,False)
for jb in (16,40):
    print("parts at rho 0.02 unbalanced, jb",jb,{k:round(float(v),3) for k,v in pair_tail_parts(N,jb,M,nh).items()})
