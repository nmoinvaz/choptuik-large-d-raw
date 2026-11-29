"""#1124: one octo-double residual of a saved state at a given ks, timed and hashed.

    python3 resid_run.py STATE KS --threads=N [--parts=8] [--out=PREFIX]

Prints the state's header, then one RESULT line (JSON): setup and residual wall seconds, user and system CPU of the
process, peak RSS in MiB, max|F| of the first part, and the sha256 of each part's bytes (the bit hash). With --out
the parts are saved to PREFIX_ks<ks>.npz. Run from hp/ (it imports form_s and octo_corrector from the working
directory); hpkernel comes from PYTHONPATH.
"""
import hashlib
import json
import os
import resource
import sys
import time

import numpy as np

sys.path.insert(0, os.getcwd())
import form_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
path, ks = pos[0], int(pos[1])
thr, parts = int(opt.get("threads", "8")), int(opt.get("parts", "8"))
z8, meta = load_o(path)
D = float(meta["D"])
print(f"{os.path.basename(path)}: D {D:g}, M {meta['M']}, {sum(len(g) - 1 for g in meta['segs'])} Taylor steps, "
      f"kc {meta['kc']}, kfreeze {meta.get('kfreeze', 3)}, a {meta.get('hmob')}, threads {thr}, parts {parts}, "
      f"HP_HORIZON_RELAXED={os.environ.get('HP_HORIZON_RELAXED', '')}", flush=True)
t0 = time.time()
s = form_s.make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)), kc=int(meta["kc"]), ks=ks,
                         threads=thr, kfreeze=int(meta.get("kfreeze", 3)), segs=meta["segs"],
                         mob=float(meta.get("hmob", 0.0) or 0.0))
t1 = time.time()
r0 = resource.getrusage(resource.RUSAGE_SELF)
F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)])
t2 = time.time()
r1 = resource.getrusage(resource.RUSAGE_SELF)
arr = [np.ascontiguousarray(np.asarray(F[q])) for q in range(parts)]
if opt.get("out"):
    np.savez(f"{opt['out']}_ks{ks}.npz", *arr)
res = dict(ks=ks, threads=thr, setup_s=round(t1 - t0, 2), residual_s=round(t2 - t1, 2),
           user_s=round(r1.ru_utime - r0.ru_utime, 2), sys_s=round(r1.ru_stime - r0.ru_stime, 2),
           maxrss_mib=round(r1.ru_maxrss / 1024), maxF=max(abs(float(v)) for v in arr[0]),
           sha256=[hashlib.sha256(a.tobytes()).hexdigest()[:16] for a in arr])
print("RESULT " + json.dumps(res), flush=True)
