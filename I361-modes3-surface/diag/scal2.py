import os
import sys
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms2/solver/inner_conv")
J, M = int(sys.argv[1]), int(sys.argv[2])
tries = [tuple(float(x) for x in a.split(",")) for a in sys.argv[3:]]
sys.argv = [sys.argv[0]]
import mode_second as ms

F = ms.fld(os.environ["CENTRE"])
om, rho = F["om"], F["rho"]
L, jr, mu = ms.hill(ms.lam_nu(F, J, 2 * M + 4), om, J, M)
Ls = ms.scaling(L, J, M, rho)[0]
jj = np.tile(jr, 2); mm = np.tile(np.abs(mu), 2)
for t, b in tries:
    d = t ** jj * b ** mm
    A = Ls * d[None, :] / d[:, None]
    w = np.linalg.eigvals(A)
    near = [w[np.argmin(np.abs(w - z))] for z in (0, 1, 2)]
    se = ms.strip_eigs(w, om, -0.1)
    above = [z for z in se if z.real >= -0.1]
    pair = w[np.argmin(np.abs(w - (2.21 + 1.18j)))]
    print(f"t {t} b {b}: |A|_1 {np.abs(A).sum(0).max():.2e} errors " + ", ".join(f"{abs(z - i):.1e}" for i, z in enumerate(near)) + f"  count {len(above)}  pair {pair:.9f}", flush=True)
