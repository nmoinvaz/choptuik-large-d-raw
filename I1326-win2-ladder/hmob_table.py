"""horizon block max |F| at the M 32 state resampled to M 48, by map parameter hmob and ks, with the M 32 control: STATE R.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from form_s import resample_s
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
quot, K = json.load(open(sys.argv[2]))["quotients"], len(meta["nodes"])
for M in (48, 32):
    y = z8 if M == 32 else resample_s(z8, 32, M, K)
    z = [C(np.array(q)) for q in y[:4]]
    z, q = with_tail(z, M, 5, 23, None, quot)
    for mob in (0.0, 4.0, 8.0, 16.0):
        line = []
        for ks in (400, 600):
            c = setup(dict(meta, M=M, hmob=mob), "74", 5, ks, 1, z[0])
            c.tie_tail({n: v for n, v in q.items() if n > 5})
            v = np.asarray(c.F(z)[0])[3 * M * K:3 * M * (K + 1)]
            line.append(f"ks {ks}: {np.abs(v).max():.1e}")
        print(f"M {M} hmob {mob:g}: horizon max |F| " + ", ".join(line), flush=True)
