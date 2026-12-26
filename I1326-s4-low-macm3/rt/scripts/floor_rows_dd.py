"""floor_rows_dd.py SRC A.npz OUT.npz: rt_shoot_map in double-double on 320 points; the full rows (high parts) and each
row's amplitude spectrum, for where in x the harmonic floor comes from."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
import rt_shoot_map as R
from rt_shoot import NODES

g = R.Map(sys.argv[2], bits=106, dd=True)
rows = {}
spec = R.Map.spectrum


def keep(self, f, odd):
    rows[odd] = np.array(np.asarray(f), float)
    return spec(self, f, odd)


R.Map.spectrum = keep
nodes = [0.07, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
g.state(96, nodes)
odd = np.array([False, False, True] + [i > 4 for i in range(7)] * len(nodes) + [False, False, False, True])
names = ["c12", "c34", "c56"] + [f"x{v:g}:{n}" for v in nodes for n in ("o0", "s12", "d12", "s34", "d34", "s56", "d56")] + ["h1", "h2", "h4", "h6"]
full = {False: iter(rows[False]), True: iter(rows[True])}
out = []
for name, o in zip(names, odd):
    r = next(full[bool(o)])
    sp = spec(g, r[None], bool(o))
    fl = np.median(sp[len(r) // 4:])
    out.append(sp)
    print(f"{name:8s} size {np.abs(r).max():.1e}  k16 {sp[16]:.1e}  k48 {sp[48]:.1e}  k80 {sp[80]:.1e}  k120 {sp[120]:.1e}  floor {fl:.1e}", flush=True)
np.savez(sys.argv[3], names=names, spectrum=np.array(out))
