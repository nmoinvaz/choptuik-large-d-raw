"""Map of r_1 at M = $MM (default 5) on a grid of fixed (A, w), each point a hier_nb --fixA solve of levels 3 and 5 at radius 0.15, started
from the inner unknowns of its nearest solved neighbour (breadth-first from the grid point nearest the start), 4 at a time.

    python3 grid5.py TAG A0 A1 NA W0 W1 NW ASTART WSTART B3,C3,B5,C5 [--seed=FILE]

Writes TAG_grid.jsonl, one line per point. Then:
    python3 grid5.py read TAG [--box=I0,I1,J0,J1]   winding of r_1's phase around each cell and around the box; linear fit of r_1 over the
                                   points (la.lstsq), its zero, and the fit's residual against the points.
"""
import itertools
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.expanduser("~/venv-i1021nb/bin/python")
IS = os.path.expanduser("~/Source/choptuik-large-d/solver/inner_stokes")
MM = int(os.environ.get("MM", "5"))
XI1 = os.environ.get("XI1", "0.15")
R3_OK = 0.1


def solve(tag, a, w, x, seed, n):
    log = os.path.join(HERE, "fx", f"{tag}_g{n:04d}.log")
    pre = ["--pretune"] if len(x.split(",")) < MM - 1 else []
    cmd = [PY, "-u", "hier_nb.py", str(MM), f"{a:.12f}", f"{w:.12f}", "--fixA", f"--x={x}", *seed, f"--xi1={XI1}",
           *pre, "--schur", "--floor", "--procs", "1", "--verbose=1"]
    t0 = time.time()
    try:
        r = subprocess.run(["nice", "-n", "10", *cmd], cwd=IS, capture_output=True, text=True, timeout=600)
        txt = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        txt = "TIMEOUT"
    open(log, "w").write(txt)
    m = re.search(rf"FIXED-A M {MM}: .*r_1 ([-+][0-9.]+e[-+][0-9]+)([-+][0-9.]+e[-+][0-9]+)i", txt)
    r3 = re.findall(r"F_3/F_1 .* r_3 ([0-9.e+-]+)", txt)
    r5 = re.findall(rf"F_{MM}/F_1 .* r_{MM} ([0-9.e+-]+)", txt)
    fr = {k: float(v) for k, v in re.findall(r"F_([0-9]+)/F_1 = .*\|\.\| ([0-9.]+)", txt)}
    xs = re.findall(r"x \[([^\]]*)\]", txt)
    rec = {"A": a, "w": w, "sec": round(time.time() - t0, 1), "start_x": x}
    if m and xs and r3:
        rec.update(r1=[float(m[1]), float(m[2])], r3=float(r3[-1]), rtop=float(r5[-1]) if r5 else None, F_over_F1=fr,
                   x=",".join(s.strip() for s in xs[-1].split(",")[2:]))
    else:
        rec["fail"] = True
    return rec


def run(tag, a0, a1, na, w0, w1, nw, ast, wst, x0, seed):
    As = [a0 + (a1 - a0) * i / (na - 1) for i in range(na)]
    Ws = [w0 + (w1 - w0) * j / (nw - 1) for j in range(nw)]
    out = open(os.path.join(HERE, f"{tag}_grid.jsonl"), "a")
    i0 = min(range(na), key=lambda i: abs(As[i] - ast))
    j0 = min(range(nw), key=lambda j: abs(Ws[j] - wst))
    da, dw = (As[1] - As[0]) if na > 1 else 1.0, (Ws[1] - Ws[0]) if nw > 1 else 1.0
    good = {}          # (i, j) -> x
    tried = set()
    lock = threading.Lock()
    counter = itertools.count(1)

    def dist(p, q):
        return max(abs(p[0] - q[0]), abs(p[1] - q[1]))

    def start_for(p):
        if not good:
            return x0
        q = min(good, key=lambda q: (dist(p, q), abs(p[1] - q[1])))
        return good[q] if dist(p, q) <= 1 else None

    pool = ThreadPoolExecutor(4)
    pending = {}
    queue = [(i0, j0)]
    tried.add((i0, j0))
    while queue or pending:
        while queue and len(pending) < 4:
            p = queue.pop(0)
            x = start_for(p)
            if x is None:
                continue
            fut = pool.submit(solve, tag, As[p[0]], Ws[p[1]], x, seed, next(counter))
            pending[fut] = p
        if not pending:
            break
        done, _ = wait(pending, return_when=FIRST_COMPLETED)
        for fut in done:
            p = pending.pop(fut)
            rec = fut.result()
            rec.update(i=p[0], j=p[1])
            with lock:
                out.write(json.dumps(rec) + "\n"); out.flush()
            ok = not rec.get("fail") and rec["r3"] < R3_OK
            print(f"{tag} ({p[0]},{p[1]}) A {As[p[0]]:.5f} w {Ws[p[1]]:.5f} "
                  + (f"|r1| {abs(complex(*rec['r1'])):.3e} r3 {rec['r3']:.1e}" if not rec.get("fail") else "FAIL")
                  + f" {rec['sec']}s{'' if ok else '  (not used)'}", flush=True)
            if not ok:
                continue
            good[p] = rec["x"]
            for di, dj in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                q = (p[0] + di, p[1] + dj)
                if 0 <= q[0] < na and 0 <= q[1] < nw and q not in tried:
                    tried.add(q)
                    queue.append(q)
    print(f"{tag}: {len(good)} of {na * nw} points solved")


