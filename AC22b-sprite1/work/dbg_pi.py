import sys, time, math
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
from sweep_circle import alpha_of_z_c
prec=int(sys.argv[1]); flint.ctx.prec=prec
Dv=float(sys.argv[2]); h=float(sys.argv[3]); xmfac=float(sys.argv[4])
D=acb(Dv)
zc=2*D/(D-2)
digits=prec*0.30103
P,X,xm=SP.make_problem(D,prec,28,h,xmfac,digits,1,zc)
print('X',X,'xm',xm, flush=True)
t=time.time()
So,dSo=P.out(zc,acb(2))
print('out at zc: S',So.real.str(15), So.imag.str(5),' dS',dSo.real.str(10),' %.1fs'%(time.time()-t), flush=True)
# profile along real x for reference: S(x)
t=time.time()
Si,dSi=P.inn(P.A_guess(zc,acb(2)),acb(2))
print('inn: S',Si.real.str(15),' %.1fs'%(time.time()-t), flush=True)
A0=SP.planted_A(P,D,zc,prec)
print('planted A',A0.real.str(20), A0.imag.str(5), '%.1fs'%(time.time()-t), flush=True)
tol=arb(2)**(-prec+20)
ap,Ap=alpha_of_z_c(P,zc,A0,acb(2),tol)
print('alpha',ap.real.str(30),ap.imag.str(5),'%.1fs'%(time.time()-t))
