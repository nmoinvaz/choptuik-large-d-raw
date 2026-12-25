"""alld.py A B...: size of A's and of B - A's harmonics by block (place, field), largest first"""
import struct, sys, numpy as np
import mpmath as mp
mp.mp.dps=50
def rd(p):
    L=open(p).read().split('\n'); g=lambda t: next(l for l in L if l.startswith(t)).split()[1:]
    i=next(k for k,l in enumerate(L) if l.startswith('n ')); M=int(g('M ')[0]); nodes=g('nodes ')
    return M,nodes,[mp.fsum(struct.unpack('>d',bytes.fromhex(v))[0] for v in l.split()) for l in L[i+1:] if l.strip()]
M,nodes,a=rd(sys.argv[1]); K=len(nodes)
names=['d2(0)','d3(0)','d4(0)']+['%s(%.3f)'%(f,float(x)) for x in nodes for f in ['w','s2','d2','s3','d3','s4','d4']]+['p2(1)','m2(1)','m3(1)','m4(1)']
def har(d,b):
    v=np.array([float(x) for x in d[b*M:(b+1)*M]]); s=max(abs(v).max(),1e-300); v=v/s
    odd = names[b][:2] in('s4','d4','m4')
    t=np.arange(M); ks=[(k+.5 if odd else k) for k in range(M//2)]
    return [2/M*s*abs((v*np.exp(-2j*np.pi*k*t/M)).sum()) for k in ks]
for p in sys.argv[2:]:
    _,_,b=rd(p); d=[x-y for x,y in zip(b,a)]
    print(p,'mu diff',mp.nstr(d[-1],3))
    r=sorted(range(len(names)),key=lambda q:-max(har(d,q)))
    for q in r[:12]: print('%-10s'%names[q],' '.join('%.0e'%v for v in har(d,q)))
