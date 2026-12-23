"""resample_m.py STATE OUT M1: a form S state at M1 tau points (form_s.resample_s), plan redone as form_s.py regrid does"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
import mpmath as mp
from octo_corrector import load_o, save_o
import form_s as fs
path, out, M1 = sys.argv[1], sys.argv[2], int(sys.argv[3])
z8, meta = load_o(path)
M, nodes = int(meta["M"]), list(meta["nodes"]); K = len(nodes)
with mp.workdps(60):
    D = mp.mpf(meta["D_str"])
kw = dict(kt=int(meta.get("kt", 36)), kc=int(meta["kc"]), ks=int(meta["ks"]), threads=3)
mob, kf = float(meta.get("hmob", 0.0) or 0.0), meta.get("kfreeze", 13)
zn = fs.resample_s(z8, M, M1, K)
zA = fs.s_to_a(np.asarray(zn[0]) + np.asarray(zn[1]), float(D), M1, K, nodes)
segs = fs.make_solver(D, M1, nodes=nodes, kfreeze=kf, **kw).plan(np.ascontiguousarray(zA), np.zeros(len(zA)), 1e-40, 0.05)
segs = [list(map(float, g)) for g in segs]
b = fs.blocks_s(fs.make_solver_s(D, M1, nodes, segs=segs, mob=mob, kfreeze=kf, **kw).residual_s(zn), M1, K)
print("M", M, "->", M1, "max |F| per block", " ".join(f"{v:.1e}" for v in b), flush=True)
save_o(out, zn, dict(meta, M=M1, segs=segs, F=max(b), solved=False, source="resample_m.py", resampled_from=os.path.basename(path)))
