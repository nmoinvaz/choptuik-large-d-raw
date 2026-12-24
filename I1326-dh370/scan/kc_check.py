"""kc_check.py STATE...: max |F| of a form S state at kc 260, its own kc and twice its kc, same ks, z and Taylor segs
(quad-double residual, 4 parts); --mutate: 20 instead of twice its kc, must raise |F|"""
import os, sys
os.environ.update(HP_EXACT_RECIP="1", HP_EXACT_DMAT="1", HP_HORIZON_RELAXED="1", OPENBLAS_NUM_THREADS="1")
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from octo_corrector import load_o
import form_s as fs
mut = "--mutate" in sys.argv
for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), list(meta["nodes"])
    D = float(meta["D_str"]); kf = meta.get("kfreeze"); mob = float(meta.get("hmob", 0.0))
    z = [np.ascontiguousarray(q) for q in z8[:4]]
    kc0, ks = int(meta["kc"]), int(meta["ks"])
    res = []
    for kc in (260, kc0, 20 if mut else 2 * kc0):
        s = fs.make_solver_s(D, M, nodes, kt=meta.get("kt", 36), kc=kc, ks=ks, threads=2, kfreeze=kf, segs=meta["segs"], mob=mob)
        F = s.residual_s(z)
        res.append(float(np.abs(sum(np.asarray(f) for f in F)).max()))
    print(f"{path.split('scan/full/')[-1]}: nodes {nodes[:3]}.. kc {kc0}: |F| kc 260 {res[0]:.2e}; kc {kc0} {res[1]:.2e}; kc {20 if mut else 2 * kc0} {res[2]:.2e}", flush=True)
