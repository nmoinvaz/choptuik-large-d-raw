from rtser2 import *
def tnewton(s,x,cuts,it=8,tol=1e-13,say=True):
    s.ph=x[2*s.n0],x[2*s.n0+1]
    for cut in cuts:
        tr=[]; r,A=s.res(x)
        for i in range(it):
            c=np.linalg.norm(A,axis=0); U,S,V=np.linalg.svd(A/c); k=int((S>cut).sum()); y=-(V[:k].T@((U.T@r)[:k]/S[:k]))/c; lam=1.
            m0=np.abs(r).max()
            while True:
                rn=s.res(x+lam*y,False)[0]; p=np.linalg.norm((U.T@rn)[:k]/S[:k]); p0=np.linalg.norm((U.T@r)[:k]/S[:k])
                if p<(1-.2*lam)*p0 or p0<1e-10 or lam<1e-3: break
                lam/=2
            x=x+lam*y; tr.append(f'{np.abs(y).max():.0e}'+('' if lam==1 else f'*{lam:.2g}')); r,A=s.res(x)
            if np.abs(y).max()<tol or lam<1e-3: break
        print(f'  cut {cut:g}: {s.n-k} out, next {S[k-1]:.0e} |r| {np.abs(r).max():.0e} Delta-ref {s.Delta(x)-REF:.2e} steps',' '.join(tr),flush=True)
        s.S=S; print("     sv"," ".join("%.0e"%v for v in S[-6:]),"%.0f s"%(time.time()-T0),flush=True)
    return x
T0=time.time(); REF=1.7450264844328231
if __name__=='__main__':
    P,H,J,rho,J0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); t0=time.time()
    s,x=start(P,H,J,rho,J0); print('H',H,'J',J,'rho',rho,'J0',J0,'|r0| %.0e'%np.abs(s.res(x,False)[0]).max())
    x=tnewton(s,x,[float(v) for v in sys.argv[6].split(',')]); print('sv',' '.join('%.0e'%v for v in s.S[-8:]),'%.0f s'%(time.time()-t0)); X=np.abs(x[:-1].reshape(J+1,-1)).max(1); print('orders',' '.join('%.0e'%v for v in X[::max(1,J//10)]))
    if len(sys.argv)>7: np.savez(sys.argv[7],x=x,D=s.D,H=H,J=J,rho=rho)
