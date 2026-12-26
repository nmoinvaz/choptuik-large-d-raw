# mt.py D: solution 9 at D from its M 25 walk state, solved at M 25, 33 and 41 with J 210
import glob, os, re, sys
import numpy as np
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D = sys.argv[1]; out = f"{N}/mtest9/D{D}"; os.makedirs(out, exist_ok=True)
have = {float(re.search(r"_D([0-9.]+)_M", p)[1]): p for p in glob.glob(f"{N}/low/w9/s9_D*_M25_J210_a0.028.txt") if "_Dinf" not in p}
s = W.load(have[min(have, key=lambda d: abs(d - float(D)))])
for M in (25, 33, 41):
    base = f"{out}/s9_D{D}_M{M}_J210_a0.028"; t = W.shape(s, M, 210, 0.028); L.write(base + ".in", M, 210, 0.028, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
    if rc: print(f"D {D} M {M}: no solve: {line[-300:]}", flush=True); break
    s = W.load(base + ".txt"); os.remove(base + ".in"); print(f"D {D} M {M}: Delta {2 * np.pi / s['w']:.12f} omega {s['wd']:.20} | {line.splitlines()[-1]} | {sec:.0f} s", flush=True)
