#!/usr/bin/env python3
"""#1153 D 3.0145 desk work (t5, 10 Dec 14:27 UTC): per-block residual, per-segment plan, predictor curvature per block, for the
build starts of D 3.0145 and D 3.0150. No Newton call.
    ~/Source/venv-1153/bin/python3 desk_blocks.py [--mutate lin]
Reads the F of jac_diag --blocks_only (desk/db_*_F.npz) and the states. Checks (each must be able to fail): the segments' steps sum
to the state's tilted steps in the valley segment, and the Lagrange parabola through the three states reproduces the stored predicted
state's unknowns to 1e-12 of their largest; --mutate lin predicts linearly and must fail the second."""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NH = os.path.join(HERE, "..")
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1153-nh/hp"))
from near_null import layout  # noqa: E402

M, K = 320, 21
MUT = "--mutate" in sys.argv and sys.argv[sys.argv.index("--mutate") + 1]
CASES = [
    ("3.0145", os.path.join(HERE, "nh3145s_D3.0145_M320.npz"), os.path.join(HERE, "desk/db_nh3145s_D3.0145_M320_D3.0145_M320_F.npz"),
     [(3.0150, os.path.join(NH, "D3.015/nh3150r_D3.0150_M320.npz")), (3.0155, os.path.join(NH, "nhr_D3.0155_M320.npz")),
      (3.0160, os.path.join(NH, "nhr_D3.0160_M320.npz"))]),
    ("3.0150", os.path.join(NH, "D3.015/nh3150s_D3.0150_M320.npz"), os.path.join(HERE, "desk/db_nh3150s_D3.0150_M320_D3.0150_M320_F.npz"),
     [(3.0155, os.path.join(NH, "nhr_D3.0155_M320.npz")), (3.0160, os.path.join(NH, "nhr_D3.0160_M320.npz")),
      (3.0170, os.path.join(NH, "nhr_D3.0170_M320.npz"))]),
]


def state(p):
    z = np.load(p, allow_pickle=True)
    return z["zh"], json.loads(str(z["meta"]))


def xr(nodes, b):
    return f"(0, {nodes[0]:.3g}]" if b == 0 else "horizon (> %.3g)" % nodes[-1] if b == K else f"[{nodes[b - 1]:.3g}, {nodes[b]:.3g}]"


def lagrange(D, pts):
    w = [np.prod([(D - Dj) / (Di - Dj) for Dj, _ in pts if Dj != Di]) for Di, _ in pts]
    return sum(wi * z for wi, (_, z) in zip(w, pts))


out, ok = [], True
res = {}
for tag, sp, fp, Zs in CASES:
    zs, m = state(sp)
    D, nodes = m["D"], m["nodes"]
    F = np.load(fp)["Fh"] + np.load(fp)["Fl"]
    out.append(f"\n## D {tag}: start |F| = {np.abs(F).max():.4g}\n")
    out += ["Residual by block (max |F| over p, m, a, c; the phase row is the last entry):", "",
            "| block | x range | max abs F | p | m | a | c |", "|---|---|---|---|---|---|---|"]
    rows = []
    for b in range(K + 1):
        blk = F[b * 4 * M:(b + 1) * 4 * M].reshape(4, M)
        name = "centre series" if b == 0 else "horizon series" if b == K else f"node {b - 1} -> {b}"
        rows.append((np.abs(blk).max(), b, name, [np.abs(f).max() for f in blk]))
    for mx, b, name, fm in rows:
        out.append(f"| {b} {name} | {xr(nodes, b)} | {mx:.3e} | " + " | ".join(f"{v:.2e}" for v in fm) + " |")
    out.append(f"| phase row | | {abs(F[-1]):.3e} | | | | |")
    # plan per segment
    segs = m["segs"]
    n = [len(s) - 1 for s in segs]
    v = n[6]
    log = open(os.path.join(os.path.dirname(sp), os.path.basename(sp).replace(".npz", ".log"))).read()
    good = v == int(re.search(r"state: (\d+) tilted steps", log).group(1)) if "state: " in log and re.search(r"state: (\d+) tilted", log) else v == int(re.search(r"(\d+) tilted steps", log).group(1))
    ok &= good
    res[tag] = n
    out += ["", f"Plan (tilted steps per segment, node b -> b+1; the valley segment is 6 -> 7): {n}, sum {sum(n)}; valley segment {v} steps"
            f" (check against the state log's tilted steps: {'pass' if good else 'FAIL'})."]
    # predictor
    pts = [(Dj, state(p)[0]) for Dj, p in Zs]
    zq = lagrange(D, pts)
    zl = lagrange(D, pts[:2])
    if MUT == "lin":
        zq = zl
    z0 = state(sp)[0]
    err = np.abs(zq - z0).max() / np.abs(z0).max()
    rep = err < 1e-12
    ok &= rep
    out += ["", f"Predictor: Lagrange parabola through {[p[0] for p in pts]} reproduces the stored state to {err:.2e} of its largest unknown ({'pass' if rep else 'FAIL'}).",
            "", "Unknown blocks: max |parabola - line through the first two| (the curvature the parabola used) and max |parabola - Z1| (the whole step), by node:", "",
            "| unknown block | x | curvature term | step from Z1 | block max | curvature / block max |", "|---|---|---|---|---|---|"]
    z1 = pts[0][1]
    by = {}
    for name, start, par in layout(M, K):
        node = name.split(".")[0]
        sl = slice(start, start + M)
        c, s, mxv = np.abs(zq[sl] - zl[sl]).max(), np.abs(zq[sl] - z1[sl]).max(), np.abs(z0[sl]).max()
        a = by.setdefault(node, [0, 0, 0]); a[0] = max(a[0], c); a[1] = max(a[1], s); a[2] = max(a[2], mxv)
    for node, (c, s, mxv) in by.items():
        x = "" if not node.startswith("node") else f"{nodes[int(node[4:])]:.3g}"
        out.append(f"| {node} | {x} | {c:.3e} | {s:.3e} | {mxv:.3e} | {c / mxv if mxv else 0:.2e} |")
    out.append(f"| Delta | | {abs(zq[-1] - zl[-1]):.3e} | {abs(zq[-1] - z1[-1]):.3e} | {abs(z0[-1]):.4f} | |")
out += ["", f"Segment steps, 3.0145 minus 3.0150 (node b -> b+1): {[a - b for a, b in zip(res['3.0145'], res['3.0150'])]}"]
print("\n".join(out))
print("\nchecks:", "pass" if ok else "FAIL")
sys.exit(0 if ok else 1)
