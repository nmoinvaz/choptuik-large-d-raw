"""python3 plant.py STATE OUT [--mu=7.96e-8] [--move=1e-3]: mu moved, and each harmonic of d4(0) from 1.5 up by +- move of itself (Delta is 4 pi mu + ...)"""
from tail import *
import random
o=dict(a[2:].split('=',1) for a in sys.argv[3:]); ctx.prec=400; D,M,z=read(sys.argv[1]); random.seed(1); mv=float(o.get('move',1e-3)); d4=z[2*M:3*M]
new=list(d4); pi=arb.pi()
for h,c,s in harm(M,1):
    if h<1: continue
    for row,f in ((c,lambda x:x.cos()),(s,lambda x:x.sin())):
        a=sum((x*y for x,y in zip(row,d4)),arb(0))*random.choice((-1,1))*mv
        new=[(v+a*f(h*2*pi*j/M)).mid() for j,v in enumerate(new)]
z[2*M:3*M]=new; z[-1]=(z[-1]+float(o.get('mu',7.96e-8))).mid()
L=open(sys.argv[1]).read().split('\n'); k0=[i for i,l in enumerate(L) if l.startswith('n ')][0]+1; np=len(L[k0].split())
for i,v in enumerate(z):
    q=[]
    for _ in range(np): x=float(v); q.append(x); v=(v-arb(x)).mid()
    L[k0+i]=' '.join(struct.pack('>d',x).hex() for x in q)
open(sys.argv[2],'w').write('\n'.join(L))
