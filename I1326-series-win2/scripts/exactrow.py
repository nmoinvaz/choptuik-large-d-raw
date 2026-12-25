"""exactrow.py OUT.json STATE.npz KEY: the center row of a conv_v state, in conv_seed.py's rows layout"""
import json, sys
import numpy as np
from conv_v import ConvV
z = np.load(sys.argv[2]); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); row = Y[0, s.o[s.p]]
json.dump({sys.argv[3]: dict(D=f"{2 + 1 / float(z['e']):.10g}", Delta=repr(float(2 * np.pi / w)), omega=repr(float(w)), harmonics=list(range(1, s.M + 1, 2)), coef=[[[repr(float(v.real)), repr(float(v.imag))] for v in row]])}, open(sys.argv[1], "w"))
print(sys.argv[3], "Delta", 2 * np.pi / w, "A", abs(row[0]), "Y01", row[0])
