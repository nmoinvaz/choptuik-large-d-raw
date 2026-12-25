from cutlib import *
from scipy.linalg import schur, lu_factor, lu_solve
J=int(sys.argv[1]) if len(sys.argv)>1 else 80; N=int(sys.argv[2]) if len(sys.argv)>2 else 121; K=int(sys.argv[3]) if len(sys.argv)>3 else 400
ms=load_ms(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json")); om=F["om"]
C,D,s=matrices(ms,F,J,N); A=Afun(C,D,om); n=len(D); nh=J+1
h=np.pi/K; P=[step(A,h,k*h) for k in range(K)]
M=np.eye(n,dtype=complex)
for k in range(K): M=P[k]@M
r=np.exp(-0.1*np.pi/om); print("r",r,"|M|",np.linalg.norm(M,2))
T,Q,sd=schur(M,output="complex",sort=lambda x:abs(x)>r); print("outside",sd, np.sort(np.abs(np.diag(T)[:sd]))[::-1], "next |ev|", np.abs(np.diag(T)[sd:sd+3]))
Q1=Q[:,:sd]; Q2=Q[:,sd:]; T11=T[:sd,:sd]; T12=T[:sd,sd:]; T22=T[sd:,sd:]
ev,V=np.linalg.eig(T11); print("cond V",np.linalg.cond(V),"min dist",min(abs(ev)-r), "|T12|",np.linalg.norm(T12,2))
# T22 powers
KK=60; X=np.eye(n-sd,dtype=complex); nrm=[]
for k in range(KK):
    nrm.append(np.linalg.norm(X,2)/r**k); X=T22@X
print("|T22^k|/r^k:",[f"{x:.2e}" for x in nrm[::6]])
# backward pass
e=np.zeros(n,complex); e[nh+J]=1
Psi=np.eye(n,dtype=complex); gs=[None]*(K+1); gs[K]=Psi@e
for k in range(K-1,-1,-1):
    Psi=Psi@P[k]; gs[k]=Psi@e
print("check M",np.linalg.norm(Psi-M))
b=s[nh+J]/om if False else None
for k in (K,K-10,K-50,K-100,K//2,K//4,0):
    g=gs[k]; g1=Q1.conj().T@g; g2=Q2.conj().T@g
    zs=r*np.exp(2j*np.pi*np.arange(16)/16); Rg=max(np.linalg.norm(np.linalg.solve(z*np.eye(n)-M,g)) for z in zs)
    print(f"s={k*h:.3f} |g|={np.linalg.norm(g):.3e} |g_low(j<=J/2)|={np.linalg.norm(np.r_[g[:nh//2],g[nh:nh+nh//2]]):.2e} |g1|={np.linalg.norm(g1):.2e} |T12 g2|={np.linalg.norm(T12@g2):.2e}  max|Rg|(16 z)={Rg:.3e}")
