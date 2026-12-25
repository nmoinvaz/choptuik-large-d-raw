"""speed.py W CENTRE J,M,N: at the block (J, M, N), the time of the ways to form R = I - A DF with DF in double-double and A
the float64 inverse.  multidouble's dd_matmul (exact sums), python-flint's arb_mat at 106 bits, and nk_second.py's split
into exact float64 products; dgemm is the float64 product for scale.  Each one's largest column of R, and its largest
difference from dd_matmul's R.  dd_matvec and arb_mat are timed on the first 64 columns and scaled to all n."""
import sys
import time

sys.path.insert(0, sys.argv[1])
import numpy as np
import multidouble as md
from flint import arb, arb_mat, ctx

import nk_second as ns

cen = ns.load_centre(sys.argv[2]); ns.RHO = (1, 48)
blk = tuple(int(x) for x in sys.argv[3].split(","))
yf, cf, wf = cen.floats(); b = type("B", (), {})(); b.cen = cen; b.e = cen.exact(0.25)
b.B = ns.Block(ns.Float(cen.rho_num / cen.rho_den, wf), yf, cf, *blk, 5.0)
D = ns.BlockDD.__new__(ns.BlockDD)
D.b, D.mut, D.C = b, None, ns.Coords(b.B); D.tables(); D.assemble(cen.wi)
Dh, Dl = D.Dh, D.Dl
A = np.linalg.inv(Dh); n = D.C.n; I = np.eye(n)
colmax = lambda R: float(np.abs(R).sum(0).max())


def timed(f):
    t = time.time(); out = f(); return out, time.time() - t


print(f"block {sys.argv[3]}, n = {n}")
_, t = timed(lambda: A @ Dh)
print(f"dgemm, one float64 product: {t:.2f} s")

L = ns.Left(A, None, n)
(hi, lo, parts), t = timed(lambda: L.times(np.ascontiguousarray(Dh), np.ascontiguousarray(Dl)))
R_split = (I - hi) - lo
print(f"split into float64 products (with its two splits of A): {t:.2f} s, largest column of R {colmax(R_split):.3e}")

zero = np.zeros_like(A)
(ph, pl), t = timed(lambda: md.dd_matmul(A, zero, Dh, Dl))
R_md = (I - ph) - pl
print(f"multidouble dd_matmul: {t:.2f} s, largest column of R {colmax(R_md):.3e}, "
      f"split's largest difference {colmax(R_split - R_md):.3e}")

k = 64
ctx.prec = 106
Aa, convert = timed(lambda: arb_mat(n, n, A.ravel().tolist()))
Db, t2 = timed(lambda: arb_mat(n, k, [arb(float(h)) + float(l) for h, l in zip(Dh[:, :k].ravel(), Dl[:, :k].ravel())]))
P, t = timed(lambda: Aa * Db)
R_arb = np.array([[float((1 if i == j else 0) - P[i, j]) for j in range(k)] for i in range(n)])
print(f"arb_mat at 106 bits: {t:.2f} s for {k} columns, {t * n / k:.0f} s scaled to n (conversion of A {convert:.1f} s); "
      f"largest difference from dd_matmul {colmax(R_arb - R_md[:, :k]):.3e}")
print(f"threads: VECLIB_MAXIMUM_THREADS, multidouble and flint as the environment sets them")
