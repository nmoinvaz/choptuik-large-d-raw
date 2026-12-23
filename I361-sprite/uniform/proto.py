import json, math, sys
import numpy as np
d=json.load(open('/home/sprite/out361n/crude251.json'))
w=3.82213589362426
tau=6.2607100; cS=0.52728948; cb=0.97776699; Ths=15.741172; Thv=0.51984879; Thd=4.3798677; Ba=1.0975309; Bb=0.27189523; r1=3.3602289
theta=0.5227; k1,k2,k3,k4=0.33,0.08,0.31,0.075
def rhs(nu, xh, vh, eh, K, a, hx, hv, he, kmul=1.0):
    # hx[m],hv[m],he[m]: stripped hypothesis sequences (index by odd m) dict; returns normalized (x,v,e) coefficients: value/(K^nu nu^-a) etc
    ks=range(2,nu,2)
    X={m:hx[m] for m in range(1,nu-1,2)}
    VS={m:hv[m] for m in range(1,nu-1,2)}
    EP={m:he[m] for m in range(1,nu-1,2)}
    gam={}; G={}; Gb={0:1.0}
    for k in range(2,nu,2):
        gam[k]=sum(X[k1]*X[k-k1] for k1 in range(1,k,2))/8
        G[k]=tau*gam[k]+cS*tau*sum(G[k1]*gam[k-k1] for k1 in range(2,k-1,2))
        Gb[k]=sum(2/w*gam[m]*Gb[k-m] for m in range(2,k+1,2))/k
    Q=Gb[nu-1]
    vs=0.0;lam=0.0;S1=0.0;tail_d=0.0;head=0.0
    j0=2*nu; f=j0*j0/(j0*j0-0.25)
    for kk in ks:
        m=nu-kk
        vs+=X[m]*(gam[kk]*(2+m*w/r1)+G[kk]*(Ba+m*w*Bb))+VS[m]*(gam[kk]/r1+G[kk]*Bb)
        lam+=G[kk]*(cb*(Ths*X[m]+Thv*VS[m])+Thd*X[m])
        Qm=1.0 if m==1 else Gb[m-1]
        S1+=gam[kk]*m*Qm
        tail_d+=gam[kk]*(EP[m]*(cb*(2+w/2)*f+1)+VS[m]*cb*f)
        head+=gam[kk]*(k1*X[m]+k2*VS[m]/nu)+G[kk]*(k3*X[m]+k4*VS[m]/nu)
    psi=d[str(nu)]['psi'] if str(nu) in d else 18.2*nu
    C2=psi*Q+S1*cb*w*f+tail_d+lam
    e=C2*(j0+4)/(j0+2)
    x=Q*(1+(1+theta)/(1-theta))+C2/(j0-1)+head/(1-theta)
    return x,vs,e
def run(K,a,nu0,N,iters=60):
    # base
    bx=max(d[str(m)]['X']*m**a/K**m for m in range(3,nu0-1,2)); bx=max(bx,1/K)
    bv=max(d[str(m)]['vs']*m**(a-1)/K**m for m in range(3,nu0-1,2))
    be=max(d[str(m)]['eps']*m**(a-1)/K**m for m in range(3,nu0-1,2))
    y=np.array([bx,bv,be])
    y0=y.copy()
    for it in range(iters):
        xh,vh,eh=y
        hx={m:xh*m**-a for m in range(1,N+1,2)}
        hv={m:vh*m**(1-a) for m in range(1,N+1,2)}; hv[1]=0.0
        he={m:eh*m**(1-a) for m in range(1,N+1,2)}; he[1]=0.0
        worst=np.zeros(3)
        for nu in range(nu0,N+1,2*max(1,(N-nu0)//20//2) if N>nu0 else 2):
            nu=nu if nu%2==1 else nu+1
            x,v,e=rhs(nu,xh,vh,eh,K,a,hx,hv,he)
            sc=nu**-a
            worst=np.maximum(worst,np.array([x/ (K**0)*1/sc, v/(nu**(1-a)), e/(nu**(1-a))]))
        # note: rhs works in stripped units, hypothesis stripped (K^m removed), so ratio compares stripped RHS to nu^-a
        y2=np.maximum(y0,worst)
        if np.allclose(y2,y,rtol=1e-9): return y2,True,y0
        y=y2
        if y.max()>1e30: return y,False,y0
    return y,False,y0
if __name__=='__main__':
    a=float(sys.argv[1]); nu0=int(sys.argv[2]); N=int(sys.argv[3])
    for K in [3.0,3.5,4,5,6,8,10,15,20]:
        y,ok,y0=run(K,a,nu0,N)
        print(K,ok,y,y0,flush=True)
