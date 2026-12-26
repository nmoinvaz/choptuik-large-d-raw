# mm.py D M...: solution 9 at D at each M, J 210, each from the state of the M before (the first from the M 41 state)
import os, sys
import numpy as np
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D = sys.argv[1]; out = f"{N}/mtest9/D{D}"; prev = 41
for M in map(int, sys.argv[2:]):
    s = W.load(f"{out}/s9_D{D}_M{prev}_J210_a0.028.txt")
    base = f"{out}/s9_D{D}_M{M}_J210_a0.028"; t = W.shape(s, M, 210, 0.028); L.write(base + ".in", M, 210, 0.028, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
    if rc: raise SystemExit(f"D {D} M {M}: no solve: {line[-300:]}")
    r = W.load(base + ".txt"); os.remove(base + ".in"); prev = M
    print(f"D {D} M {M}: Delta {2 * np.pi / r['w']:.12f}  A-line {line.splitlines()[-1].split('A ')[-1][:40]} | {sec:.0f} s", flush=True)
