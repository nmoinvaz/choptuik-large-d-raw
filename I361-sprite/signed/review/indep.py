# independent majorant of note 10.14.3, written from the note's formulas and 10.10.1's recursions only; float64, no import from the repo
import json, os, sys, numpy as np
O=os.path.expanduser('~/Source/choptuik-sprite-out/choptuik-sprite3/i361j/out361j/')
d=json.load(open(O+'F17.json')); w=float(d['w']); K=99; L0=int(sys.argv[1]) if len(sys.argv)>1 else 40
drop='drop' in sys.argv
al=lambda nu,l:(l+.5+.5j*nu*w)*(l+1+.5j*nu*w)/(l+1)          # a^nu_l
c=lambda nu,j:(2*j+2+1j*nu*w)/(4*(j+1))
N=L0+2; cx=lambda v:complex(float(v[0]),float(v[1]))
tab={int(m):np.array([cx(v) for v in d['x'][m][:N]]) for m in d['x']}
# 1. the true tables solve x_{l+1} = a x_l - b_l with b from g and s built from x (Lemma P), exact signs
def cv(a,b): return np.convolve(a,b)[:N]
def build(x,upto,s_abs):
    e,g,s={},{},{}
    for m in range(1,upto,2): pass
    return e,g,s
def lapse(x,k,e,g):
    acc=np.zeros(N,x[1].dtype)
    for k1 in range(1,k,2): acc[1:]+=cv(x[k1],x[k-k1])[:-1]/4
    e[k]=acc; nest=sum((cv(g[k1],e[k-k1]) for k1 in range(2,k-1,2)),np.zeros(N,x[1].dtype))
    g[k]=np.concatenate([[0],(e[k]+nest)[1:]/(2*np.arange(1,N))])
l=np.arange(N)
x=dict(tab); e,g,s={},{},{}; s[1]=(2*l+1+1j*w)*x[1]; print('order: worst relative defect of Lemma P on the dumped tables, l < 30')
for nu in range(3,18,2):
    lapse(x,nu-1,e,g)
    Ss=sum((cv(g[k],s[nu-k]) for k in range(2,nu,2)),np.zeros(N,complex)); Sd=sum((cv(g[k],x[nu-k]) for k in range(2,nu,2)),np.zeros(N,complex))
    df=[]
    for sgn_d in (1,-1):
        b=c(nu,l[:-1])*Ss[:-1]+sgn_d*Sd[1:]; r=x[nu][1:]-(al(nu,l[:-1])*x[nu][:-1]-b); df.append(np.max(np.abs(r[:30])/np.abs(b[:30])))
    s[nu]=(2*l+1+1j*nu*w)*x[nu]-Ss
    print(nu,'%.1e (Sd sign flipped: %.1e)'%tuple(df))
# 2. the majorant from x_1 alone
t=np.concatenate([[1],np.cumprod([abs(al(1,j)) for j in range(N-1)])])
X={1:t.copy()}; e,g,S={},{},{1:abs(2*l+1+1j*w)*t}; r=[]
for nu in range(3,K+1,2):
    lapse(X,nu-1,e,g); ks=[k for k in range(2,nu,2) if not(drop and k==2 and nu>3)]
    Ss=sum(cv(g[k],S[nu-k]) for k in ks); Sd=sum(cv(g[k],X[nu-k]) for k in ks)
    B=np.abs(c(nu,l[:-1]))*Ss[:-1]+Sd[1:]; ab=np.abs(al(nu,l[:-1]))
    def solve(Xb):
        v=np.zeros(N); v[L0]=Xb*t[L0]
        for j in range(L0-1,-1,-1): v[j]=(v[j+1]+B[j])/ab[j]
        v[L0+1]=Xb*t[L0+1]; return v
    # X = p + Xb h: smallest Xb with max_{l<L0} X/t <= Xb
    p=solve(0.); h=solve(1.)-p; Xb=np.max((p[:L0]/t[:L0])/(1-h[:L0]/t[:L0])); X[nu]=solve(Xb)
    S[nu]=abs(2*l+1+1j*nu*w)*X[nu]+Ss; r.append((nu,X[nu][0]))
v=dict(r); print('L0',L0,'ratio to the table nu 3..17:',' '.join('%.3f'%(v[n]/abs(tab[n][0])) for n in range(3,18,2)))
print('above the table at every l <= 20:',all(np.all(X[n][:21]>=np.abs(tab[n][:21])*(1-1e-12)) for n in range(3,18,2)))
q=[v[n]/v[n-2] for n in range(21,K+1,2)]; print('per step nu 21..%d: max %.6f, last %.6f (note: 0.009227; allowed 0.0373)'%(K,max(q),q[-1]))
