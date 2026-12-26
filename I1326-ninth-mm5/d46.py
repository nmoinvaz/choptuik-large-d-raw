# the D 46 node of solution 5 at M 49 with J 210 and 250, from its M 49 J 170 state
import os
import numpy as np
from decimal import Decimal
import ladder_low as W, ladder_n as L
N = os.environ["N"]; out = f"{N}/nodes/s5_d46"; os.makedirs(out, exist_ok=True)
s = W.load(f"{N}/nodes/s5_m49/s5_D46_M49_J170_a0.065.txt"); got, ws, total = [], [], 0.0
for J in (210, 250):
    base = f"{out}/s5_D46_M49_J{J}_a0.065"; t = W.shape(s, 49, J, 0.065); L.write(base + ".in", 49, J, 0.065, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", "46", W.EXE)
    if rc: raise SystemExit(f"J {J}: no solve: {line[-300:]}")
    s = W.load(base + ".txt"); os.remove(base + ".in"); got.append(2 * np.pi / s["w"]); ws.append(s["wd"]); total += sec
    print(f"J {J}: Delta {got[-1]:.12f}  {sec:.0f} s", flush=True)
dJ = float(Decimal(got[1]) * (ws[0] - ws[1]) / ws[1])
with open(f"{out}/nodes.csv", "w") as f: f.write(f"5,46,node,{got[1]:.12f},49,250,0.065,6.1e-12,{abs(dJ):.1e},{total:.0f}\n")
print(f"J step {dJ:+.1e}  DONE", flush=True)
