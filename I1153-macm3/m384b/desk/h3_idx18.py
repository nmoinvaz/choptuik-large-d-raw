"""#1153: the centre block's a residual at theta idx 18 and at its other peak (idx 237) per D, from the stored seed F.npz.
Usage: h3_idx18.py (from I1153-macm3/m384b), after h3_margin.py (imports its SRC)"""
import numpy as np, re
src = open("desk/h3_margin.py").read()
ns = {}; exec(src[src.index("SRC = {"):src.index("FIELDS")], {}, ns); SRC = ns["SRC"]; M = 384
print("D | |a res| at idx 18 | at idx 237 | max over idx 10-26 | max over idx 225-245 | ratio idx18 / idx237")
prev = None
for D, (js, fz) in SRC.items():
    z = np.load(fz); a = np.abs((z["Fh"] + z["Fl"])[:4 * M].reshape(4, M)[2])
    r = (a[18], a[237], a[10:27].max(), a[225:246].max())
    print(f"{D} | {r[0]:.3e} | {r[1]:.3e} | {r[2]:.3e} | {r[3]:.3e} | {r[0] / r[1]:.3g}" + ("" if prev is None else f" | idx18 x{r[0] / prev:.3g} vs previous D"))
    prev = r[0]
