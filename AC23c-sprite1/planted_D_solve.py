"""Planted truth for ks_arc.solve_AD (unknowns (A, D) at fixed z = e^u): the stored rows of data/ks_continuation.csv are profiles of known D,
so solving for D at their z must return D (to the rows' agreement, 1e-22 relative at D 9.75). --mutate=geom (sp_bvp2's D for D + 1) must fail."""
import sys, csv
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
import ks_arc as K
B.MUT = '--mutate=geom' in sys.argv
rows = [r for r in csv.DictReader(open('/home/sprite/wac23c/solver/harmony/brownian/data/ks_continuation.csv')) if r['profile'] == '2' and r['D'] in ('6.0', '9.0', '9.75')]
bad = 0
for r in rows:
    flint.ctx.prec = 150
    u = arb(r['z']).log()
    Dtrue = arb(r['D'])
    A0, D0 = arb(r['A']) * arb('1.00001'), Dtrue + arb('0.01')      # perturbed start
    A, D, ok, res = K.solve_AD(110, u, A0, D0)
    flint.ctx.prec = 150
    err = abs(D - Dtrue)/Dtrue
    good = bool(ok) and err < arb('1e-20')
    bad += not good
    print('D_stored %s z %s : D solved %s  newton ok %s  |D - D_stored|/D = %s  %s' % (r['D'], r['z'][:12], D.str(22, radius=False), ok, err.str(3, radius=False), 'ok' if good else 'FAIL'))
print('mutated' if B.MUT else 'plain', 'failures', bad)
sys.exit(1 if bad else 0)
