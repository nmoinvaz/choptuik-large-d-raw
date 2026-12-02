import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1087/hp"))
import numpy as np, mpmath as mp
from form_s import make_solver_s, scale_s, unscale_s
from octo_corrector import load_o, o8
R = os.path.expanduser("~/Source/raw-i1087/I1087-mm5")
z8, m = load_o(R + "/control/held_U_D263.598713.npz")
M, nodes = 32, list(m["nodes"]); K = len(nodes)
D0 = float(m["D"])
print("state finite:", all(np.isfinite(np.asarray(p)).all() for p in z8), "len", len(z8[0]))
y = scale_s(np.asarray(z8[0]) + np.asarray(z8[1]), D0, M, K)
print("scaled finite:", np.isfinite(y).all())
segs = [list(map(float, g)) for g in m["segs"]]
for Dt in sys.argv[1:]:
    zs = unscale_s(y, float(Dt), M, K)
    print(Dt, "unscaled finite:", np.isfinite(zs).all(), "max |zs - z0|", np.abs(zs - (np.asarray(z8[0]))).max())
    with mp.workdps(60):
        D = mp.mpf(Dt)
    s = make_solver_s(D, M, nodes, kfreeze=3, ks=int(m["ks"]), segs=segs, mob=0.0, kt=int(m["kt"]), kc=int(m["kc"]), threads=1)
    try:
        F = s.residual_s([np.ascontiguousarray(zs)] + [np.zeros(len(zs))] * 7)
        print("  residual max", np.abs(np.asarray(F[0])).max())
    except BaseException as e:
        print("  residual failed:", type(e).__name__, str(e)[:120])
