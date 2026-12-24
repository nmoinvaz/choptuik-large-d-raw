"""max |F| per block and field of a state at its own M and resampled to M1, with the tail of R.json: STATE R.json M1"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from form_s import resample_s
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
quot, M1, K = json.load(open(sys.argv[2]))["quotients"], int(sys.argv[3]), len(meta["nodes"])
for M in (int(meta["M"]), M1):
    y = z8 if M == int(meta["M"]) else resample_s(z8, int(meta["M"]), M, K)
    m = dict(meta, M=M)
    z = [C(np.array(q)) for q in y[:4]]
    z, q = with_tail(z, M, 5, 23, None, quot)
    for tied in (True, False):
        c = setup(m, "74", 5, 400, 1, z[0])
        if tied:
            c.tie_tail({n: v for n, v in q.items() if n > 5})
        v = np.asarray(c.F(z)[0])
        rows = [" ".join(f"{np.abs(v[3 * M * b + M * i:3 * M * b + M * (i + 1)]).max():.1e}" for i in range(3)) for b in range(K + 1)]
        print(f"M {M}, tail {'tied' if tied else 'not tied'}: meta kc {m.get('kc')} ks {m.get('ks')}; |F| p m c by block (center .. horizon): "
              + " | ".join(rows) + f"; phase {abs(v[-1]):.1e}", flush=True)
