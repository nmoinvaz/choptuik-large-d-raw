"""Projected M truncation of Delta and of the local exponent L = (D-3) Delta'/Delta (midpoint difference) along the nh march, from c T^2 (calibrate.py).
    python project_L.py band_tail_all.json [--c 121.6] [--cs 4.0]"""
import json, sys
import numpy as np
A = sys.argv
c = float(A[A.index("--c") + 1]) if "--c" in A else 121.6
cs = float(A[A.index("--cs") + 1]) if "--cs" in A else 4.0
R = [r for r in json.load(open(A[1])) if r["M"] == 320 and r["D"] < 3.0151]
R.sort(key=lambda r: r["D"])
D = np.array([r["D"] for r in R]); Dl = np.array([r["Delta"] for r in R]); T = np.array([r["valley"]["T"] for r in R])
print("D       Delta(320)     T          dDelta=-cT^2   (Delta(384))")
for i in range(len(D)):
    print(f"{D[i]:<7g} {Dl[i]:.9f}  {T[i]:.3e}  {-c*T[i]**2:.3e}")
print("\nmidpoint D   L(320)        dL (c)       dL (c+-1s)               dL/L")
for i in range(len(D) - 1):
    h = D[i + 1] - D[i]; Dm = 0.5 * (D[i] + D[i + 1])
    def L(dd):
        d = Dl + dd
        return (Dm - 3) * (d[i + 1] - d[i]) / h / (0.5 * (d[i] + d[i + 1]))
    dds = lambda cc: -cc * T ** 2
    dl = L(dds(c)) - L(0 * T)
    lo, hi = L(dds(c - cs)) - L(0 * T), L(dds(c + cs)) - L(0 * T)
    print(f"{Dm:<12.5f} {L(0*T):.7f}  {dl:+.3e}  [{lo:+.3e}, {hi:+.3e}]  {dl/L(0*T):+.2e}")
