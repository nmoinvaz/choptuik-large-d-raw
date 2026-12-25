"""the shooting matrix of one harmonic of omega_4 on a flat background, exactly: smallest singular value and its vector"""
import sys, mpmath as mp, numpy as np
mp.mp.dps=80
def centre(D,L,x,K=400):
    s={-1:mp.mpf(0)}; d={0:mp.mpf(1)}; S=mp.mpc(0); T=mp.mpc(1); xp=mp.mpf(1)
    for n in range(1,K):
        xp*=x
        if n%2:
            s[n]=((n-2+L)*s.get(n-2,0)+L*d[n-1])/(n+D-2); S+=s[n]*xp
        else:
            d[n]=(L+n-1)*s[n-1]/n; T+=d[n]*xp
    return [S,T]
def cone(D,L,x,K=400):
    y=1-x; a=[mp.mpc(1)]; b=[(D-2)/L-1]; g=(a[0]-b[0])/2
    for j in range(1,K):
        A=lambda i:a[i] if i>=0 else 0
        c=(L+j-1)*a[j-1]/j
        r=-3*(j-1)*a[j-1]+(j-2)*A(j-2)+L*(-2*a[j-1]+A(j-2))-L*b[j-1]-L*c
        q=-2*j-2*L+D-2
        # -(2j a_j) = L a_j + L b_j - (D-2) a_j + ..., b_j = a_j - c_j
        a.append(-r/q if False else (r)/(q)); b.append(a[j]-c)
    yp=[y**j for j in range(K)]
    return [mp.fsum(u*v for u,v in zip(a,yp))/g, mp.fsum(u*v for u,v in zip(b,yp))/g]
def flow(D,L,x0,x1):
    M=mp.eye(2); x=mp.mpf(x0); x1=mp.mpf(x1)
    while x<x1:
        h=min(x1-x,min(x,1-x)/4); c0=x*(1-x*x); c1=1-3*x*x; c2=-3*x
        cols=[]
        for e in ((1,0),(0,1)):
            s=[mp.mpc(e[0])]; d=[mp.mpc(e[1])]
            for k in range(140):
                g=lambda v,i:v[i] if i>=0 else 0
                rhs=L*(x*x*s[k]+2*x*g(s,k-1)+g(s,k-2))+L*(x*d[k]+g(d,k-1))-(D-2)*s[k]
                rhs-=c1*k*s[k]+c2*(k-1)*g(s,k-1)-(k-2)*g(s,k-2)
                s.append(rhs/(c0*(k+1)))
                # d' = L s + (x+h) s'
                d.append((L*s[k]+x*(k+1)*s[k+1]+k*s[k])/(k+1))
            cols.append([mp.fsum(v*h**i for i,v in enumerate(s)),mp.fsum(v*h**i for i,v in enumerate(d))])
        T=mp.matrix(2,2)
        for j in range(2): T[0,j],T[1,j]=cols[j]
        M=T*M; x+=h
    return M
def sig(D,m,mu,nodes):
    D=mp.mpf(D); L=1+1j*mp.mpf(m)/mu; K=len(nodes); n=2*K+2
    J=mp.matrix(n,n); c=centre(D,L,mp.mpf(nodes[0]))
    for r in range(2): J[r,0]=c[r]; J[r,1+r]=-1
    for i in range(K-1):
        T=flow(D,L,nodes[i],nodes[i+1])
        for r in range(2):
            for q in range(2): J[2+2*i+r,1+2*i+q]=T[r,q]
            J[2+2*i+r,3+2*i+r]=-1
    e=cone(D,L,mp.mpf(nodes[-1]))
    for r in range(2): J[2*K+r,2*K-1+r]=-1; J[2*K+r,n-1]=e[r]
    # inverse iteration on J^H J
    v=mp.matrix([mp.mpf(1)/(i+1) for i in range(n)]); Ji=J**-1; Jh=Ji.H
    for _ in range(12):
        u=Jh*v; w=Ji*u; nn=mp.norm(w); v=w/nn
    s=1/mp.sqrt(nn); return s,[float(abs(q)) for q in v],[float(abs(q)) for q in u/mp.norm(u)]
if __name__=='__main__':
    mus={4:.168307,6:.1455,10:.1338,20:.130049,30:.129189,40:.129106,60:.12932,100:.129714,200:.13018,250:.1303,1000:.131}
    lasts=[float(v) for v in sys.argv[1].split(',')]
    # check: the flow of the centre's solution
    L=1+1j*mp.mpf(3.5)/mp.mpf(.129); a=centre(mp.mpf(30),L,mp.mpf('.3')); b=centre(mp.mpf(30),L,mp.mpf('.2')); t=flow(mp.mpf(30),L,'.2','.3')*mp.matrix(b)
    print('check flow',mp.nstr(abs(t[0]-a[0])+abs(t[1]-a[1]),3)); a=cone(mp.mpf(30),L,mp.mpf('.9')); b=cone(mp.mpf(30),L,mp.mpf('.8')); t=flow(mp.mpf(30),L,'.8','.9')*mp.matrix(b)
    print('check cone',mp.nstr(abs(t[0]-a[0])+abs(t[1]-a[1]),3))
    hs=[.5,1.5,2.5,3.5,4.5,5.5,7.5,9.5,11.5,13.5,15.5]
    print('log10 sigma_min   last  '+' '.join(f'{h:6.1f}' for h in hs))
    for l in lasts:
        nodes=[v for v in ['.1','.2','.3','.4','.5','.6','.7','.8','.9'] if float(v)<l]+[str(l)]
        for D in [int(v) for v in sys.argv[2].split(',')]:
            print(f'D {D:5d} last {l}     ',' '.join(f'{float(mp.log10(sig(D,h,mus[D],nodes)[0])):6.1f}' for h in hs),flush=True)
