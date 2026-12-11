import sys, time
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
prec=int(sys.argv[1]); flint.ctx.prec=prec; N=int(sys.argv[3])
D=acb(arb(sys.argv[2])); zc=2*D/(D-2)
P,X,xm=SP.make_problem(D,prec,N,float(sys.argv[4]),1.0,prec*0.30103,1,zc)
SP.MAXSTEPS=int(sys.argv[5])
for zz,al in ((zc,acb(2)),(acb(2.0),acb(2)),(acb(3.2),acb(2)),(acb(3.2),acb(1.98))):
    t=time.time()
    try:
        S,dS=P.out(zz,al)
        print('z',zz.real.str(4),'alpha',al.real.str(4),'S(xm)',S.real.str(10),S.imag.str(4),'%.1fs'%(time.time()-t),flush=True)
    except RuntimeError as e:
        print('z',zz.real.str(4),'alpha',al.real.str(4),'ERR',e,'%.1fs'%(time.time()-t),flush=True)
