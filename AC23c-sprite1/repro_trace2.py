import sys, time
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
Dtarget = sys.argv[1]; z0 = sys.argv[2]; A0 = sys.argv[3]
prec = int(sys.argv[5]) if len(sys.argv) > 5 else 110
import math
X = str(int(math.ceil(math.sqrt(2*prec*math.log(2) + 4) + 0.5))) if prec != 110 else '13'
flint.ctx.prec = prec
P = B.Prob(Dtarget, X, '2', 26)
alpha = arb(2)
h = arb(2)**(-prec//2)
u, v = arb(A0), arb(z0)
f = lambda A, z: P.F(z, A, alpha)
for it in range(int(sys.argv[4]) if len(sys.argv) > 4 else 12):
    t = time.time()
    try:
        f1, f2 = f(u, v)
    except Exception as e:
        print('it', it, 'A', u.str(15, radius=False), 'z', v.str(15, radius=False), 'ERROR', repr(e)); break
    a1, a2 = f(u + h, v); b1, b2 = f(u, v + h)
    J11, J21 = (a1 - f1)/h, (a2 - f2)/h; J12, J22 = (b1 - f1)/h, (b2 - f2)/h
    det = J11*J22 - J12*J21
    du = -(J22*f1 - J12*f2)/det; dv = -(-J21*f1 + J11*f2)/det
    print('it', it, 'A', u.str(15, radius=False), 'z', v.str(15, radius=False), 'F', f1.str(5, radius=False), f2.str(5, radius=False), 'dA', du.str(5, radius=False), 'dz', dv.str(5, radius=False), round(time.time()-t,1), flush=True)
    u, v = (u + du).mid(), (v + dv).mid()
