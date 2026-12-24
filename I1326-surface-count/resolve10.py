#!/usr/bin/env python3
"""Area 10's leaves that wind by a phase step near 180 deg: bisect those edge steps until the step has a sign.
resolve10.py [--check] [--mutate=coarse] [--until=HH:MM]. The leaves stay those of the counted grid; only their
boundaries gain points (edge.jsonl). --check computes nothing. --mutate=coarse leaves edge.jsonl out: the check must
then fail. Exit 0 iff every leaf that winds has all its steps at most BIG deg."""
import cmath
import math
import os
import subprocess
import sys
import time

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
CODE = "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes"
sys.path.insert(0, CODE)
import gap_count as G  # noqa: E402

BIG = 170.0
MINLEN = 2e-4
GDIR = OUT + "/count/gap10"
OPT = ["--sa=0.1", "--sw=0.1", "--reach=1.5", "--rho=0.15", "--procs=6", "--cpu_limit=360", "--M=3", "--h_lin=1e30",
       "--prec=128", "--num_tol=1e-22", "--num_n=20"]


def wound(leaves, val):
    """the leaves that wind on val's edge points, and the midpoints of their steps above BIG"""
    ix = G.index(val)
    out, mids = [], set()
    for r in leaves:
        pts = G.boundary(ix, *r[:4])
        if not pts or r[8] == "INCOMPLETE":
            continue
        wd, big = G.winding(val, pts)
        if not wd:
            continue
        out.append((r, wd, big))
        for p, q in zip(pts, pts[1:] + pts[:1]):
            if abs(math.degrees(cmath.phase(val[q] / val[p]))) > BIG and max(abs(q[0] - p[0]), abs(q[1] - p[1])) > MINLEN:
                mids.add((G.r9((p[0] + q[0]) / 2), G.r9((p[1] + q[1]) / 2)))
    return out, mids


def main(argv):
    o = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "") for a in argv)
    _, val, why = G.read(GDIR + "/g_grid.jsonl")
    leaves = G.count(val, G.GAPS["10"], why)[0]
    edge = GDIR + "/edge.jsonl"
    coarse = o.get("mutate") == "coarse"
    tried = set()
    while True:
        both = dict(val)
        if not coarse:
            both.update(G.read(edge)[1])
        found, mids = wound(leaves, both)
        need = sorted(k for k in mids if k not in both and k not in tried)
        stop = time.strftime("%H:%M", time.gmtime()) >= o.get("until", "99:99")
        if "check" in o or coarse or not need or stop:
            break
        tried.update(need)
        with open(GDIR + "/edge.txt", "w") as fh:
            fh.writelines(f"{a},{w}\n" for a, w in need)
        print(f"{time.strftime('%H:%M:%S', time.gmtime())} {len(found)} leaves wind; {len(need)} edge midpoints", flush=True)
        subprocess.run([sys.executable, "-u", "third_zero.py", "points", f"--seed={GDIR}/g_grid.jsonl", f"--seed={edge}",
                        f"--grid={edge}", f"--list={GDIR}/edge.txt", f"--out={edge}", f"--dir={GDIR}/pts", *OPT],
                       cwd=CODE, check=False)
    print(f"{len(found)} leaves wind: A | w | winding | largest step, deg")
    for r, wd, big in sorted(found, key=lambda x: (x[0][2], x[0][0])):
        print(f"{r[0]:g}-{r[1]:g} | {r[2]:g}-{r[3]:g} | {wd:+d} | {big:.1f}")
    bad = [x for x in found if x[2] > BIG]
    note = " [mutated: coarse]" if coarse else ""
    print(f"RESOLVE {'PASS' if not bad else 'FAIL'}: {len(bad)} winding leaves with a step above {BIG:g} deg, winding "
          f"sum {sum(x[1] for x in found)}{note}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
