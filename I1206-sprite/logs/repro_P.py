import sys, os, json, time
sys.path.insert(0, os.path.expanduser('~/w1206b/hp'))
import formula_cut_refit as R
from flint import arb, ctx
t=time.time()
R.set_roles = lambda rows: None
rows = R.load_rows('ba27c49e1', os.path.expanduser('~/raw1206b/I1206-dh610/step1/tilted_points_a7.csv'))
for r in rows: r.role='fit'
print(len(rows), time.time()-t, flush=True)
T = R.basis(rows, -18.2, 56, 256); print('basis', time.time()-t, flush=True)
st = R.System(rows, T, range(len(rows)), 56, 256); print('N', time.time()-t, flush=True)
c = st.solve(); print('solve', time.time()-t, st.certified, flush=True)
J = json.load(open(os.path.expanduser('~/w1206b/hp/data/formula_cut_refit_ns-18.2_K56_allrows.json')))
ctx.prec=256
cs=[x.mid().str(50, radius=False) for x in c]
print('identical strings', sum(a==b for a,b in zip(cs,J['c'])), 'of', len(cs))
print('max |dc|', max(abs(float(c[i]-arb(J['c'][i]))) for i in range(57)))
print('Dinf', st.delta_inf(c).mid().str(25,radius=False), J['Delta_inf'])
