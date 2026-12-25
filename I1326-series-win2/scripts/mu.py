"""mu.py STATE.npz...: |center coefficient| and the largest over j of each harmonic"""
import sys
import numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y = s.unpack(z["x"])[0][:, s.o[s.p]]
    print(p.split("/")[-1], "center:", " ".join(f"{v:.1e}" for v in np.abs(Y[0])), "| max over j:", " ".join(f"{v:.1e}" for v in np.abs(Y).max(axis=0)))
