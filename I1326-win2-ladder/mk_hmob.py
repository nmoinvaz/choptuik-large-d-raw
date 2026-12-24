"""residual of a solved state under its own horizon map and under another; a copy of the state with the other: STATE OUT hmob"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C
from ladder_solve import setup
from octo_corrector import load_o, save_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
z, th = [C(np.array(q)) for q in z8[:4]], np.pi * np.arange(32) / 32
p = np.asarray(z[0])[:32]
c_ = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
for mob in (float(meta["hmob"]), float(sys.argv[3])):
    c = setup(dict(meta, hmob=mob), "74", 5, 400, 1, z[0])
    c.tie_tail({n: c_[n] / c_[n - 2] for n in range(7, 24, 2)})
    print(f"hmob {mob:g}: max |F| {np.abs(np.asarray(c.F(z)[0])).max():.1e}", flush=True)
save_o(sys.argv[2], z8, dict(meta, hmob=float(sys.argv[3])))
