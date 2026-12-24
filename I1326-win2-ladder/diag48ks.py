"""max |F| of the horizon block at the resampled state for several ks and meta changes: STATE R.json M1"""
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
print("meta", {k: v for k, v in meta.items() if k not in ("D_str", "source", "segs", "nodes") and not isinstance(v, (list, dict))})
y = resample_s(z8, int(meta["M"]), M, K)
z = [C(np.array(q)) for q in y[:4]]
z, q = with_tail(z, M, 5, 23, None, quot)
for ks in (400, 600, 900):
    c = setup(dict(meta, M=M), "74", 5, ks, 1, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > 5})
    v = np.asarray(c.F(z)[0])
    h = v[3 * M * K:3 * M * (K + 1)]
    th = np.pi * np.arange(M) / M
    amp = {n: abs(2 / M * complex(h[M:2 * M] @ np.cos(n * th), h[M:2 * M] @ np.sin(n * th))) for n in range(1, M, 2)}
    top = sorted(amp, key=amp.get, reverse=True)[:6]
    print(f"M {M} ks {ks}: horizon |F| p {np.abs(h[:M]).max():.1e} m {np.abs(h[M:2*M]).max():.1e} c {np.abs(h[2*M:]).max():.1e}; m's largest harmonics "
          + " ".join(f"h{n} {amp[n]:.1e}" for n in top), flush=True)
