import sys, math, signal
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130
th = float(sys.argv[1]); X = sys.argv[2]; xm = sys.argv[3]
D = acb(0, arb(th)).exp()*10
P = C.ProbC(D, X, xm, 28); P.nl = 0
zc = 2*D/(D-2); al = acb('2.001'); A = P.A_guess(zc, al)
print('D', D.real.str(6, radius=False), D.imag.str(6, radius=False), 'zc', zc.real.str(6, radius=False), zc.imag.str(6, radius=False), 'A guess', A.real.str(6, radius=False), A.imag.str(6, radius=False))
def h(*a): raise TimeoutError
signal.signal(signal.SIGALRM, h)
hh = arb(2)**(-flint.ctx.prec//2)
u, v = A, al
for it in range(8):
    signal.alarm(20)
    try:
        f1, f2 = P.F(zc, u, v)
        a1, a2 = P.F(zc, u + hh, v); b1, b2 = P.F(zc, u, v + hh)
    except Exception as e:
        print('exception', type(e).__name__); break
    signal.alarm(0)
    J11, J21 = (a1 - f1)/hh, (a2 - f2)/hh; J12, J22 = (b1 - f1)/hh, (b2 - f2)/hh
    det = J11*J22 - J12*J21
    du = -(J22*f1 - J12*f2)/det; dv = -(-J21*f1 + J11*f2)/det
    print(it, '|F|', (abs(f1)+abs(f2)).str(4, radius=False), '|du|', abs(du).str(4, radius=False), '|dv|', abs(dv).str(4, radius=False), 'A', u.real.str(6, radius=False), u.imag.str(6, radius=False), 'al', v.real.str(8, radius=False), v.imag.str(4, radius=False), flush=True)
    u, v = (u + du).mid(), (v + dv).mid()
