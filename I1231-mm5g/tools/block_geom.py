#!/usr/bin/env python3
"""Plan geometry and horizon data of planned states:  python block_geom.py STATE.npz [...] [--threads=2]
Per state: the plan's segments (nodes, steps per segment), block 2's x range and step count, Delta, and the horizon series'
low orders (first 3 orders, max |c| per order) with their change against the first state given."""
import sys
import numpy as np
from hpkernel import driver as drv
thr = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--threads=")), 2))
ref = None
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    zh, zl, m = drv.load(p)
    M = int(m["M"])
    s = drv.make_solver(m["D"], M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], segs=m["segs"], threads=thr)
    segs = m["segs"]
    flat = [float(x) for g in segs for x in g]
    print(p.split("/")[-1], "nodes", list(m["nodes"]), "segments", [len(g) - 1 for g in segs], "total steps", sum(len(g) - 1 for g in segs))
    # block k (1..K-1) is the k-th Taylor step: its x range is the k-th interval of the concatenated plan
    xs = [x for g in segs for x in g]
    print("  plan points (first 6):", [f"{x:.10g}" for x in xs[:6]], "last 3:", [f"{x:.10g}" for x in xs[-3:]])
    h, l = s.series(zh, zl, 1, True)
    c = np.abs((np.asarray(h) + np.asarray(l)).reshape(-1, 4, M)).max(axis=(1, 2))
    Dl = float(zh[-1]) + float(zl[-1])
    zz = np.asarray(zh) + np.asarray(zl)
    print("  Delta %.16f  horizon |c| orders 0-2: %s" % (float(zh[-1]), ["%.6e" % v for v in c[:3]]))
    cur = (zz, np.asarray(h) + np.asarray(l))
    sc = (1 - m["nodes"][-1]) / s.series_scale(1)
    cur = (zz, np.asarray(h) + np.asarray(l), sc)
    if ref is None:
        ref = cur
    else:
        n = min(len(cur[1]), len(ref[1])) // (4 * M) * 4 * M
        d = np.abs(cur[1][:n] - ref[1][:n]).reshape(-1, 4, M).max(axis=(1, 2)) * sc ** np.arange(n // (4 * M))
        v = np.abs(ref[1][:n]).reshape(-1, 4, M).max(axis=(1, 2)) * sc ** np.arange(n // (4 * M))
        print("  Delta change %.3e; max|dz| overall %.3e (L %d)" % (cur[0][-1] - ref[0][-1], np.abs(cur[0] - ref[0]).max(), len(zz)))
        print("  horizon terms |dc_n| x^n (and |c_n| x^n) at n = 0,10,50,100,150,200,249:",
              ["%.1e (%.1e)" % (d[k], v[k]) for k in (0, 10, 50, 100, 150, 200, 249) if k < len(d)])
