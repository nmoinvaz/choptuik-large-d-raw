"""decay.py CENTER.json...: the largest scaled coefficient |Y_(j,mu) rho^j| per |mu| and per power j, over the largest of all."""
import json, sys
import numpy as np

for p in sys.argv[1:]:
    d = json.load(open(p)); rho = eval(d["rho"]); R = d["Y"]
    mm = max(abs(r[1]) for r in R); jj = max(r[0] for r in R); a = np.zeros((jj + 1, mm + 1))
    for r in R: a[r[0], abs(r[1])] = max(a[r[0], abs(r[1])], abs(complex(r[2], r[3])))
    a /= a.max()
    print(p, "rho", d["rho"], "omega", d["omega"][:14], "J", jj, "M", mm, "residual", d.get("residual"))
    print("  by |mu| " + " ".join(f"{m}:{a[:, m].max():.0e}" for m in range(1, mm + 1, 10)) + f" {mm}:{a[:, mm].max():.0e}")
    print("  by j    " + " ".join(f"{j}:{a[j].max():.0e}" for j in range(0, jj + 1, 10)))
