import sys, os, numpy as np
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "solver", "rt")); sys.path.insert(0, os.path.join(root, "solver"))
from rt_model import RT
from gg_to_rt import GGMap
import rt_model
print("rt_model", rt_model.__file__)
P = os.path.expanduser("~/Source/choptuik-large-d-raw-373/I91-mac/profiles/")
for f, grid in (("gg_D20.0437_M32_Ng64.npz", (24, 21)), ("gg_D10_M48_Ng48.npz", (24, 21))):
    g = GGMap(P + f, verbose=False)
    rt = RT(g.D, *grid)
    z, err, s = g.to_rt_phased(rt)
    print(f, grid, "F", float(np.abs(rt.residual(z)[0]).max()), "shift s", s, "map err", err)
