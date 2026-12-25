"""How far a polynomial predictor lands from a known state, in the variable s(D), with the fields times D^p. float64."""
import struct, sys, numpy as np
H='/home/nathan/Source/out-rtC/'; O='/home/nathan/Source/out-1328d/st/'
def rd(p):
    L=open(p).read().split('\n'); D=sum(map(float,L[1].split()[1:])); M=int(L[2].split()[1])
    i=next(k for k,l in enumerate(L) if l.startswith('n '))
    return D, np.array([struct.unpack('>d',bytes.fromhex(l.split()[0]))[0] for l in L[i+1:] if l.strip()])
S=dict(d4=rd(O+'g4.rts'),d6=rd(O+'g6.rts'),d10=rd(O+'g10.rts'),d20=rd(O+'g20.rts'),d30=rd(O+'d30_q.rts'),d40=rd(O+'d40_dd.rts'),d100=rd(H+'hs/d100n_M32.rts'))
def pred(names,to,s,p,q):
    D,x=S[to]; xs=[s(S[n][0]) for n in names]; t=s(D)
    n=len(x); e=np.full(n,p); e[-1]=q
    v=0
    for i,a in enumerate(names):
        w=np.prod([(t-xs[j])/(xs[i]-xs[j]) for j in range(len(xs)) if j!=i]); v=v+w*S[a][1]*S[a][0]**e
    return np.abs(v*D**-e-x)
for names,to in ((['d10','d20'],'d30'),(['d6','d10','d20'],'d30'),(['d4','d6','d10','d20'],'d30'),(['d20','d30'],'d40'),(['d10','d20','d30'],'d40'),(['d6','d10','d20','d30'],'d40'),(['d30','d40'],'d100'),(['d20','d30','d40'],'d100'),(['d10','d20','d30','d40'],'d100'),(['d6','d10','d20','d30','d40'],'d100')):
    r=[]
    for nm,s in (('D',lambda d:d),('1/D',lambda d:1/d),('1/(D-1)',lambda d:1/(d-1)),('1/(D-2)',lambda d:1/(d-2))):
        for p in (0,.5,1):
            e=pred(names,to,s,p,0); r.append((e[:-1].max(),nm,p,e[-1]))
    print(names,to,' '.join('%s^%g:%.1e/%.0e'%(b,c,a,d) for a,b,c,d in r))
