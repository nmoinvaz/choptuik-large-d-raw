import sys, time
import numpy as np
sys.path.insert(0, "/home/sprite/out1199/scripts"); sys.path.insert(0, "/home/sprite/out1193/scripts")
import mpw as Q, warp as W, e1lib as L
path = sys.argv[1]; n = int(sys.argv[2]); K = int(sys.argv[3])
S = L.load(path); Sd = Q.load_dd(path)
A = Q.Arith(n)
t = time.time(); Dm = Q.dmat_mp(A, S["M"]); print("Dm built %.1fs" % (time.time() - t), Dm.shape, "vs f64 dmat: max diff %.2e" % np.max(np.abs(Dm[0] - W.dmat(S["M"]))))
tilt = W.make_tilt(S)
nd_f = [x for x in S["nodes"] if abs(x["x"] - 0.01) < 1e-12][0]
nd_d = [x for x in Sd["nodes"] if abs(x["x"] - 0.01) < 1e-12][0]
lam = 2e-5
t = time.time()
Pf = W.coeffs_w(S["D"], S["Delta"], nd_f, K, lam, tilt)
print("f64 %.2fs" % (time.time() - t))
t = time.time()
Pm = Q.coeffs_mp(A, S["D"], Sd["Delta"], nd_d, K, A.f(lam), tilt)
print("n=%d K=%d %.2fs" % (n, K, time.time() - t))
for k in range(0, K + 1, max(1, K // 8)):
    d = max(float(np.max(np.abs(A.tof(Pm[q][:, k]) - Pf[q][k])) / (np.max(np.abs(Pf[q][k])) + 1e-300)) for q in range(4))
    print("order %d: |dd - f64| / |f64| = %.2e" % (k, d))
# the f64 recursion with the exact Dm (hi word): differences are then rounding only at low orders
W._DM[(S["M"], "float64")] = Dm[0].copy()
Pf = W.coeffs_w(S["D"], S["Delta"], nd_f, K, lam, tilt)
for k in range(0, min(K, 6) + 1):
    d = max(float(np.max(np.abs(A.tof(Pm[q][:, k]) - Pf[q][k])) / (np.max(np.abs(Pf[q][k])) + 1e-300)) for q in range(4))
    print("exact-D f64, order %d: |dd - f64| / |f64| = %.2e" % (k, d))
