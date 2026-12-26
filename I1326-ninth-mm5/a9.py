# a9.py D: the node of solution 9 at D again at a + 0.002
import csv, glob, os, sys
import numpy as np
from decimal import Decimal
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D = sys.argv[1]; out = f"{N}/a9/D{D}"; os.makedirs(out, exist_ok=True)
r = next(r for r in csv.reader(open(f"{N}/nodes_nine.csv")) if r[1] == D); M, J, a = int(r[4]), int(r[5]), float(r[6])
old = W.load((glob.glob(f"{N}/nodes/s9r/s9_D{D}_M{M}_J{J}_a{r[6]}.txt") or glob.glob(f"{N}/nodes/s9*/s9_D{D}_M{M}_J{J}_a{r[6]}.txt"))[0]); base = f"{out}/s9_D{D}_M{M}_J{J}_a{a + 0.002:g}"
t = W.shape(old, M, J, a + 0.002); L.write(base + ".in", M, J, a + 0.002, t["w"], t["Y"], t["Z"]); rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
if rc: raise SystemExit(f"D {D}: no solve: {line[-200:]}")
os.remove(base + ".in"); new = W.load(base + ".txt"); d = float(Decimal(2 * np.pi / old["w"]) * (old["wd"] - new["wd"]) / new["wd"])
with open(f"{N}/a9/a.csv", "a") as f: f.write(f"9,{D},{M},{J},{a:g},{a + 0.002:g},{d:+.1e},{sec:.0f}\n")
print(f"D {D}: a {a:g} to {a + 0.002:g} moves Delta {d:+.1e}", flush=True)
