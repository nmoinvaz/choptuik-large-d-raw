"""cmp.py: coefficients of Y by harmonic at several powers for states of other J and M; values of Y, Z, P on circles in v"""
import sys, gzip, math, cmath
import numpy as np
R = sys.argv[1]
def rd(p):
    t = gzip.open(p, "rt").read().split(); M, J, a, w = int(t[0]), int(t[1]), float(t[2]), float(t[3]); K = (M + 1) // 2
    v = np.array([float(x) for x in t[4:4 + 4 * K * (J + 1)]]).reshape(J + 1, 2, K, 2); return M, J, a, w, v[..., 0] + 1j * v[..., 1]
st = {}
for nm in sys.argv[2:]: st[nm] = rd(f"{R}/{nm}.txt.gz")
for nm, (M, J, a, w, v) in st.items():
    print(nm, "J", J)
    for k in (10, 40, 80, 120, 160, 200, 300, 400, 500, 600, 800, 890):
        if k <= J: print("  k", k, "Y", " ".join(f"{abs(x):.0e}" for x in v[k, 0, ::3]), "| Z", " ".join(f"{abs(x):.0e}" for x in v[k, 1, ::3]))
nm = sys.argv[2]; M, J, a, w, v = st[nm]
K = (M + 1) // 2; mu = 2 * np.arange(K) + 1
for r in (0.5, 0.7, 0.8, 0.85, 0.9, 0.93, 0.95):
    row = []
    for ph in (0, 20, 40, 53.5, 70, 90, 130, 180):
        z = r * cmath.exp(1j * math.radians(ph)); p = z ** np.arange(J + 1)
        best = 0
        for th in np.arange(12) * math.pi / 12:
            e = np.exp(1j * mu * th); ee = np.conj(e)
            Y = np.sum(p[:, None] * (v[:, 0] * e + np.conj(v[:, 0]) * ee)); Z = np.sum(p[:, None] * (v[:, 1] * e + np.conj(v[:, 1]) * ee))
            u = a * z / (1 - z); n = float(nm.split("_")[1][1:]) - 2
            best = max(best, (abs(u * (Y * Y + u * Z * Z / n) / 2), abs(Y), abs(Z), abs(u))) if best else (abs(u * (Y * Y + u * Z * Z / n) / 2), abs(Y), abs(Z), abs(u))
        row.append(f"{ph}:{best[0]:.1e}({best[1]:.0e},{best[2]:.0e},u{best[3]:.2f})")
    print(f"  |v| {r}: max |P| over theta (|Y|,|Z|,|u|) by angle", " ".join(row))
