# residual of the lift at Im D = eta, per block, on the stored M 256 state (residual only, no Jacobian)
import sys, numpy as np
sys.path.insert(0, ".")
import s9_check as sc, complexd as cd
s, zh, zl, M = sc.stored("data/lowD_states/lowDhm_x0.000157-0.975_D3.0500_M256.npz", 8)
ch, cl = cd.lift(s, zh, zl)
for eta in (0.01, 0.003, 0.001, 1e-4):
    Hh, Hl = (np.asarray(v) for v in s.residual_c(ch, cl, eta, 0.0))
    nb = (len(Hh) - 2) // (8 * M)
    bad = [i for i in range(nb) if not np.all(np.isfinite(Hh[8 * M * i:8 * M * (i + 1)]))]
    fin = Hh[np.isfinite(Hh)]
    print(f"eta {eta}: blocks {nb}, non-finite blocks {bad}, non-finite entries {int((~np.isfinite(Hh)).sum())}, max finite |F| {np.abs(fin).max():.2e}", flush=True)
