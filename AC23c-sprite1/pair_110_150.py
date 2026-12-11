"""The literal 110/150-bit agreement (X 13 and 14, as ks_continue.py) at D where the stored row used a higher pair:
solve (A, ln z) at fixed D at both, from the stored row's values; compare each with the stored z (higher pair)."""
import sys, json
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import ks_arc as K
K.COMPAT = True
rows = {json.loads(l)['D']: json.loads(l) for l in open('/home/sprite/outac23c/atD_p2.jsonl')}
for D in sys.argv[1:]:
    r = rows[D]
    res = {}
    for p in (110, 150):
        flint.ctx.prec = 200
        a, u, ok, resid = K.solve_Au(p, D, arb(r['A_full']), arb(r['u']))
        flint.ctx.prec = 300
        res[p] = (u.exp(), ok, resid)
    flint.ctx.prec = 300
    zs = arb(r['z'])
    d = abs(res[110][0] - res[150][0])/res[150][0]
    print('D %s stored z (%d/%d bits) %s | z110 %s (newton ok %s) z150 %s (ok %s) | |z110-z150|/z150 = %s ; |z110-z_stored|/z = %s ; |z150-z_stored|/z = %s' % (
        D, r['precs'][0], r['precs'][1], r['z'][:22], res[110][0].str(14, radius=False), res[110][1], res[150][0].str(14, radius=False), res[150][1],
        d.str(3, radius=False), (abs(res[110][0] - zs)/zs).str(3, radius=False), (abs(res[150][0] - zs)/zs).str(3, radius=False)), flush=True)
