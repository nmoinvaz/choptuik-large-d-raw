# m8.py D: solution 8 at D at M 33, 41, 49, 57 with J 210, from its M 25 state
import os, sys
import numpy as np
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D = sys.argv[1]; out = f"{N}/mtest8/D{D}"; os.makedirs(out, exist_ok=True)
s = W.load(f"{N}/low/w8/s8_D{D}_M25_J210_a0.02957.txt"); a = s["a"]; old = 2 * np.pi / s["w"]; print(f"D {D} M 25: Delta {old:.12f}", flush=True)
for M in (33, 41, 49, 57):
    base = f"{out}/s8_D{D}_M{M}_J210_a0.02957"; t = W.shape(s, M, 210, a); L.write(base + ".in", M, 210, a, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
    if rc: raise SystemExit(f"D {D} M {M}: no solve: {line[-300:]}")
    s = W.load(base + ".txt"); os.remove(base + ".in"); new = 2 * np.pi / s["w"]
    print(f"D {D} M {M}: Delta {new:.12f}  step {new - old:+.1e}  {sec:.0f} s", flush=True); old = new
