# the state's horizon series (DSSEll.ssh_series, K terms) summed at u against RK4 from the series at u0 = 0.04
import sys, numpy as np
ARGS = sys.argv[1:]; sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec
I = "/Users/nathan/Source/i1116-work/in/"
rec, st, D = ARGS[0], ARGS[1], float(ARGS[2])
S, z, info = ec.load_state(I + rec, I + st, D)
for K in (30, 50, 80, 110):
    xs = np.array([1 - u for u in (0.06, 0.08, 0.10, 0.12, 0.14)])
    with np.errstate(all="ignore"):
        vals, taylor, binfo = ec.bg_from_state(S, z, xs, K, refine=4)       # RK from u0 for u > 0.04
    out = []
    for j, u in enumerate((0.06, 0.08, 0.10, 0.12, 0.14)):
        ser = np.array([sum(taylor[i, k] * u ** k for k in range(K + 1)) for i in range(5)])
        d = np.max(np.abs(ser - vals[:, j]))
        out.append(f"u {u}: {d:.1e}")
    print(f"K {K}: |series(u) - RK(u)| max over fields and tau: " + "; ".join(out), flush=True)
