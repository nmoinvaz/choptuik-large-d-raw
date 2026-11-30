"""#1119 step 3 (from ks_resid.py): where one octo-double residual of form S keeps its memory.

hpkernel must be built with `--features memprof`. For each ks: the solver's setup, then one residual in the given
parts; after each, hpkernel.memprof_report()'s peak and its table of the allocations of at least 1 MiB live at the
peak, grouped by size with the number of allocations and of distinct threads. --out=PREFIX writes PREFIX_ks<ks>.json.

    python3 ks_mem.py STATE KS1,KS2,... [--threads=4] [--parts=8] [--jac=N] [--tangents=n] [--kc=260] [--kfreeze=K] [--out=PREFIX]

--jac=N (2, 4 or 8 parts, default 0 = none) adds form S's full Jacobian in that precision after the residual; with 8 parts
--tangents=n (1 or 2) sets the octo-double tangents per evaluation (the solver's default is 2); with 2 or 4 parts n is
1, 2, 4 or 8 (Dun<n>, Qun<n>; default 1; #1119 step 4, cut 2).
--cif=C: form_s.set_cols_in_flight(C), at most C horizon columns of the Jacobian at once (#1119 step 4; default 0: all).

Flags are --key=value only.
"""
import collections
import json
import os
import sys
import time

import numpy as np

try:
    import resource
except ImportError:  # Windows: the peak working set is logged by the driver
    resource = None


def maxrss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 if resource else -1.0


sys.path.insert(0, os.getcwd())
import hpkernel  # noqa: E402
import form_s  # noqa: E402
from octo_corrector import load_o  # noqa: E402

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
path, kss = pos[0], [int(k) for k in pos[1].split(",")]
thr, parts, kc = int(opt.get("threads", "4")), int(opt.get("parts", "8")), opt.get("kc")
kf = int(opt.get("kfreeze", "0"))
jac = int(opt.get("jac", "0"))
cif = int(opt.get("cif", "0"))
if cif:
    form_s.set_cols_in_flight(cif)
z8, meta = load_o(path)
D = float(meta["D"])


def table(rep):
    peak, live, snap, dropped, sizes, tids = rep
    g = collections.defaultdict(lambda: [0, set()])
    for s, t in zip(sizes, tids):
        g[s][0] += 1
        g[s][1].add(t)
    rows = [{"size": s, "count": c, "threads": len(t)} for s, (c, t) in sorted(g.items(), reverse=True)]
    big = sum(r["size"] * r["count"] for r in rows)
    return {"peak": peak, "live": live, "snap_total": snap, "dropped": dropped, "big_bytes": big, "groups": rows}


def show(name, t):
    print(f"  {name}: peak {t['peak'] / 2**20:.0f} MiB, at the snapshot {t['snap_total'] / 2**20:.0f} MiB of which "
          f"{t['big_bytes'] / 2**20:.0f} MiB in {sum(r['count'] for r in t['groups'])} allocations of >= 1 MiB "
          f"(dropped {t['dropped']})", flush=True)
    for r in t["groups"][:24]:
        print(f"    {r['size'] / 2**20:10.2f} MiB x {r['count']:4d} on {r['threads']:3d} thread(s)", flush=True)


print(f"{os.path.basename(path)}: D {D:g}, M {meta['M']}, kc {kc or meta['kc']}, threads {thr}, parts {parts}, "
      f"HP_HORIZON_RELAXED={os.environ.get('HP_HORIZON_RELAXED', '')}", flush=True)
for ks in kss:
    hpkernel.memprof_reset()
    t0 = time.time()
    s = form_s.make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                             kc=int(kc or meta["kc"]), ks=ks, threads=thr, kfreeze=kf or int(meta.get("kfreeze", 3)),
                             segs=meta["segs"], mob=float(meta.get("hmob", 0.0) or 0.0))
    t1 = time.time()
    setup = table(hpkernel.memprof_report())
    hpkernel.memprof_reset()
    F = s.residual_s([np.ascontiguousarray(z8[q]) for q in range(parts)])
    t2 = time.time()
    resid = table(hpkernel.memprof_report())
    rss = maxrss_mb()
    print(f"ks {ks}: setup {t1 - t0:.1f} s, residual {t2 - t1:.1f} s, maxrss {rss:.0f} MB", flush=True)
    show("setup", setup)
    show("residual", resid)
    jt = None
    if jac:
        if "tangents" in opt:
            s.set_octo_tangents(int(opt["tangents"]))
        hpkernel.memprof_reset()
        t3 = time.time()
        zz = [np.ascontiguousarray(z8[q]) for q in range(jac)]
        J = s.jacobian_s(zz, 0, int(opt["tangents"])) if jac < 8 and "tangents" in opt else s.jacobian_s(zz, 0)
        t4 = time.time()
        jt = table(hpkernel.memprof_report())
        del J
        rss = maxrss_mb()
        print(f"ks {ks}: jacobian ({jac} parts) {t4 - t3:.1f} s, maxrss {rss:.0f} MB", flush=True)
        show("jacobian", jt)
    if opt.get("out"):
        with open(f"{opt['out']}_ks{ks}.json", "w") as f:
            json.dump({"state": os.path.basename(path), "D": D, "M": int(meta["M"]), "ks": ks, "threads": thr, "cif": cif, "tangents": opt.get("tangents"), "jacobian_s": (t4 - t3) if jac else None,
                       "parts": parts, "setup_s": t1 - t0, "residual_s": t2 - t1, "maxrss_mb": rss,
                       "setup": setup, "residual": resid, "jac_parts": jac, "jacobian": jt, "norm_F0": float(max(abs(float(v)) for v in np.asarray(F[0])))},
                      f, indent=1)
