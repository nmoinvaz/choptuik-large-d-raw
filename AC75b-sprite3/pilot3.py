# pilot of the hardest count case: l = 3 at the corners of contour 2, second resolution (K 80) against K 100 at the same xi_m
import sys, time
sys.path.insert(0,'/home/sprite/wac75b/solver/harmony/implosion')
import euler_nonradial_checks as C
from flint import arb, acb
import argparse
def ns(K,prec,xi_m,xi_c,delta,frac): return argparse.Namespace(K=K,prec=prec,xi_m=xi_m,xi_c=xi_c,delta=delta,frac=frac,S0_guess='auto')
a=ns(80,300,'0.6','0.25','0.03',0.15); b=ns(100,360,'0.6','0.25','0.03',0.12)
t=time.time(); Ma,Sa,Pa=C.polars(a,'',[3]); print('setup K80',round(time.time()-t,1))
t=time.time(); Mb,Sb,Pb=C.polars(b,'',[3]); print('setup K100',round(time.time()-t,1))
for z in ((10,10),(0.1,10),(10,0.1),(0.1,0.1),(5,10),(10,-10)):
    lam=acb(arb(z[0]),arb(z[1]))
    t=time.time(); ea=Pa[3].E(lam); ta=time.time()-t; eb=Pb[3].E(lam)
    print(z,'|E|',float(abs(ea).mid()),'rel diff K80/K100',(abs(ea-eb)/abs(ea)).str(3,radius=False),'t80',round(ta,2))
