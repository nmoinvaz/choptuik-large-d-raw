import sys
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
flint.ctx.prec=int(sys.argv[2])
D=acb(float(sys.argv[1])); zc=2*D/(D-2)
S0=2*zc/D
ex=lambda x: 4/(D-2+x*x)
dex=lambda x: -8*x/(D-2+x*x)**2
tol=arb(2)**(-flint.ctx.prec+8)
x1=arb('0.5')
c=B.centre(S0,acb(2),D,112)
S=sum((c[j]*x1**(2*j) for j in range(len(c))),acb(0)); dS=sum((2*j*c[j]*x1**(2*j-1) for j in range(1,len(c))),acb(0))
print('centre vs exact at 0.5:', (S-ex(acb(x1))).abs_upper().str(5), (dS-dex(acb(x1))).abs_upper().str(5))
for pts in ([acb(0.5),acb(1.0)],[acb(0.5),acb(2.0)],[acb(0.5),acb(3.0)],[acb(0.5),acb(1.1),acb(3.0,2.0),acb(6.5)],[acb(0.5),acb(1.1),acb(3.0,2.0),acb(3.0,2.0)+acb(0,0.5)]):
    S1,dS1=SP.integrate_path(pts,B.mid(S),B.mid(dS),acb(2),D,28,tol)
    xe=pts[-1]
    print(pts[-1], 'num',S1.str(12), 'exact',ex(xe).str(12), 'dS err',(dS1-dex(xe)).abs_upper().str(4))
