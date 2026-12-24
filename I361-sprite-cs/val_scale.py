import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_backward import *
M=5; J=16
res=[]
for lam in (1.0,0.2646):
    S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M5_J46.npy",lam=lam)
    al,be,la,lb,w=T_from_full(S,v); nh=S.Mo//2
    aT=-al.copy(); bT=-be.copy()
    for j in range(J+1):
        for m in range(nh): aT[j,m,j,m]+=1.0
    rho=0.03; N=weighted_norm_matrix(aT,bT,rho/lam**2,0.0,S.mu.astype(float))
    res.append((lam,N.sum(axis=(0,1)).max(),[tail_norm(N,jb,M,nh)[0] for jb in (4,8,12)],2*np.pi/v[0]))
    if lam==1.0:
        a1,b1,_,_,_=build_T(S,v); aT1=-a1.copy(); bT1=-b1.copy()
        for j in range(J+1):
            for m in range(nh): aT1[j,m,j,m]+=1.0
        N1=weighted_norm_matrix(aT1,bT1,rho,0.0,S.mu.astype(float)); res.append(("direct",N1.sum(axis=(0,1)).max(),[tail_norm(N1,jb,M,nh)[0] for jb in (4,8,12)],0))
for r in res: print(r)
