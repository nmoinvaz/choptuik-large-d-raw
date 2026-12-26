# jx.py D J: the node or held D of solution 9 again at J powers, from its finished state; J_step is the change from the old J
import csv, glob, os, sys
import numpy as np
from decimal import Decimal
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D, J = sys.argv[1], int(sys.argv[2]); out = f"{N}/nodes/s9j_{D}_{J}"
rows = [r for f in glob.glob(f"{N}/nodes/s9*/nodes.csv") for r in csv.reader(open(f)) if r[1] == D and int(r[5]) < J]
r = max(rows, key=lambda r: (int(r[4]), int(r[5]))); M, a = int(r[4]), float(r[6])
state = glob.glob(f"{N}/nodes/s9*/s9_D{D}_M{M}_J{r[5]}_a{r[6]}.txt")[0]; os.makedirs(out, exist_ok=True)
old = W.load(state); base = f"{out}/s9_D{D}_M{M}_J{J}_a{r[6]}"; t = W.shape(old, M, J, a); L.write(base + ".in", M, J, a, t["w"], t["Y"], t["Z"])
rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
if rc: raise SystemExit(f"D {D} J {J}: no solve: {line[-300:]}")
new = W.load(base + ".txt"); os.remove(base + ".in"); d = 2 * np.pi / new["w"]; step = float(Decimal(d) * (old["wd"] - new["wd"]) / old["wd"])
with open(f"{out}/nodes.csv", "w") as f: f.write(f"9,{D},{r[2]},{d:.12f},{M},{J},{r[6]},{r[7]},{abs(step):.1e},{int(r[9]) + sec:.0f}\n")
print(f"D {D} J {r[5]} to {J}: Delta {d:.12f}  J step {step:+.1e}  {sec:.0f} s", flush=True)
