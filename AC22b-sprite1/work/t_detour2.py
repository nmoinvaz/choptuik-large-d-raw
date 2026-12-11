import sys, time
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
prec=int(sys.argv[1]); flint.ctx.prec=prec; N=int(sys.argv[3])
D=acb(arb(sys.argv[2])); zc=2*D/(D-2)
P,X,xm=SP.make_problem(D,prec,N,0.5,1.0,prec*0.30103,1,zc,adaptive=True)
P.verbose=True
zz=acb(float(sys.argv[4])); al=acb(float(sys.argv[5]))
try:
    S,dS=P.out(zz,al); print('S(xm)',S.real.str(10),S.imag.str(4))
except RuntimeError as e:
    print('ERR',e)
