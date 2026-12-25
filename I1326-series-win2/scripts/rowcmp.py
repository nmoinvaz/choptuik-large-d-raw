"""rowcmp.py ROWS.json KEY STATE.npz...: the center row and omega of conv_v states against a full-solver row, harmonic by harmonic"""
import json, sys
import numpy as np
from conv_v import ConvV
o = json.load(open(sys.argv[1]))[sys.argv[2]]; full = np.array([complex(float(x), float(y)) for x, y in o["coef"][0]]); w0 = float(o["omega"])
print(f"full: Delta {2 * np.pi / w0:.8f} |D01| {abs(full[0]):.6f}   |row_mu| mu=1,3,..:", " ".join(f"{abs(v):.2e}" for v in full[:10]))
for p in sys.argv[3:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); r = Y[0, s.o[s.p]]; n = min(len(r), len(full))
    print(f"M {s.M} J {s.J}: Delta {2 * np.pi / w:.8f} |Y01| {abs(r[0]):.6f}  |diff|/A by harmonic:", " ".join(f"{abs(r[i] - full[i]) / abs(full[0]):.1e}" for i in range(min(n, 10))))
