import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_backward import *
lam=0.2646; M=7; J=100
S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M7_J46.npy",lam=lam)
alpha,beta,la,lb,w=T_from_full(S,v)
nh=S.Mo//2; mu=S.mu.astype(float)
aT=-alpha.copy(); bT=-beta.copy()
for j in range(J+1):
    for m in range(nh): aT[j,m,j,m]+=1.0
rho=0.02; rt=rho/lam**2
N=weighted_norm_matrix(aT,bT,rt,0.0,mu)
for jp in (30,60):
    for mp in (0,3):
        col=N[:,:,jp,mp]                      # (target j, target m)
        by=col.sum(axis=1)
        print("source (j'=%d, mu'=%d): total %.3f ; by j-j':"%(jp,2*mp+1,by.sum()), {int(j-jp):round(float(by[j]),3) for j in range(max(0,jp-3),min(J+1,jp+12)) if by[j]>0.01}, " mass at j-j'>=12: %.3f"%by[jp+12:].sum())
# c^{-1} - 1 multiplier norm and the displayed linear term at j'=60
print("linear term 2(j+1)/(rho|la lb|) at j=59, mu=1: %.3f"%(2*60/(rho*abs(la[59,0]*lb[59,0]))))
