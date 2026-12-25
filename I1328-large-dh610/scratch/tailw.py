"""d4(0)'s harmonics from HL up, from "order J in u of d4 is zero", the rest of the center data held at the state's:
python3 tailw.py STATE OUT --HL=1.5 --HH=15.5 --Js=8,12,16 [--move=1e-6] [--bits=600] [--true=1]
--move adds size * (random sign) * |harmonic| to each solved harmonic first (planted: the state's own values must come back)."""
import random
from tail import *
import time
o=dict(a[2:].split('=',1) for a in sys.argv[3:]); ctx.prec=int(o.get('bits',600)); D,M,z=read(sys.argv[1]); C=Center(D,M); mu=z[-1]
H=[h for h in harm(M,1) if float(o.get('HL',1.5))<=h[0]<=float(o.get('HH',M/2-.5))]; pi=arb.pi(); d40=z[2*M:3*M]
proj=[r for h,c,s in H for r in (c,s)]; bas=[f for h,c,s in H for f in ([(h*2*pi*j/M).cos().mid() for j in range(M)],[(h*2*pi*j/M).sin().mid() for j in range(M)])]
dot=lambda a,b: sum((x*y for x,y in zip(a,b)),arb(0)).mid()
a0=[dot(p,d40) for p in proj]; rest=[(v-sum((a*b[j] for a,b in zip(a0,bas)),arb(0))).mid() for j,v in enumerate(d40)]; n=len(a0)
random.seed(1); a=[(x*(1+arb(random.choice((-1,1))*float(o.get('move',0))))).mid() for x in a0]
def d4of(a): return [(v+sum((x*b[j] for x,b in zip(a,bas)),arb(0))).mid() for j,v in enumerate(rest)]
def F(a,J):
    S=C.series(z[:M],z[M:2*M],d4of(a),mu,2*J)['d4']; f=[S[i][J] for i in range(M)]; return [dot(p,f) for p in proj]
size=lambda v: ' '.join('%.0e'%math.hypot(float(v[2*k]),float(v[2*k+1])) for k in range(n//2))
print(sys.argv[1],'harmonics',H[0][0],'to',H[-1][0]); print('start - state',size([x-y for x,y in zip(a,a0)]))
eps=arb(2)**-(ctx.prec//3)
for J in [int(x) for x in o['Js'].split(',')]:
    t0=time.time(); f=F(a,J); st=[]
    for it in range(int(o.get('iter',10))):
        A=[[None]*n for _ in range(n)]
        for j in range(n):
            b=list(a); e=eps*arb(10)**-(j//2); b[j]=(b[j]+e).mid(); g=F(b,J)
            for i in range(n): A[i][j]=((g[i]-f[i])/e).mid()
        A=arb_mat(A); sol=lambda f:[x.mid() for x in A.solve(arb_mat([[-x] for x in f])).entries()]
        nrm=lambda s: max(float(abs(x)) for x in s)
        d=sol(f); m0=nrm(d); lam=1.
        while True:
            b=[(x+lam*y).mid() for x,y in zip(a,d)]; g=F(b,J); m1=nrm(sol(g))
            if m1<=(1-lam/4)*m0 or lam<1e-3: break
            lam/=2
        a,f=b,g; st.append('%.0e'%m0+('' if lam==1 else '*%g'%lam))
        if m1<1e-40 or lam<1e-3: break
    print('J',J,'steps',' '.join(st),'-> %.0e'%m1,'%.0f s'%(time.time()-t0)); print('   minus state',size([x-y for x,y in zip(a,a0)]),flush=True)
    if lam<1e-3: break
print('values     ',size(a))
r=arb(.03)*(D-2)/arb(1.2); JJ=int(o.get('show',40)); S=C.series(z[:M],z[M:2*M],d4of(a),mu,2*JJ)['d4']
print('largest order-j coefficient x 0.03^j:',' '.join('%d:%.0e'%(q,max(abs(float((S[i][q]*r**q).mid())) for i in range(M))) for q in range(0,JJ+1,4)))
if sys.argv[2]!='-':
    L=open(sys.argv[1]).read().split('\n'); k0=[i for i,l in enumerate(L) if l.startswith('n ')][0]+1; np=len(L[k0].split())
    for j,v in enumerate(d4of(a)):
        q=[]
        for _ in range(np): x=float(v); q.append(x); v=(v-arb(x)).mid()
        L[k0+2*M+j]=' '.join(struct.pack('>d',x).hex() for x in q)
    open(sys.argv[2],'w').write('\n'.join(L))
