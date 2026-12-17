"""#1299: time form S's residual at a stored far-point state, for an A/B of the allocator's page size.

    python3 ab_res.py STATE [--ks K] [--threads 5] [--reps 1] [--parts 8]

Run from hp/. Prints, per repetition, the solver setup's and the residual's seconds, max|F| of the first part and
the sha256 of all parts, so that two arms can be checked for the same bits. Based on I1098-mac-a/tools/ks_time.py.
"""
import hashlib
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.getcwd())
import form_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

pos, opt, args = [], {}, sys.argv[1:]
while args:
    a = args.pop(0)
    if a.startswith("--"):
        k, eq, v = a[2:].partition("=")
        opt[k] = v if eq else args.pop(0)
    else:
        pos.append(a)
z8, meta = load_o(pos[0])
ks = int(opt.get("ks", meta["ks"]))
thr, parts, reps = int(opt.get("threads", "5")), int(opt.get("parts", "8")), int(opt.get("reps", "1"))
kf = int(meta.get("kfreeze", 3))
print(f"{os.path.basename(pos[0])}: D {meta['D']}, M {meta['M']}, {sum(len(g) - 1 for g in meta['segs'])} steps, "
      f"ks {ks} (stored {meta['ks']}), kfreeze {kf}, threads {thr}, parts {parts}, "
      f"GLIBC_TUNABLES={os.environ.get('GLIBC_TUNABLES', '')}", flush=True)
for r in range(reps):
    t0 = time.time()
    s = form_s.make_solver_s(float(meta["D"]), int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                             kc=int(meta["kc"]), ks=ks, threads=thr, kfreeze=kf, segs=meta["segs"],
                             mob=float(meta.get("hmob", 0.0) or 0.0))
    t1 = time.time()
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)])
    t2 = time.time()
    h = hashlib.sha256()
    for f in F:
        h.update(np.ascontiguousarray(np.asarray(f, dtype=np.float64)).tobytes())
    m = max(abs(float(v)) for v in np.asarray(F[0]))
    print(f"rep {r}: setup {t1 - t0:.2f} s, residual {t2 - t1:.2f} s, max|F| {m:.6e}, sha256 {h.hexdigest()[:16]}",
          flush=True)
