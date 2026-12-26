#!/usr/bin/env python3
"""ef_ode.py: echo-free solutions at D = infinity from the phase of the center's solution (proof of Theorem A, NO_ECHO_LARGE_D.md, at kappa = 0).
zeta D (2 zeta z f' - 1 - f) = lam z^2 f, D = 1 + zeta(2f + f^2), z = zeta - 1, lam = r^2, w = L(ln zeta + 1/zeta - 1), L = lam/2.
f_c real on 0 < zeta < 1, f_1 real on zeta > 1, both slow; carried by Taylor steps to w = -X; the rest of the way by the expansion in 1/lam.
Smooth exactly when Phi = arg (f_c - f_1) on zeta < 0 is a multiple of pi."""
import math, sys, time
from flint import arb, acb, ctx, fmpq_poly, fmpq
def slow(K):
    """f = sum P_k(z)/z^(2k) lam^-k; E_k the same for (1 - zeta f^2)/D^2"""
    Z=fmpq_poly([1,1]); z=fmpq_poly([0,1]); zero=fmpq_poly([0]); one=fmpq_poly([1])
    P=[zero]; Dk=[one]; F2=[zero]
    B=[-one]                      # 2 zeta z f' - 1 - f
    for k in range(K):
        s=zero
        for i in range(k+1): s+=Dk[i]*B[k-i]
        p=Z*s; P.append(p); m=k+1
        F2.append(sum((P[i]*P[m-i] for i in range(1,m)),zero)); Dk.append(Z*(2*p+F2[m]))
        B.append(2*Z*(z*p.derivative()-2*m*p)-p)
    I=[one]
    for m in range(1,K+1): I.append(-sum((Dk[i]*I[m-i] for i in range(1,m+1)),zero))
    I2=[sum((I[i]*I[m-i] for i in range(m+1)),zero) for m in range(K+1)]
    N=[one]+[-Z*F2[m] for m in range(1,K+1)]
    E=[sum((N[i]*I2[m-i] for i in range(m+1)),zero) for m in range(K+1)]
    G=[]                          # z E_k/(2 zeta^2) for k >= 1, exact division
    for k in range(1,K+1):
        q,r=divmod(z*E[k],Z*Z); assert r==0; G.append(q*fmpq(1,2))
    return P,G
def ev(p,z):
    t=acb(0)
    for i in range(p.degree(),-1,-1): t=t*z+arb(p[i])
    return t
