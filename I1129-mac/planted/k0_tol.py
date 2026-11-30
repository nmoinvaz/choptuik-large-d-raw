"""#1129: K_0 at other tolerances from k0_basis.py's stored norms (its JSON), both coefficient sets, both rules; the
values S(x) from #1126's float64 series (they agree with the 326-bit ones to 1e-15 relative, far inside a decade).
    k0_tol.py K0_BASIS.json STATE.npz"""
import sys, json, math
import numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
import interior_s as I6
import k0_basis as KB
js, path = sys.argv[1], sys.argv[2]
J = json.load(open(js))
K = J["K"]
mt, z64 = I6.load(path)
M, n = int(mt["M"]), float(mt["D"]) - 2
om = 2 * math.pi / z64[-1]
Do, De = I6.dmat_odd(M), I6.dmat_even(M)
F64 = I6.centre0(z64[:M], z64[M:2 * M], om, n, M, K, Do, np.linalg.inv(om * De - (n - 1) * np.eye(M)))
for tol in (1e-32, 1e-48, 1e-64):
    for name, st in J["sets"].items():
        ln = {f: np.array(v) for f, v in st["log10_norm"].items()}
        cells = []
        for x in (0.7, math.sqrt(0.5), math.sqrt(2 / 3)):
            val = KB.values(F64, x)
            a, per, b, _ = KB.k0_rules(ln, val, x, K, st["R_slope"], tol)
            cells.append(f"x {x:.4f}: {a} / {b}")
        print(f"tol {tol:.0e}, {name}: K_0 by #1126's rule / interior_mp's: " + "; ".join(cells))
