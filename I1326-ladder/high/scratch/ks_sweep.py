"""ks_sweep.py STATE...: change of the residual between two horizon lengths, and that change times the state's gain (after t5's sweep.py)"""
import json, sys
import mpmath as mp, numpy as np
mp.mp.dps = 60
from ladder_reduce import C, load_o, setup
from multidouble import qd_axpy
for f in sys.argv[1:]:
    z8, meta = load_o(f)
    z = [C(np.array(q)) for q in z8[:4]]
    r = json.loads(open(f + ".jsonl").read().splitlines()[-1])
    F = lambda ks: [np.asarray(q) for q in setup(meta, meta["D_str"], r["kf"], ks, 4, z[0]).F(z)]
    got = {ks: F(ks) for ks in (300, 500, r["ks"], r["ks"] + 200)}
    for a, b in ((300, 500), (r["ks"], r["ks"] + 200)):
        d = np.abs(np.asarray(qd_axpy(-1.0, *[C(q) for q in got[a]], *[C(q) for q in got[b]])[0])).max()
        print(f"{f.split('out-1326hi/')[-1]:24s} D {meta['D_str']:6s} kf {r['kf']} ks {a} against {b}: residual {d:.1e}, times gain {r['gain']:.0e} = {d * r['gain']:.1e}", flush=True)
