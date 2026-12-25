"""How far the predictor lands from a known state of the walk: the variable, the fields' power of D, and the number of states."""
import struct, itertools, numpy as np
def rd(p):
    L=open(p).read().split('\n'); D=sum(map(float,L[1].split()[1:]))
    i=next(k for k,l in enumerate(L) if l.startswith('n '))
    return D, np.array([struct.unpack('>d',bytes.fromhex(l.split()[0]))[0] for l in L[i+1:] if l.strip()])
F=['walk/low/D%s.rts'%d for d in ('10.5','11','11.75','12.5','13.25','14') if __import__('os').path.exists('walk/low/D%s.rts'%d)]+['st/own_%s_qd.rts'%d for d in ('15.5','17.629495','18.437126','20.043653','21.912601','23.82972','25.82972','28.059543','30.464812','33.088922')]
S=[rd(p) for p in F]
def pred(k,o,s,p,to=None):
    D,x=S[k] if to is None else (to,None); T=S[k-o:k]; xs=[s(a[0]) for a in T]; t=s(D); v=0
    e=np.full(len(T[0][1]),float(p)); e[-1]=0
    for i,(d,y) in enumerate(T):
        v=v+np.prod([(t-b)/(xs[i]-b) for j,b in enumerate(xs) if j!=i])*y*d**e
    return np.abs(v*D**-e-x)
V=dict(D=lambda d:d,logD=np.log,**{f'1/(D-{c})':(lambda d,c=c:1/(d-c)) for c in (0,1,2,3)},**{'D^-.5':lambda d:d**-.5})
for k in range(len(F)-3,len(F)):
    print('to D',S[k][0])
    for o in range(5,k+1):
        r=[]
        for n,s in V.items():
            for p in (0,.5,1):
                e=pred(k,o,s,p); r.append((e[:-1].max(),e[-1],n,p))
        r.sort(); print('  from',o,' '.join('%s^%g %.1e/%.0e'%(b,c,a,d) for a,d,b,c in r[:4]),'| 1/D %.1e'%[a for a,d,b,c in r if b=='1/(D-0)' and c==0][0])
