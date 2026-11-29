"""#1119 (from ks_time.py): also saves the residual's parts (--out=PREFIX gives PREFIX_ks<ks>.npz) and prints the
peak resident memory.

#1098 far points: the wall time of form S's solver setup and of one residual against the Moebius series' order ks,
at one saved state (its values kept, the meta's ks replaced), to find where D 50000's ks-51000 gate residuals lose their
speed. For each ks: make_solver_s's seconds, then residual_s's in the given parts (8: octo-double, as ks_gate.py), with
HP_HORIZON_RELAXED as set in the environment.

    python3 ks_time.py STATE KS1,KS2,... [--threads 18] [--parts 8] [--kc 260] [--kfreeze K]

--kfreeze: the solver's kfreeze (the state's own by default; ks_gate.py uses 13, the full system).
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.getcwd())
import form_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
path, kss = pos[0], [int(k) for k in pos[1].split(",")]
thr, parts, kc = int(opt.get("threads", "18")), int(opt.get("parts", "8")), opt.get("kc")
kf = int(opt.get("kfreeze", "0"))  # 0: the state's own
z8, meta = load_o(path)
D = float(meta["D"])
print(f"{os.path.basename(path)}: D {D:g}, M {meta['M']}, {sum(len(g) - 1 for g in meta['segs'])} Taylor steps, "
      f"kc {kc or meta['kc']}, kfreeze {kf or meta.get('kfreeze', 3)}, a {meta.get('hmob')}, threads {thr}, "
      f"parts {parts}, "
      f"HP_HORIZON_RELAXED={os.environ.get('HP_HORIZON_RELAXED', '')}", flush=True)
for ks in kss:
    t0 = time.time()
    s = form_s.make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                             kc=int(kc or meta["kc"]), ks=ks, threads=thr, kfreeze=kf or int(meta.get("kfreeze", 3)),
                             segs=meta["segs"], mob=float(meta.get("hmob", 0.0) or 0.0))
    t1 = time.time()
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)])
    t2 = time.time()
    m = max(abs(float(v)) for v in np.asarray(F[0]))
    if opt.get("out"):
        np.savez(f"{opt['out']}_ks{ks}.npz", *[np.asarray(F[q]) for q in range(parts)])
    import resource
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"ks {ks}: setup {t1 - t0:.1f} s, residual {t2 - t1:.1f} s, max|F| (first part) {m:.3e}, "
          f"maxrss {rss:.0f} MB", flush=True)
