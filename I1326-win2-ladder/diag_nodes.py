import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from form_s import scale_s
from ladder_8up_march import values
from ladder_8up_full import delta
from octo_corrector import load_o
mp.mp.dps = 70
o = "D:/choptuik-ladder8-out/states/boot6/"


def state(name):
    z, m = load_o((o + f"D{name}.npz") if name != "59" else "D:/choptuik-ladder8-out/grid/m48_6_59b.npz")
    return mp.mpf(m["D_str"]), [np.asarray(p) for p in z[:4]]


names = ["59", "59.00000001", "59.00500001", "59.008590562433", "59.022952772165", "59.080401611093", "59.310196966805",
         "60.229378389653", "60.689378389653", "60.919378389653"]
S = {n: state(n) for n in names}
M, K = 48, 6
zero = np.zeros(3 * M * (K + 1) + 1)
sets = [("degree 5 as run", names[2:8]), ("degree 2", ["59.00000001", "59.310196966805", "60.229378389653"]),
        ("degree 2 with D 59's state", ["59", "59.310196966805", "60.229378389653"]),
        ("degree 3", ["59.00000001", "59.080401611093", "59.310196966805", "60.229378389653"]),
        ("degree 4", ["59.00000001", "59.022952772165", "59.080401611093", "59.310196966805", "60.229378389653"]),
        ("degree 1", ["59.310196966805", "60.229378389653"])]
for target, extra in (("60.689378389653", []), ("60.919378389653", ["60.689378389653"])):
    D, solved = S[target]
    w = scale_s(zero + 1.0, float(D), M, K) - scale_s(zero, float(D), M, K)
    want = [mp.fsum(mp.mpf(float(p[i])) for p in solved) for i in range(len(zero))]
    print(f"D {target}:")
    for label, ns in sets:
        ns = (ns + extra)[-len(ns) - len(extra):] if label != "degree 5 as run" else (ns + extra)[-6:]
        v = values([S[n] for n in ns], D)
        print(f"  {label:28s} with {len(ns)} nodes: largest weighted miss {max(float(abs(a - b)) * x for a, b, x in zip(v, want, w)):.2e}, "
              f"Delta's {float(v[-1] - want[-1]):.2e}")
