# Reproduce ks_continue.py's step 9.75 -> 10 from the stored 9.5, 9.75 rows (same predictor, same call).
import sys, time, traceback
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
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
