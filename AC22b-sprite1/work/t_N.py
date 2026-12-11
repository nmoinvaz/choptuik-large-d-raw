import sys,time
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
prec=int(sys.argv[1]); flint.ctx.prec=prec
Dv=sys.argv[2]
D=acb(arb(Dv)); zc=2*D/(D-2)
ex=lambda x: 4/(D-2+x*x)
for N in [int(t) for t in sys.argv[3].split(',')]:
    P,X,xm=SP.make_problem(D,prec,N,0.5,1.0,prec*0.30103,1,zc)
    t=time.time(); So,dSo=P.out(zc,acb(2)); t1=time.time()-t
    t=time.time(); Si,dSi=P.inn(P.A_guess(zc,acb(2)),acb(2)); t2=time.time()-t
    err=abs(So-ex(acb(P.xm)))
    print('N',N,'out %.2fs inn %.2fs'%(t1,t2),'out error at xm',err.str(3), 'xm',P.xm.str(6))
