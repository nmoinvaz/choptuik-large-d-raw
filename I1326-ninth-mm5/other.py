# other.py D0 D...: the state refused as solution 9 at D0 followed to each D, M 49 J 210
import glob, os, sys
import numpy as np
import ladder_low as W, ladder_n as L
N = os.environ["N"]; D0 = sys.argv[1]; out = f"{N}/other9/D{D0}"; os.makedirs(out, exist_ok=True)
p = glob.glob(f"{N}/nodes/s9n*/s9_D{D0}_M57_J250_a0.028.txt")[0]; prev = W.load(p); print(f"D {D0}: Delta {2 * np.pi / prev['w']:.10f}", flush=True)
for D in sys.argv[2:]:
    base = f"{out}/s9x_D{D}_M49_J210_a0.028"; t = W.shape(prev, 49, 210, 0.028); L.write(base + ".in", 49, 210, 0.028, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
    if rc: print(f"D {D}: no solve: {line[-200:]}", flush=True); break
    os.remove(base + ".in"); s = W.load(base + ".txt"); print(f"D {D}: Delta {2 * np.pi / s['w']:.10f}  {sec:.0f} s", flush=True)
