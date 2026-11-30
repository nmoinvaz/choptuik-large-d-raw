"""#1129: ampl.py's two series order by order (diagnostic, reported not judged). Per order k: log10 of the reference's
largest |y_k| over theta (t units), and the largest relative difference over the fields U, V, X, c, G. Also the
increment of log10(rel) from k - 1 to k, to locate where the rounding error grows.
    ampl_orders.py LO.npz REF.npz K_LO K_HI"""
import sys
import numpy as np
import mpmath as mp

lo, ref = np.load(sys.argv[1]), np.load(sys.argv[2])
a, b = int(sys.argv[3]), int(sys.argv[4])
mp.mp.dps = int(ref["dps"])
prev = None
print(f"LO prec {int(lo['prec'])} dps {int(lo['dps'])}, REF prec {int(ref['prec'])} dps {int(ref['dps'])}; t units")
print("k   log10|U_k|  log10|c_k|  rel(worst field)  field  dlog10 rel")
for k in range(a, b + 1):
    best, nmw, nU, nc = 0.0, "", 0.0, 0.0
    for nm in ("U", "V", "X", "c", "G"):
        yr = [mp.mpf(s) for s in ref[nm][k]]
        yl = [mp.mpf(s) for s in lo[nm][k]]
        nr = max(abs(v) for v in yr)
        r = float(max(abs(x - y) for x, y in zip(yl, yr)) / nr) if nr else 0.0
        if nm == "U":
            nU = float(mp.log10(nr))
        if nm == "c":
            nc = float(mp.log10(nr)) if nr else -999
        if r > best:
            best, nmw = r, nm
    lr = float(np.log10(best)) if best > 0 else -999
    d = "" if prev is None else f"{lr - prev:+.2f}"
    prev = lr
    print(f"{k:4d}  {nU:9.2f}  {nc:9.2f}  {best:.3e}  {nmw}  {d}", flush=True)
