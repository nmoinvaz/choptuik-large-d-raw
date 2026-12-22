import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1206r/hp")
import numpy as np
import formula_cut_i1206r as X
import formula_cut_lowD as L
import formula_cut_refit as R
from flint import ctx
rows = X.build(L.raw_dir()); dref,E = L.ladder()
for ns,K in ((-8.0,64),(-14.0,72)):
    for bits in (1024, 2048):
        c = X.Cell2(rows, ns, K, bits); s=c.stats(dref,E)
        print(ns,K,bits,"z ho3 %.4g new12 %.4g max_r %.4g"%(s['z_ho3'],s['z_new12'],s['max_r']),flush=True)
    # direct held-out fit leaving out new12 only
    ctx.prec=1024
    T = R.basis(rows, ns, K, 1024)
    use=[i for i,r in enumerate(rows) if r.role!="new12"]
    st = R.System(rows,T,use,K,1024); ct=st.solve()
    ix=[i for i,r in enumerate(rows) if r.role=="new12"]
    z = st.resid(ct,ix)/np.sqrt(1+st.pred_var(ix))
    print("  direct new12 z max %.4g"%np.abs(z).max(), "z:", np.round(z,2))
