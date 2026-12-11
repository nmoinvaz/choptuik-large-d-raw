import sys, math, signal
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
flint.ctx.prec = 130
D = int(sys.argv[1]); c = float(sys.argv[2]); Xc = float(sys.argv[3])
xm = c*math.sqrt(D)
P = B.Prob(str(D), '%.2f' % Xc, '%.4f' % xm, 28)
Dv = arb(D); zc = 2*Dv/(Dv-2)
al = arb(2)
So, dSo = P.out(zc, al)
print('out(zc, alpha=2): S %s dS %s' % (So.str(12, radius=False), dSo.str(10, radius=False)))
def h(*a): raise TimeoutError
signal.signal(signal.SIGALRM, h)
for A in sys.argv[4:]:
    signal.alarm(8)
    try:
        Si, dSi = P.inn(arb(A), al)
        print('A', A, 'inn S', Si.str(10, radius=False), 'dS', dSi.str(10, radius=False), ' F', (So-Si).str(4, radius=False), (dSo-dSi).str(4, radius=False), flush=True)
    except TimeoutError:
        print('A', A, 'TIMEOUT (blow-up?)', flush=True)
    signal.alarm(0)
