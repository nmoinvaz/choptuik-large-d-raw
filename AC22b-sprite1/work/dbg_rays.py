import sys, time, math
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
prec=int(sys.argv[1]); flint.ctx.prec=prec; N=int(sys.argv[3])
D=acb(arb(sys.argv[2])); zz=acb(float(sys.argv[4])); al=acb(float(sys.argv[5]))
P,X,xm=SP.make_problem(D,prec,N,0.5,1.0,prec*0.30103,1,2*D/(D-2))
SP.MAXSTEPS=400
S0=2*zz/D
c=B.centre(S0,al,D,int(1.3*prec*0.30103)+10)
x1=arb('0.5')
S=sum((c[j]*x1**(2*j) for j in range(len(c))),acb(0)); dS=sum((2*j*c[j]*x1**(2*j-1) for j in range(1,len(c))),acb(0))
tol=arb(2)**(-prec+8)
R=float(sys.argv[6])
for deg in range(0,181,10):
    phi=math.radians(deg)
    end=acb(R*math.cos(phi),R*math.sin(phi))
    try:
        S1,dS1=SP.integrate_path([acb(x1),end],B.mid(S),B.mid(dS),al,D,N,tol)
        print('phi %3d  |S(R e^i phi)| = %s'%(deg,abs(S1).str(5,radius=False)),flush=True)
    except RuntimeError as e:
        print('phi %3d  STOP %s'%(deg,e),flush=True)
