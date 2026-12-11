import sys, math
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
flint.ctx.prec = 130
D = int(sys.argv[1]); X = sys.argv[2]; xm = math.sqrt(D)
P = B.Prob(str(D), X, '%.4f' % xm, 28)
Dv = arb(D); zc = 2*Dv/(Dv-2)
al = arb('2.001'); A = P.A_guess(zc, al)
print('A guess', A.str(10, radius=False))
for dA in (0, '1e-3', '1e-2', '1e-1', '-1e-1'):
    Si, dSi = P.inn(A + arb(dA), al)
    print('dA', dA, 'inn S', Si.str(15, radius=False), 'dS', dSi.str(15, radius=False))
for da in ('0', '1e-3', '-1e-3'):
    Si, dSi = P.inn(A, al + arb(da)); So, dSo = P.out(zc, al + arb(da))
    print('dal', da, 'inn S', Si.str(15, radius=False), 'out S', So.str(15, radius=False), dSi.str(8, radius=False), dSo.str(8, radius=False))
