"""Explore route3_bound.families for every perturbation: the factored denominator, numerator size and degrees."""
import sys, time, pickle
sys.path.insert(0, '/Users/nathan/Source/choptuik-1135/solver/proof')
import sympy as sp
import route3_bound as RB
s, u = RB.s_, RB.u_
out = {}
for pk in ('m', '0', 'p'):
    t = time.time()
    F = RB.families(pk)
    print(pk, 'families in %.1f s' % (time.time() - t), flush=True)
    for lam, (n, d, deg) in F.items():
        ne = sp.expand(n)
        P = sp.Poly(ne, s, u, RB.R.w, sp.I) if ne.free_symbols else None
        print(' lam', lam, 'deg', deg, 'num terms', len(sp.Add.make_args(ne)),
              'num degree (s,u,w)', sp.Poly(ne, s, u, RB.R.w).total_degree() if P else '-',
              'max deg s', sp.degree(ne, s), 'u', sp.degree(ne, u))
        print('   den', d)
        out[(pk, str(lam))] = (str(ne), str(d), deg)
pickle.dump(out, open('fams.pkl', 'wb'))
