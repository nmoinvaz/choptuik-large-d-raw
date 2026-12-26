# m49.py D: solution 9 at D at M 49, J 210, from its M 41 state of mt.py
import os, sys
import numpy as np
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D = sys.argv[1]; out = f"{N}/mtest9/D{D}"; s = W.load(f"{out}/s9_D{D}_M41_J210_a0.028.txt")
base = f"{out}/s9_D{D}_M49_J210_a0.028"; t = W.shape(s, 49, 210, 0.028); L.write(base + ".in", 49, 210, 0.028, t["w"], t["Y"], t["Z"])
rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
if rc: raise SystemExit(f"D {D} M 49: no solve: {line[-300:]}")
s = W.load(base + ".txt"); os.remove(base + ".in"); print(f"D {D} M 49: Delta {2 * np.pi / s['w']:.12f} | {sec:.0f} s", flush=True)
