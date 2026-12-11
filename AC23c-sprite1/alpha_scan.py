"""alpha(z) at fixed D by Newton in (A, alpha) (sp_bvp2.alpha_of_z), continued in u = ln z from the explicit profile's z (alpha = 2).
A sign change of alpha - 2 is a crossing of the level alpha = 2.   python3 alpha_scan.py D u1 u2 du OUT.jsonl"""
import sys, json, math, time
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
D, u1, u2, du, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
Dv = arb(D)
import os
def bits(u):
    if os.environ.get('BITS'): return int(os.environ['BITS'])
    return 110 if u < 14 else 150 if u < 22 else 220 if u < 32 else 300
A = None; al = arb(2)
u = u1
while u <= u2 + 1e-9:
    p = bits(u); flint.ctx.prec = p
    X = str(int(math.ceil(math.sqrt(2*p*math.log(2) + 4) + 0.5)))
    P = B.Prob(D, X, '2', 26)
    tol = arb(2)**(-p + 20)
    z = arb(u).exp()
    if A is None:   # the profile through the singular point: A from the outer profile's guess
        A = P.A_guess(z, arb(2)) if hasattr(P, 'A_guess') else arb(2)
    t = time.time()
    try:
        a_, A_ = B.alpha_of_z(P, z, A, al, tol)
    except Exception as e:
        print('u', u, 'failed', repr(e)[:80], flush=True); u += du; continue
    A, al = A_, a_
    flint.ctx.prec = 300
    rec = dict(D=D, u=u, bits=p, alpha_minus_2=(al - 2).str(8, radius=False), A_minus_2=(A - 2).str(8, radius=False), secs=round(time.time() - t, 1))
    print(json.dumps(rec), flush=True)
    open(out, 'a').write(json.dumps(rec) + '\n')
    u = round(u + du, 6)
