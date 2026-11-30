"""#1119 step 3: SHA-256 of one octo-double residual of form S and, with --jac=N, of its Jacobian in N parts (2, 4 or 8),
at a saved state with the meta's ks replaced. Two builds that differ only in their memory use must print the same hashes;
--mutate=N runs form S's control N (form_s.rs FS_MUT_ZREC is 53: z's recurrence scaled by 1 + 2^-60), which must change
them. --out=FILE writes the lines as JSON for compare_bits.py.

    python3 ks_bits.py STATE KS1,KS2,... [--threads=4] [--parts=8] [--jac=N] [--tangents=T] [--cols=C1,C2] [--mutate=N] [--kc=K]
                       [--kfreeze=K] [--cif=C] [--out=FILE]

--cif=C: form_s.set_cols_in_flight(C), at most C horizon columns of the Jacobian at once (#1119 step 4; the
hashes must not change).
Flags are --key=value only.
"""
import hashlib
import json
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
thr, parts, kc = int(opt.get("threads", "4")), int(opt.get("parts", "8")), opt.get("kc")
kf, jac, mut = int(opt.get("kfreeze", "0")), int(opt.get("jac", "0")), int(opt.get("mutate", "0"))
tang = opt.get("tangents")
cif = int(opt.get("cif", "0"))
form_s.set_cols_in_flight(cif)
cols = [int(c) for c in opt["cols"].split(",")] if "cols" in opt else []
z8, meta = load_o(path)
D = float(meta["D"])


def sha(a):
    return hashlib.sha256(np.ascontiguousarray(np.asarray(a, dtype=np.float64)).tobytes()).hexdigest()


rows = []
for ks in kss:
    s = form_s.make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                             kc=int(kc or meta["kc"]), ks=ks, threads=thr, kfreeze=kf or int(meta.get("kfreeze", 3)),
                             segs=meta["segs"], mob=float(meta.get("hmob", 0.0) or 0.0))
    t0 = time.time()
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)], mut)
    row = {"state": os.path.basename(path), "D": D, "ks": ks, "threads": thr, "mutate": mut,
           "relaxed": os.environ.get("HP_HORIZON_RELAXED", ""), "cif": cif,
           "F": [sha(F[q]) for q in range(len(F))], "F_s": round(time.time() - t0, 2),
           "F_len": int(np.asarray(F[0]).size)}
    if jac:
        t1 = time.time()
        zz = [np.ascontiguousarray(z8[q]) for q in range(jac)]
        J = s.jacobian_s(zz, mut) if tang is None else s.jacobian_s(zz, mut, int(tang))
        row.update(J=[sha(J[q]) for q in range(len(J))], J_s=round(time.time() - t1, 2), J_shape=list(np.asarray(J[0]).shape),
                   tangents=tang)
    if cols:
        t2 = time.time()
        zz = [np.ascontiguousarray(z8[q]) for q in range(parts)]
        JC = s.jacobian_sub_s(zz, list(range(len(z8[0]))), cols, mut)
        row.update(JC=[sha(p) for p in JC], JC_s=round(time.time() - t2, 2), cols=cols)
    print(json.dumps(row), flush=True)
    rows.append(row)
if opt.get("out"):
    with open(opt["out"], "w") as f:
        json.dump(rows, f, indent=1)
