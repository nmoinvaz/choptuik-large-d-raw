import sys, time; sys.path.insert(0,'.')
import numpy as np, low_symbol as ls
D=sys.argv[1]; r=float(sys.argv[2]); q=int(sys.argv[3]); nu=int(sys.argv[4])
f='/home/nathan/Source/out-89low/states/u_13_90_%s.npz'%D
Y,Z,w,e,s = ls.load_u(f, r)
b = ls.Basis(e, w, Y.shape[0], s.L, r=r)
Yn,(E,c,Zn,P)=ls.phi(b,Y)
t=time.time()
F=ls.Far(b,Y,Zn,E,c,P); h=F.unit(q,nu); out=[]
for m in range(4):
    h=F.K(h); out.append(ls.wnorm(h,1.0)); 
print('exact m=1..4', np.round(out,4), 'rate', [round(o**(1/(i+1)),4) for i,o in enumerate(out)], round(time.time()-t,1),'s')
ba = ls.Basis(e, w, Y.shape[0], s.L, r=r, ab=True)
Fa=ls.Far(ba,Y,Zn,E,c,P); h=Fa.unit(q,nu); out=[]
for m in range(4):
    h=Fa.K(h); out.append(ls.wnorm(h,1.0))
print('abs   m=1..4', np.round(out,4), 'rate', [round(o**(1/(i+1)),4) for i,o in enumerate(out)])
print('op_u', ls.op_u(b,Y,Zn,E,c,P,r,q))
