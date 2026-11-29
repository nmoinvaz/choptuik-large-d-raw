# the state's horizon series (DSSEll.ssh_series, K terms) summed at u against RK4 from the series at u0 = 0.04
import sys, numpy as np
ARGS = sys.argv[1:]; sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec
I = "/Users/nathan/Source/i1116-work/in/"
rec, st, D = ARGS[0], ARGS[1], float(ARGS[2])
S, z, info = ec.load_state(I + rec, I + st, D)
for K in (60, 100):
    xs = np.array([1 - u for u in (0.03, 0.04, 0.05, 0.06, 0.07, 0.08)])
    with np.errstate(all="ignore"):
        vals, taylor, binfo = ec.bg_from_state(S, z, xs, K, refine=4)       # RK from u0 for u > 0.04
    out = []
    for j, u in enumerate((0.03, 0.04, 0.05, 0.06, 0.07, 0.08)):
        ser = np.array([sum(taylor[i, k] * u ** k for k in range(K + 1)) for i in range(5)])
        d = np.max(np.abs(ser - vals[:, j]))
        out.append(f"u {u}: {d:.1e}")
    print(f"K {K}: |series(u) - RK(u)| max over fields and tau: " + "; ".join(out), flush=True)
