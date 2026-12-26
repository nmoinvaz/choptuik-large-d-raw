"""floor_rows.py SRC A.npz: the harmonic floor of each row of rt_shoot_map's output (the converter is run unchanged)"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R
from rt_shoot import NODES

g = R.Map(sys.argv[2], bits=53)
rows = {}
spec = R.Map.spectrum


def keep(self, f, odd):
    rows[odd] = np.array(f, float)
    return spec(self, f, odd)


R.Map.spectrum = keep
g.state(96, NODES)
odd = np.array([False, False, True] + [i > 4 for i in range(7)] * len(NODES) + [False, False, False, True])
names = ["c12", "c34", "c56"] + [f"x{v:g}:{n}" for v in NODES for n in ("o0", "s12", "d12", "s34", "d34", "s56", "d56")] + ["h1", "h2", "h4", "h6"]
full = {False: iter(rows[False]), True: iter(rows[True])}
for name, o in zip(names, odd):
    r = next(full[bool(o)])
    sp = spec(g, r[None], bool(o))
    fl = np.median(sp[len(r) // 4:])
    print(f"{name:8s} size {np.abs(r).max():.1e}  k4 {sp[4]:.1e}  k16 {sp[16]:.1e}  k48 {sp[48]:.1e}  floor {fl:.1e}")
