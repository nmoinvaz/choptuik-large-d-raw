"""rowpred.py: how well the laws predict the center row (Y at v^0, omega) of a solution from the ones before it"""
import numpy as np
from conv_v import ConvV
S = "D:/choptuik-1326ser-out/states/"
LAWS = {"n": lambda k: k, "1/(n+1)": lambda k: 1 / (k + 1), "1/(n+2)": lambda k: 1 / (k + 2), "sqrt": lambda k: k ** 0.5}
row = {}
for k in range(1, 6):
    z = np.load(S + f"c{k}_17_80_46.npz"); s = ConvV(17, 80, float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); row[k] = (Y[0, s.o[s.p]], w)
    r = row[k][0]; print(f"solution {k}: A {abs(r[0]):.6f} omega {w:.6f} Delta {2 * np.pi / w:.8f}  |Y3..9|/A", " ".join(f"{abs(v) / abs(r[0]):.4f}" for v in r[1:5]), " arg3,5", " ".join(f"{np.angle(v):+.3f}" for v in r[1:3]))


def pred(n, ks, law):
    v = LAWS[law]; wt = {k: np.prod([(v(n) - v(i)) / (v(k) - v(i)) for i in ks if i != k]) for k in ks}
    return sum(wt[k] * row[k][0] for k in ks), sum(wt[k] * row[k][1] for k in ks)


for n, sets in ((4, ([1, 2, 3], [2, 3])), (5, ([2, 3, 4], [1, 2, 3, 4], [3, 4])), (6, ([3, 4, 5], [2, 3, 4, 5], [4, 5]))):
    for ks in sets:
        for law in LAWS:
            r, w = pred(n, ks, law); msg = f"{n} from {ks} in {law:8s}: A {abs(r[0]):.5f} Delta {2 * np.pi / w:.6f} |Y3|/A {abs(r[1]) / abs(r[0]):.4f}"
            if n in row: t = row[n]; msg += f"   row error (largest harmonic, rel. A) {np.abs(r - t[0]).max() / abs(t[0][0]):.1e}, omega {w - t[1]:+.1e}, Delta {2 * np.pi / w - 2 * np.pi / t[1]:+.1e}"
            print(msg)
