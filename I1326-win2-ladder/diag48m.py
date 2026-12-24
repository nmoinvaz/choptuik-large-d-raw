"""horizon block max |F| at the state resampled to M1, by map parameter hmob and ks: STATE R.json M1"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from form_s import resample_s
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
quot, M, K = json.load(open(sys.argv[2]))["quotients"], int(sys.argv[3]), len(meta["nodes"])
for M_, mob in ((M, 4.0), (M, 16.0), (M, 32.0), (M, 0.0), (40, 8.0), (40, 16.0)):
    y = resample_s(z8, int(meta["M"]), M_, K)
    z = [C(np.array(q)) for q in y[:4]]
    z, q = with_tail(z, M_, 5, 23, None, quot)
    for ks in (400, 600):
        c = setup(dict(meta, M=M_, hmob=mob), "74", 5, ks, 1, z[0])
        c.tie_tail({n: v for n, v in q.items() if n > 5})
        v = np.asarray(c.F(z)[0])[3 * M_ * K:3 * M_ * (K + 1)]
        print(f"M {M_} hmob {mob:g} ks {ks}: horizon max |F| {np.abs(v).max():.1e}", flush=True)
