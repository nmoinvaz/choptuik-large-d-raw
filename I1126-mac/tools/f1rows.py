import math, sys, warnings
import numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-1126/solver/factored_s")
import interior_s as I
warnings.filterwarnings("ignore", category=RuntimeWarning)
rows = I.rows_sym()
for path in sys.argv[1:]:
    mt, z = I.load(path)
    M, D = int(mt["M"]), float(mt["D"]); n = D - 2
    om = 2 * math.pi / z[-1]
    p1, c0 = z[:M], z[M:2 * M]
    Do, De = I.dmat_odd(M), I.dmat_even(M)
    Ainv = np.linalg.inv(om * De - (n - 1) * np.eye(M))
    th = np.arange(M) * np.pi / M
    for K in (200, 300):
        F0 = I.centre0(p1, c0, om, n, M, K, Do, Ainv)
        F1 = I.centre1(F0, np.cos(th), om, n, M, K, Do, Ainv)
        for xt in (0.1, 0.2, 0.3, 0.45):
            vals = {}
            canc = []
            for k0, k1, Dm in (("p", "P", Do), ("m", "M", Do), ("c", "C", None), ("B", "Bt", De)):
                for src, key, nm in ((F0, k0, k0 + "0"), (F1, k1, k0 + "1")):
                    v, dv = I.ev(src[key], xt)
                    vals[nm], vals[nm + "_x"] = v, dv
                    vals[nm + "_t"] = Dm @ v if Dm is not None else np.zeros(M)
                ser = F1[k1]
                absum = sum(np.abs(ser[k]) * xt ** k for k in range(len(ser)))
                canc.append(float((absum / np.maximum(np.abs(vals[k0 + "1"]), 1e-300)).max()))
            rr = I.row_check(rows, vals, xt, n, om)
            print("D %g K %d x %.2f rows F0 %s F1 %s | F1 sum cancellation (P, M, C, Bt) %s" % (
                D, K, xt, " ".join("%.1e" % v for v in rr[:4]), " ".join("%.1e" % v for v in rr[4:]),
                " ".join("%.1e" % c for c in canc)), flush=True)
