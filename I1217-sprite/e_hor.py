"""P-hor: the horizon series of the stored (m_h, a_h) at u = 1 - x_(K-1) against stored node K-1; convergence in K."""
import sys, time
import numpy as np
sys.path.insert(0, "/home/sprite/out1217")
import lib1217 as L
RAW = "/home/sprite/raw1217/"
for rel in sys.argv[1:]:
    S = L.load(RAW + rel)
    M = S["M"]; mh, ah = L.horizon_unknowns(S)
    u = 1.0 - S["nodes"][-1]
    stored = L.node(S, S["K"] - 1)
    Dop = L._dop(2 * M)
    for K in (20, 40, 60):
        t0 = time.time()
        P, Mm, A, C = L.ssh_series(L.odd(mh), L.even(ah), S["omega"], S["n"], K, Dop)
        st = [sum(F[k] * u ** k for k in range(K + 1)) for F in (P, Mm, A, C)]
        err = [float(np.abs(a - b).max()) for a, b in zip(st, stored)]
        print(f"{rel.split('/')[-1]} u={u:.3f} K={K}: |series - node {S['K']-1}| (p m a c) " + " ".join(f"{e:.1e}" for e in err) + f"  [{time.time()-t0:.0f} s]", flush=True)
