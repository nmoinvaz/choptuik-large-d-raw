"""#1119 step 3: the allocation peak of single Jacobian columns of form S, to find which columns hold a horizon series
and what a thread costs when T of them run at once. hpkernel must be built with `--features memprof`.

    python3 ks_memcols.py STATE KS --scan [--step=1] [--threads=1] [--out=FILE]
        one jacobian_sub_s call per column (every STEP-th) at the given ks; prints the peak above the live bytes before
        the call and the seconds, and lists the heavy columns (peak above the midpoint between the smallest and the largest)
    python3 ks_memcols.py STATE KS1,KS2,... (--cols=N --heavy=SCANFILE | --colids=C1,C2,...) [--threads=T] [--out=PREFIX]
        one jacobian_sub_s call with the first N heavy columns of SCANFILE (at the same state) or with the columns
        C1,C2,..., at each ks: the peak and the table of allocations of at least 1 MiB at it, per size with the count
        and the distinct threads. jacobian_sub_s takes one tangent per column task; --tangents is not applied to it.

--cif=C: form_s.set_cols_in_flight(C), at most C horizon columns of the call in flight at once (#1119 step 4; default 0:
all at once). The columns of one call are then run in chunks of C, each chunk on the --threads pool.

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
flags = {a[2:] for a in sys.argv[1:] if a.startswith("--") and "=" not in a}
path, kss = pos[0], [int(k) for k in pos[1].split(",")]
thr, parts, kc = int(opt.get("threads", "1")), int(opt.get("parts", "8")), opt.get("kc")
kf = int(opt.get("kfreeze", "0"))
cif = int(opt.get("cif", "0"))
if cif:
    form_s.set_cols_in_flight(cif)
z8, meta = load_o(path)
D = float(meta["D"])
n = len(z8[0])
zz = [np.ascontiguousarray(z8[q]) for q in range(parts)]
rows = list(range(n))


def solver(ks):
    return form_s.make_solver_s(D, int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                                kc=int(kc or meta["kc"]), ks=ks, threads=thr, kfreeze=kf or int(meta.get("kfreeze", 3)),
                                segs=meta["segs"], mob=float(meta.get("hmob", 0.0) or 0.0))


def table(rep):
    peak, live, snap, dropped, sizes, tids = rep
    g = collections.defaultdict(lambda: [0, set()])
    for s, t in zip(sizes, tids):
        g[s][0] += 1
        g[s][1].add(t)
    rows_ = [{"size": s, "count": c, "threads": len(t)} for s, (c, t) in sorted(g.items(), reverse=True)]
    return {"peak": peak, "live": live, "snap_total": snap, "dropped": dropped,
            "big_bytes": sum(r["size"] * r["count"] for r in rows_), "groups": rows_}


print(f"{os.path.basename(path)}: D {D:g}, M {meta['M']}, n {n}, threads {thr}, parts {parts}, "
      f"HP_HORIZON_RELAXED={os.environ.get('HP_HORIZON_RELAXED', '')}, cols in flight {cif}", flush=True)
if "scan" in flags:
    ks, step = kss[0], int(opt.get("step", "1"))
    s = solver(ks)
    out = []
    for c in range(0, n, step):
        hpkernel.memprof_reset()
        base = hpkernel.memprof_report()[1]
        t0 = time.time()
        s.jacobian_sub_s(zz, rows, [c])
        sec = time.time() - t0
        peak = hpkernel.memprof_report()[0]
        out.append({"col": c, "above_mb": (peak - base) / 2**20, "s": sec})
    lo, hi = min(r["above_mb"] for r in out), max(r["above_mb"] for r in out)
    mid = (lo + hi) / 2
    heavy = [r["col"] for r in out if r["above_mb"] > mid]
    print(f"ks {ks}: {len(out)} columns, peak above live {lo:.1f} to {hi:.1f} MiB; {len(heavy)} above {mid:.1f} MiB: "
          f"{heavy[:8]}{'...' if len(heavy) > 8 else ''}", flush=True)
    if opt.get("out"):
        json.dump({"state": os.path.basename(path), "ks": ks, "n": n, "threads": thr, "cols": out, "heavy": heavy},
                  open(opt["out"], "w"), indent=1)
else:
    if "colids" in opt:
        cols = [int(c) for c in opt["colids"].split(",")]
    else:
        heavy = json.load(open(opt["heavy"]))["heavy"]
        ncol = int(opt.get("cols", str(thr)))
        cols = heavy[:ncol]
    for ks in kss:
        s = solver(ks)
        hpkernel.memprof_reset()
        t0 = time.time()
        s.jacobian_sub_s(zz, rows, cols)
        sec = time.time() - t0
        t = table(hpkernel.memprof_report())
        rss = maxrss_mb()
        print(f"ks {ks}: {len(cols)} columns on {thr} thread(s): {sec:.1f} s, peak {t['peak'] / 2**20:.0f} MiB, maxrss "
              f"{rss:.0f} MB, {t['big_bytes'] / 2**20:.0f} MiB in allocations of >= 1 MiB at the snapshot", flush=True)
        for r in t["groups"][:16]:
            print(f"    {r['size'] / 2**20:10.2f} MiB x {r['count']:4d} on {r['threads']:3d} thread(s)", flush=True)
        if opt.get("out"):
            json.dump({"state": os.path.basename(path), "ks": ks, "threads": thr, "cif": cif, "parts": parts, "cols": cols, "seconds": sec,
                       "maxrss_mb": rss, "table": t}, open(f"{opt['out']}_ks{ks}_t{thr}.json", "w"), indent=1)
