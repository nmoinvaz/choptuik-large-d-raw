import sys; sys.path.insert(0,'.')
import mpmath as mp, time
from mylib import *
mp.mp.dps=60
r=mp.mpf("1.07940439331455691979589243735")
sols=Ps(r)
for s in sols: print("Ps cand: W,Z,S,T,q =",[mp.nstr(x,12) for x in s])
for s in sols:
    q,T=s[4],s[3]
    print(" F(q,T) at cand:",[mp.nstr(x,3) for x in Fqt(q,T,r)])
J=lin_J(Fqt,(sols[0][4],sols[0][3]),r); Jn=lin_J_num(Fqt,(sols[0][4],sols[0][3]),r)
print("analytic vs numeric J:",mp.nstr(mp.norm(J-Jn),3))
t=time.time()
m=series_qt(r,160)
print("mu,lf",mp.nstr(m['mu'],20),mp.nstr(m['lf'],20),"ratio",mp.nstr(m['lf']/m['mu'],15),"[%.1fs]"%(time.time()-t))
A=m['A']; q0,T0=m['xeq']
print("a1:",mp.nstr(A[0][1],15),mp.nstr(A[1][1],15))
for u in (mp.mpf(1),mp.mpf(3)):
    y=peval(A,u); dy=dpeval(A,u)
    F=Fqt(q0+y[0],T0+y[1],r)
    res=[F[i]-m['mu']*u*dy[i] for i in range(2)]
    print("u",u,"invariance residual",[mp.nstr(x,3) for x in res])
t=time.time()
m0=series_pt(r,160)
A0=m0['A']; T0s=m0['xeq'][1]
print("P0 curve: a1",mp.nstr(A0[0][1],15),mp.nstr(A0[1][1],15),"[%.1fs]"%(time.time()-t))
for s in (mp.mpf('0.01'),mp.mpf('0.03')):
    y=peval(A0,s); dy=dpeval(A0,s)
    F=Fpt(y[0],T0s+y[1],r)
    res=[F[i]-m0['mu']*s*dy[i] for i in range(2)]
    print("s",s,"invariance residual",[mp.nstr(x,3) for x in res])
# radii by root test on the tails
import math
for name,AA in (("slow",A),("P0",A0)):
    for j in (100,140,160):
        v=abs(AA[0][j])+abs(AA[1][j])
        print(name,"j",j,"|a_j|^(-1/j) =",mp.nstr(v**(-mp.mpf(1)/j),8))
