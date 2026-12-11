"""Sign of Delta at real lam = lambda_3 -+ 1e-6 by delta_acb (python-flint acb, 128 bits, its own recurrence and piece cutting), tables of eig2."""
import sys, json
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import ks_det as K
from flint import arb
for D in sys.argv[1:]:
    T = K.load('/home/sprite/outac23c/eig2/p2_D%s.json' % D)
    l3 = [json.loads(l) for l in open('/home/sprite/outac23c/eig2/eig_runs.jsonl') if '"nodes"' in l and json.loads(l)['D'] == D][0]['real_zeros'][0]
    out = []
    for lam in (l3 - 1e-6, l3 + 1e-6, 0.0):
        M, L = K.delta_acb(T, complex(lam, 0), prec=128)
        v = (M*L.exp())
        out.append((lam, v.real.mid().str(6, radius=False)))
    print('D %s lambda_3 (double path, bisected) %.12f ; Delta_acb(real part) at lambda_3 - 1e-6: %s ; at lambda_3 + 1e-6: %s ; at 0: %s' % (D, l3, out[0][1], out[1][1], out[2][1]), flush=True)
