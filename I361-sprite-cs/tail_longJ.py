import sys; sys.path.insert(0,"/home/sprite/w361cs/solver/inner_conv")
import numpy as np
from series_second import *
from series_second_backward import *
lam=0.2646; M=7; J=int(sys.argv[1])
S,v,h=inf_at_J(M,J,"/home/sprite/out361cs/states/inf_M7_J46.npy",lam=lam)
print("J",J,"nit",len(h),"Delta %.13f"%(2*np.pi/(v[0])),flush=True)
alpha,beta,la,lb,w=T_from_full(S,v)
nh=S.Mo//2; mu=S.mu.astype(float)
aT=-alpha.copy(); bT=-beta.copy()
for j in range(J+1):
    for m in range(nh): aT[j,m,j,m]+=1.0
for rho in (0.02,0.035,0.05,0.065):
    rt=rho/lam**2
    NT=weighted_norm_matrix(aT,bT,rt,0.0,mu)
    out=[]
    for jb in (8,16,24,32,40,60,80,100):
        if jb<J-6: out.append("jb%d:%.3f"%(jb,tail_norm(NT,jb,7,nh)[0]))
    print("rho",rho,"M=7 J=%d s=0 | "%J," ".join(out),flush=True)
