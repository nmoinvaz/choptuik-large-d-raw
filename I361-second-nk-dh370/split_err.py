"""split_err.py CENTRE.json J M N : the two rounding terms of nk_second's block class (gam(n+1) v|DF| and (4e-15+gam(nin+8)) v|Gab|) and the leaving mass, at kappa 5,4,16"""
import sys, json, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-361s2rev/solver/inner_conv")
import nk_second as ns
src = ns.Bounds.block_part
def block_part(s):
    n, B, k = s.n, s.B, s.kappa
    R = np.eye(n) - s.Aw @ s.DFw; colR = np.abs(R).sum(0) * ns.INF
    q = ns.exact_products(s.e); Gab = B.assemble(q, ab=True); Gab[np.arange(n - 1), np.arange(n - 1)] -= 1
    Gab[n - 1, :] = 0; Gabw = s.d[:, None] * Gab.real / s.d[None, :]; nin = len(B.ej)
    t1 = ns.gam(n + 1) * (s.v @ np.abs(s.DFw)); t2 = (4e-15 + ns.gam(nin + 8)) * (s.v @ Gabw)
    print(f"n {n} nin {nin} gam(n+1) {ns.gam(n+1):.3e} gam(nin+8) {ns.gam(nin+8):.3e}  max colR {colR.max():.3e}  term1 max {t1.max():.4e}  term2 max {t2.max():.4e}  max(v) {s.v.max():.3e}", flush=True)
    return src(s)
ns.Bounds.block_part = block_part
d = json.load(open(sys.argv[1])); ns.RHO = tuple(d["rho"])
J, M, N = (int(x) for x in sys.argv[2:5])
ns.verify(sys.argv[1], (J, M, N), (5.0, 4.0, 16.0), 130, 300, None, 0, None)
