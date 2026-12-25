import json, sys, glob
import numpy as np
rows = {}
for f in glob.glob(sys.argv[1]):
    r = [json.loads(l) for l in open(f) if l.strip()][-1]
    rows[float(r["D"])] = float(r["Delta"][:25]) if False else float(r["Delta"])
Ds = np.array(sorted(rows)); y = np.array([rows[d] for d in Ds]); x = 1/(Ds-2)
print("D", Ds.tolist()); 
for deg in range(2, min(6, len(Ds)-1)):
    c = np.polyfit(x, y, deg); print(f"deg {deg}: residuals", " ".join(f"{v:+.1e}" for v in y-np.polyval(c, x)))
# divided differences
d = y.copy(); xs = x.copy(); 
for k in range(1, len(x)):
    d = (d[1:]-d[:-1])/(xs[k:]-xs[:-k]); print(f"divided diff order {k}:", " ".join(f"{v:.5e}" for v in d))