def read(tag, box=None):
    import cmath
    import math
    import numpy as np
    sys.path.insert(0, os.path.expanduser("~/Source/choptuik-large-d/solver/proof"))
    import la
    pts = {}
    for line in open(os.path.join(HERE, f"{tag}_grid.jsonl")):
        r = json.loads(line)
        if not r.get("fail") and r["r3"] < R3_OK:
            pts[(r["i"], r["j"])] = (r["A"], r["w"], complex(*r["r1"]))
    if box:
        i0, i1, j0, j1 = box
        pts = {(i - i0, j - j0): v for (i, j), v in pts.items() if i0 <= i <= i1 and j0 <= j <= j1}
        print(f"sub-box i {i0}-{i1}, j {j0}-{j1}")
    I = sorted({p[0] for p in pts}); J = sorted({p[1] for p in pts})

    def dphi(z1, z2):
        return (cmath.phase(z2) - cmath.phase(z1) + math.pi) % (2 * math.pi) - math.pi
    tot, cells, big = 0, 0, 0.0
    for i in I[:-1]:
        for j in J[:-1]:
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if not all(k in pts for k in c):
                continue
            cells += 1
            st = [dphi(pts[c[k]][2], pts[c[(k + 1) % 4]][2]) for k in range(4)]
            n = round(sum(st) / (2 * math.pi))
            big = max(big, max(abs(s) for s in st))
            if n:
                print(f"  cell A {pts[c[0]][0]:.4f}-{pts[c[1]][0]:.4f} w {pts[c[0]][1]:.4f}-{pts[c[3]][1]:.4f}: winding {n:+d}")
            tot += n
    # boundary of the full box, if every boundary point solved
    na, nw = max(I) + 1, max(J) + 1
    ring = [(i, 0) for i in range(na)] + [(na - 1, j) for j in range(1, nw)] + \
           [(i, nw - 1) for i in range(na - 2, -1, -1)] + [(0, j) for j in range(nw - 2, 0, -1)]
    if all(k in pts for k in ring):
        st = [dphi(pts[ring[k]][2], pts[ring[(k + 1) % len(ring)]][2]) for k in range(len(ring))]
        print(f"box boundary winding {round(sum(st) / (2 * math.pi)):+d} (largest step {max(map(abs, st)) * 180 / math.pi:.0f} deg)")
    else:
        print("box boundary incomplete")
    print(f"cells {cells}, cell windings sum {tot:+d}, largest edge step {big * 180 / math.pi:.0f} deg")
    # linear fit r_1 = c0 + cA (A - Am) + cw (w - wm), real and imaginary parts together
    P = list(pts.values())
    Am = sum(p[0] for p in P) / len(P); Wm = sum(p[1] for p in P) / len(P)
    X = np.array([[1.0, p[0] - Am, p[1] - Wm] for p in P])
    sol = []
    for part in (lambda z: z.real, lambda z: z.imag):
        y = np.array([part(p[2]) for p in P])
        c = la.lstsq(X, y)
        c = c.x
        sol.append(np.asarray(c, dtype=float))
    M = np.array([[sol[0][1], sol[0][2]], [sol[1][1], sol[1][2]]])
    d = la.dd_solve(M, -np.array([sol[0][0], sol[1][0]]))
    d = np.asarray(d, dtype=float)
    res = [abs(complex(sol[0] @ X[k], sol[1] @ X[k]) - P[k][2]) for k in range(len(P))]
    scale = max(abs(p[2]) for p in P)
    print(f"linear fit over {len(P)} points: zero at A {Am + d[0]:.6f} w {Wm + d[1]:.6f}; fit residual max {max(res):.3e}, "
          f"rms {math.sqrt(sum(r * r for r in res) / len(res)):.3e}, largest |r_1| {scale:.3e}")


if __name__ == "__main__":
    if sys.argv[1] == "read":
        bx = [a for a in sys.argv[3:] if a.startswith("--box=")]
        read(sys.argv[2], [int(t) for t in bx[0].split("=")[1].split(",")] if bx else None)
    else:
        a = sys.argv[1:]
        seed = [s for s in a if s.startswith("--seed=")]
        a = [s for s in a if not s.startswith("--")]
        run(a[0], float(a[1]), float(a[2]), int(a[3]), float(a[4]), float(a[5]), int(a[6]), float(a[7]), float(a[8]),
            a[9], seed)