class Sol:
    def __init__(s,lam,K=40,X=120,W=300,order=90,prec=900,tab=None):
        ctx.prec=prec; s.lam=arb(lam); s.L=s.lam/2; s.K,s.X,s.W,s.order=K,X,W,order; s.P,s.G=tab
    def w(s,x): return s.L*(x.log()+1/x-1)
    def inv(s,w,x):
        for _ in range(60):
            d=(s.w(x)-w)/(s.L*(x-1)/x**2); x=(x-d); x=acb(x.real.mid(),x.imag.mid())
            if abs(d)<arb(2)**(-ctx.prec+40): return x
        raise SystemExit("no inverse")
    def f0(s,x):
        z=x-1; t=acb(0); y=1/(s.lam*z*z)
        for k in range(s.K,0,-1): t=(t+ev(s.P[k],z))*y
        return t
    def step(s,a,f,h):
        n=s.order; z0=a-1; F=[f]; q=[]; G=[]; Pp=[]; Y=[]; lam=s.lam
        c=[2*a*z0,2*(a+z0),acb(2)]      # 2 zeta z
        zz=[z0*z0,2*z0,acb(1)]; a2=[a*a,2*a,acb(1)]
        for k in range(n):
            q.append(2*F[k]+sum((F[i]*F[k-i] for i in range(k+1)),acb(0)))
            g=sum((a2[i]*q[k-i] for i in range(min(k,2)+1)),acb(0))
            if k==0: g+=a
            if k==1: g+=1
            G.append(g); Pp.append(sum((c[i]*G[k-i] for i in range(min(k,2)+1)),acb(0)))
            rhs=G[k]+sum((G[i]*F[k-i] for i in range(k+1)),acb(0))+lam*sum((zz[i]*F[k-i] for i in range(min(k,2)+1)),acb(0))
            y=(rhs-sum((Pp[i]*Y[k-i] for i in range(1,k+1)),acb(0)))/Pp[0]
            y=acb(y.real.mid(),y.imag.mid()); Y.append(y); F.append(y/(k+1))
        t=acb(0)
        for v in reversed(F): t=t*h+v
        s.last=max(s.last,float(abs(F[-1]*h**n)))
        return acb(t.real.mid(),t.imag.mid())
    def carry(s,side):
        """side +1: f_1 from zeta > 1; -1: f_c from zeta < 1. path in w: from W along the slit to X, then round the tip to -X"""
        pi=arb.pi(); pts=[]; w=float(s.W)
        while w>s.X+1e-9: pts.append(acb(w)); w-=min(12.0,0.12*w,max(w-s.X,1e-6)) if w-s.X>1e-6 else 0
        m=36
        for i in range(m+1): pts.append(acb(s.X)*(acb(0,1)*pi*i/m*side).exp())
        q=float(s.W)/float(s.L); lo,hi=(0.0,q+2.0) if side>0 else (-math.log(q+3.0)-1.0,0.0)
        for _ in range(100):
            m=(lo+hi)/2; big=m+math.exp(-m)-1>q
            if side>0: lo,hi=(lo,m) if big else (m,hi)
            else: lo,hi=(m,hi) if big else (lo,m)
        x=acb(math.exp(lo) if abs(lo)>1e-5 else 1+lo)
        x=s.inv(pts[0],x); f=s.f0(x); s.last=0.0
        for p in pts[1:]:
            y=s.inv(p,x+(p-s.w(x))/(s.L*(x-1)/x**2)); f=s.step(x,f,y-x); x=y
        return x,f
    def phase(s):
        x1,f1=s.carry(1); l1=s.last; xc,fc=s.carry(-1); s.last=max(s.last,l1)
        assert abs(x1-xc)<arb("1e-60"),(x1.str(8),xc.str(8)); d=fc-f1; z=x1-1
        rho=arb(2)*0; pr=acb(0); lam=s.lam
        for k in range(s.K,0,-1):                       # integrand lam^(1-k) G_k(z)/z^(2k)
            t=acb(0); g=s.G[k-1]; 
            for i in range(g.degree()+1):
                e=i-2*k+1
                if e: t+=arb(g[i])*z**e/e
                else: rho+=arb(g[i])*lam**(1-k)
            pr+=t*lam**(1-k)
        lz,lx=z.log(),x1.log(); pi=arb.pi()
        I0=((lz-lx)/2+s.L*(lx+1/x1)+rho*lz+pr).imag
        s.rho=rho
        return (d.log().imag-I0)/pi+s.L+rho             # Phi/pi
def B():
    return [0.91027216933946508,0.10132344774462013,-0.011363736889742824,0.00018335198935845,-0.000376532827,-0.0000184968,-0.0000181039]
if __name__=="__main__":
    t0=time.time(); K=int(sys.argv[1]) if len(sys.argv)>1 else 40; tab=slow(K); print("table",round(time.time()-t0,1),"s; residues of ln z:",[str(g[2*k+1]) if g.degree()>=2*k+1 else "0" for k,g in enumerate(tab[1])][:7])
    Z={}
    for l in open("/tmp/claude-501/n3/ef_z.txt"): p=l.split(); Z.setdefault(int(p[0]),p[2])
    for j in (24,64,216):
        t=time.time(); s=Sol(Z[j],K=K,tab=tab); v=s.phase(); n=round(float(v)); print("j",j,"Phi/pi",v.mid().str(20,radius=False),"off a whole number by",(v.mid()-n).str(5,radius=False),"last term",f"{s.last:.1e}",round(time.time()-t,1),"s",flush=True)
