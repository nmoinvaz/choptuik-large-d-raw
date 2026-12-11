import sys, math, time
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
prec = 130; flint.ctx.prec = prec
D = float(sys.argv[1])
digits = prec*0.30103
xm = max(2.0, float(sys.argv[2])*math.sqrt(D))
f = lambda x: x*x/2 - (D + 2 - 4.4)*math.log(x)
X = xm + 1
while f(X) - f(xm) < (digits + 6)*math.log(10):
    X += 0.25
print('X', X, 'xm', xm)
P = B.Prob(str(int(D)), '%.2f' % X, '%.4f' % xm, 28)
Dv = arb(int(D)); zc = 2*Dv/(Dv-2)
al = arb('2.001'); A = P.A_guess(zc, al)
print('A guess', A.str(10, radius=False))
t = time.time()
So, dSo = P.out(zc, al); print('out', So.str(15, radius=False), dSo.str(15, radius=False), time.time()-t)
t = time.time()
Si, dSi = P.inn(A, al); print('inn', Si.str(15, radius=False), dSi.str(15, radius=False), time.time()-t)
h = arb(2)**(-flint.ctx.prec//2)
u, v = A, al
for it in range(8):
    f1, f2 = P.F(zc, u, v)
    a1, a2 = P.F(zc, u + h, v)
    b1, b2 = P.F(zc, u, v + h)
    J11, J21 = (a1 - f1)/h, (a2 - f2)/h
    J12, J22 = (b1 - f1)/h, (b2 - f2)/h
    det = J11*J22 - J12*J21
    du = -(J22*f1 - J12*f2)/det
    dv = -(-J21*f1 + J11*f2)/det
    print(it, 'F', f1.str(5, radius=False), f2.str(5, radius=False), 'du dv', du.str(5, radius=False), dv.str(5, radius=False), 'A', u.str(8, radius=False), 'al', v.str(8, radius=False), flush=True)
    u, v = (u + du).mid(), (v + dv).mid()
