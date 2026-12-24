"""horizon-series convergence of the residual: max |F(ks) - F(ks_ref)| for the states given"""
import sys, json
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
for p in sys.argv[1:]:
    z8, meta = load_o(p)
    z = [np.ascontiguousarray(np.array(q)) for q in z8[:4]]
    F = {}
    for ks in (300, 400, 500, 600, 800):
        c = setup(dict(meta, kc=260 if meta["kc"] < 260 else meta["kc"]), meta["D_str"], 5, ks, 4, z[0])
        F[ks] = c.F(z)
    diff = lambda a, b: max(np.abs(sum(np.asarray(F[a][q]) - np.asarray(F[b][q]) for q in range(4))).max() for _ in (0,))
    th = np.pi*np.arange(32)/32
    mh = z[0][3*32*len(meta["nodes"])+2*32:][:32]
    print(p, "ks 300/400/500/600 against 800:", " ".join(f"{diff(k, 800):.1e}" for k in (300, 400, 500, 600)),
          "| m_h harmonics", " ".join(f"{n}:{abs(2/32*complex(mh@np.cos(n*th), mh@np.sin(n*th))):.1e}" for n in (1, 7, 13, 19, 25, 31)))
