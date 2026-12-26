# size of each harmonic: over all powers, at |v| = 1-ish (the sum over j of the coefficients) and at single powers; and Delta's row by D
import sys, numpy as np, ladder_n as L
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); Y = Y[:, s.o[s.p]]
    print(p.split("/")[-1], "harmonics mu = 1, 3, ... of Y")
    for name, row in [("max over j", np.abs(Y).max(0))] + [(f"j = {j}", np.abs(Y[j])) for j in (0, 10, 40, 100, s.J)] + [(f"sum_j Y_j v^j, v = {v}", np.abs((Y * v ** np.arange(s.J + 1.0)[:, None]).sum(0))) for v in (0.5, 0.9, 1.0)]:
        print(f"  {name:24s}", " ".join(f"{x:.1e}" for x in row)); print(f"  {'   ratio':24s}", " ".join(f"{row[i+1]/row[i]:.2f}" for i in range(len(row) - 1)))
