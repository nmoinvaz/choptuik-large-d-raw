# Reproduce ks_continue.py's step 9.75 -> 10 from the stored 9.5, 9.75 rows (same predictor, same call).
import sys, time, traceback
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
_orig = B.solve2
def solve2_dbg(f, u, v, h, itmax=30, tol=None):
    prev = arb(1)
    for it in range(itmax):
        f1, f2 = f(u, v)
        a1, a2 = f(u + h, v)
        b1, b2 = f(u, v + h)
        J11, J21 = (a1 - f1)/h, (a2 - f2)/h
        J12, J22 = (b1 - f1)/h, (b2 - f2)/h
        det = J11*J22 - J12*J21
        print('it', it, 'z', v.str(8, radius=False), 'A', u.str(10, radius=False), 'det J =', det.str(5, radius=False), flush=True)
        du = -(J22*f1 - J12*f2)/det
        dv = -(-J21*f1 + J11*f2)/det
        u, v = B.mid(u + du), B.mid(v + dv)
        nrm = abs(du) + abs(dv)
        if nrm < tol:
            break
        if it > 2 and nrm < arb(2)**(-flint.ctx.prec//2) and nrm > prev*arb('0.25'):
            break
        prev = nrm
    return u, v, it
B.solve2 = solve2_dbg
Dtarget = sys.argv[1]
rows = {'9.5': ('2448.230829186842205197597', '1.99995235707119'), '9.75': ('11095.33334988570852747129', '1.99999738087806')}
flint.ctx.prec = 110
(Da, za, Aa), (Db, zb, Ab) = [(float(k), arb(v[0]).log(), arb(v[1])) for k, v in rows.items()]
D = float(Dtarget)
w = arb(D - Db)/arb(Db - Da)
lz, Ag = zb + (zb - za)*w, Ab + (Ab - Aa)*w
zg = lz.exp()
print('predicted z', zg.str(10, radius=False), 'A', Ag.str(15, radius=False), flush=True)
prec, X = 110, '13'
flint.ctx.prec = prec
tol = arb(2)**(-prec + 20)
P = B.Prob(Dtarget, X, '2', 26)
_F = P.F
calls = []
def F(z, A, alpha):
    calls.append((z.str(12, radius=False), A.str(12, radius=False)))
    return _F(z, A, alpha)
P.F = F
t = time.time()
try:
    z, A = B.z_of_alpha(P, arb(2), arb(str(Ag.mid().str(30, radius=False))), arb(str(zg.mid().str(30, radius=False))), tol)
    print('ok', z.str(20, radius=False), A.str(15, radius=False), round(time.time()-t, 1))
except Exception:
    traceback.print_exc()
    print('last F call: z = %s, A = %s (call %d)' % (calls[-1][0], calls[-1][1], len(calls)))
    print('previous calls (z, A):', calls[-4:-1])
