"""#1129: what makes #1126's float64 coefficients differ from the 326-bit ones (k0_lowk.py). Three series, all by
interior_mp.centre0, on one state, to K: (A) data rounded to 106 bits, 326-bit arithmetic (the reference); (B) data
rounded to 53 bits, 326-bit arithmetic (data sensitivity alone: B - A); (C) data rounded to 53 bits, 53-bit
arithmetic (rounding alone: C - B). Printed per order: log10 max_theta |a_k| of A and log10 of the relative
differences B - A and C - B, max over fields p, m, c, B.
    k0_cause.py STATE.npz [--K=60]"""
import sys
import mpmath as mp
import interior_mp as IM
opt = lambda n, d: next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)
path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
K = int(opt("K", "60"))
F = {}
for tag, db, ab in (("A", 106, 326), ("B", 53, 326), ("C", 53, 53)):
    mt, zx, z = IM.load(path, db)
    D = mp.mpf(mt.get("D_str", mt["D"]))
    M = int(mt["M"])
    F[tag] = IM.centre0(z[:M], z[M:2 * M], z[-1], D - 2, M, K, ab)


def rel(X, Y, k):
    w = -99.0
    for f in ("p", "m", "c", "B"):
        nr = max(abs(mp.mpf(v)) for v in Y[f][k])
        if nr == 0:
            continue
        d = max(abs(mp.mpf(a) - mp.mpf(b)) for a, b in zip(X[f][k], Y[f][k]))
        if d:
            w = max(w, float(mp.log10(d / nr)))
    return w


print(f"{path.split('/')[-1]}, K {K}: order, log10 max|a_k| (A), log10 rel(B - A) data 53 vs 106 bits, "
      f"log10 rel(C - B) arithmetic 53 vs 326 bits")
mp.mp.prec = 400
for k in list(range(1, 12)) + list(range(15, K + 1, 5)):
    na = max(float(mp.log10(max(abs(mp.mpf(v)) for v in F["A"][f][k]))) for f in ("p", "m") )
    print(f"  k {k:3d}: {na:7.2f}  data {rel(F['B'], F['A'], k):6.1f}  arithmetic {rel(F['C'], F['B'], k):6.1f}")
