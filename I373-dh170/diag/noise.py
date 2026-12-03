import sys, os, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-373/solver/rt"); sys.path.insert(0, "/home/nathan/Source/choptuik-373/solver")
from rt_model import RT
from gg_to_rt import GGMap
from rt_cond import extremes
P = os.path.expanduser("~/Source/choptuik-large-d-raw-373/I91-mac/profiles/")
f, ref = sys.argv[1], sys.argv[2]
g = GGMap(P + f, verbose=False)
rt = RT(g.D, 24, 21)
z, err, s = g.to_rt_phased(rt)
F = float(np.abs(rt.residual(z)[0]).max())
J = rt.jacobian(z)
smax, smin, _, _ = extremes(np.asarray(J))
tag = sys.argv[3]
if os.path.exists(ref):
    z0 = np.load(ref)["z"]; dz = float(np.abs(z - z0).max())
else:
    np.savez(ref, z=z); dz = 0.0
print(f"{tag:28s} F {F:.4e} s {s:.12f} |dz| {dz:.2e} wm_res {g.res_wm:.2e} smax {smax:.6e} smin {smin:.4e} k2 {smax/smin:.4e}")
