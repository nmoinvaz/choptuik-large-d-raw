"""#1129: k0_basis.py's float64 against 326-bit coefficients at low orders, per field (the diagnosis of the gap).
    k0_lowk.py STATE.npz [--K=60] [--bits=326|53]"""
import sys, math
import numpy as np, mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
import interior_s as I6
import interior_mp as IM
opt = lambda n, d: next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)
path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
K, bits = int(opt("K", "60")), int(opt("bits", "326"))
mt, z64 = I6.load(path)
M, n = int(mt["M"]), float(mt["D"]) - 2
om = 2 * math.pi / z64[-1]
Do, De = I6.dmat_odd(M), I6.dmat_even(M)
F64 = I6.centre0(z64[:M], z64[M:2 * M], om, n, M, K, Do, Ainv := np.linalg.inv(om * De - (n - 1) * np.eye(M)))
mtx, zx, z = IM.load(path, 106)
D = mp.mpf(mtx.get("D_str", mtx["D"]))
Fmp = IM.centre0(z[:M], z[M:2 * M], z[-1], D - 2, M, K, bits)
print(f"{path.split('/')[-1]} K {K}, {bits} bits; per order: log10 max_theta|a_k| (mp) and log10 of float64's relative difference, per field")
for k in list(range(0, 12)) + list(range(15, K + 1, 5)):
    row = []
    for f in ("p", "m", "c", "B"):
        ref = [mp.mpf(v) for v in Fmp[f][k]]
        nr = max(abs(v) for v in ref)
        if nr == 0:
            row.append(f"{f} 0"); continue
        d = max(abs(mp.mpf(float(a)) - b) for a, b in zip(F64[f][k], ref))
        row.append(f"{f} {float(mp.log10(nr)):7.2f} {float(mp.log10(d / nr)) if d else -99:6.1f}")
    print(f"  k {k:3d}: " + " | ".join(row))
