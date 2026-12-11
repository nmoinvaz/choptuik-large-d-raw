import sys, math, time
sys.path.insert(0, '/home/sprite/wac22/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_circle as C
flint.ctx.prec = 130
prec = 130
th = float(sys.argv[1])
D = acb(0, arb(th)).exp()*10
P = C.ProbC(D, '15.7', '3.16', 28); P.nl = 0
tol = arb(2)**(-110)
zc = 2*D/(D-2)
A0 = P.A_guess(zc, acb(2)); hh = arb(2)**(-65)
So, _ = P.out(zc, acb(2))
for _ in range(30):
    Si, _ = P.inn(A0, acb(2)); Sj, _ = P.inn(A0 + hh, acb(2))
    dA = -(So - Si)/(-(Sj - Si)/hh); A0 = B.mid(A0 + dA)
    if abs(dA) < arb(2)**(-65): break
t = time.time()
ap, Ap = C.alpha_of_z_c(P, zc, A0, acb(2), tol)
print('planted', abs(ap-2).str(3, radius=False), '%.1fs' % (time.time()-t), flush=True)
# walk z: step ln z by 0.15 from zc and print alpha, A
A, al = Ap, ap
lz = acb(zc).log()
for k in range(1, 12):
    z = (lz + arb('0.15')*k).exp()
    t = time.time()
    try:
        al, A = C.alpha_of_z_c(P, z, A, al, tol)
    except Exception as e:
        print('exception', type(e).__name__, e); break
    print('k', k, 'z', z.real.str(5, radius=False), z.imag.str(5, radius=False), 'alpha', al.real.str(15, radius=False), al.imag.str(6, radius=False), 'A', A.real.str(5, radius=False), A.imag.str(5, radius=False), '%.1fs' % (time.time()-t), flush=True)
