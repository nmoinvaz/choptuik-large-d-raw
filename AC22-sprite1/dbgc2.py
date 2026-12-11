import sys, math, signal, time
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130
th = float(sys.argv[1]); X = sys.argv[2]; xm = sys.argv[3]
D = acb(0, arb(th)).exp()*10
P = C.ProbC(D, X, xm, 28); P.nl = 0
tol = arb(2)**(-110)
zc = 2*D/(D-2)
t = time.time()
Aex = 4*D/(D+2)
F = P.F(zc, Aex, acb(2))
print('F at exact (A=4D/(D+2), alpha=2):', abs(F[0]).str(4, radius=False), abs(F[1]).str(4, radius=False), '%.1fs' % (time.time()-t), flush=True)
ap, Ap = B.alpha_of_z(P, zc, Aex*acb('1.001'), acb('2.001'), tol)
print('planted alpha', ap.real.str(20, radius=False), ap.imag.str(5, radius=False), 'A', Ap.real.str(8, radius=False), Ap.imag.str(8, radius=False), '%.1fs' % (time.time()-t), flush=True)
# walk in z
A, al = Ap, ap
for lz in (0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
    z = zc*acb(lz).exp()
    t = time.time()
    al, A = B.alpha_of_z(P, z, A, al, tol)
    print('ln z/zc %.1f  alpha %s %s  A %s %s  %.1fs' % (lz, al.real.str(12, radius=False), al.imag.str(6, radius=False), A.real.str(5, radius=False), A.imag.str(5, radius=False), time.time()-t), flush=True)
