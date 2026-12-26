#!/usr/bin/env python3
"""nodes2.py: one solve per node of solution 8, at (M 41, J 170; J 210 below D 80), started from the polynomial through the four nearest states.

    nodes2.py OUT D[:extra]... [--M=41] [--poolglob=GLOB,...]
Each D not yet in OUT/nodes.csv is claimed (OUT/claims/D), solved, and written: solution,D,kind,Delta,M,J,a,M_step,J_step,seconds.  extra=M49 adds a solve at M 49 (OUT/msteps.csv); extra=M33 adds a solve at M 33
from the state just solved, for M_step.  Kind is held for 300, 74 and 63, else node."""
import glob, os, re, sys, time
os.environ.setdefault("LADDER_THREADS", "1")
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s8/solver/inner_conv")
import numpy as np
import ladder_low as W
W.EXE = "/home/nathan/Source/out-1326s8/bin/ladder_newton_e"
HELD = {"300", "74", "63"}
O = "/home/nathan/Source/out-1326s8"


def pool(out):
    best = {}
    for d in [f"{O}/walk", f"{O}/grid_inf", f"{O}/grid_56", out] + glob.glob(f"{O}/nodes_hi_p*"):
        for p in glob.glob(f"{d}/s8_D*_M*_J*.txt"):
            m = re.search(r"_D([0-9.]+|inf)_M(\d+)_J(\d+)", p)
            if not m or "rejected" in p: continue
            x = W.x_of(m[1]); key = (int(m[2]) >= 33, int(m[3]) >= 170, int(m[2]), int(m[3]))
            if x not in best or key > best[x][0]: best[x] = (key, p)
    return {x: p for x, (k, p) in best.items()}


def main():
    a = [v for v in sys.argv[1:] if not v.startswith("--")]; kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--"))
    out = os.path.abspath(a[0]); os.makedirs(f"{out}/claims", exist_ok=True); M = int(kw.get("M", 41)); A = 0.02956963027449125
    for item in a[1:]:
        D, _, extra = item.partition(":")
        done = {l.split(",")[1] for l in open(f"{out}/nodes.csv")} if os.path.exists(f"{out}/nodes.csv") else set()
        if D in done: continue
        try: os.mkdir(f"{out}/claims/{D}")
        except FileExistsError: continue
        x = W.x_of(D); J = 210 if x > 1 / 78 else 170
        known = pool(out); near = sorted(sorted(known, key=lambda u: abs(u - x))[:4])
        g = W.guess([(u, W.shape(W.load(known[u]), M, J, A)) for u in near], x)
        t = time.time(); s = W.solve(out, "8", x, W.shape(g, M, J, A)); sec = time.time() - t
        if s is None: print(f"D {D}: no node", flush=True); continue
        delta = 2 * np.pi / s["w"]; dM = ""
        if extra == "M33":
            t = time.time(); s2 = W.solve(out, "8", x, W.shape(s, 33, J, A)); sec += time.time() - t
            if s2 is not None: dM = f"{abs(2 * np.pi / s2['w'] - delta):.1e}"
        if extra == "M49":
            t = time.time(); s3 = W.solve(out, "8", x, W.shape(s, 49, J, A)); sec3 = time.time() - t
            if s3 is not None:
                step = 2 * np.pi / s3["w"] - delta
                with open(f"{out}/msteps.csv", "a") as f: f.write(f"8,{D},41,49,{J},{delta:.12f},{2 * np.pi / s3['w']:.12f},{step:+.2e},{sec3:.0f}\n")
                print(f"solution 8 D {D}: M 41 to 49 step {step:+.2e}  {sec3:.0f} s", flush=True)
        with open(f"{out}/nodes.csv", "a") as f: f.write(f"8,{D},{'held' if D in HELD else 'node'},{delta:.12f},{M},{J},{A:g},{dM},,{sec:.0f}\n")
        print(f"solution 8 D {D}: Delta {delta:.12f}  M {M} J {J}  M step {dM or '-'}  {sec:.0f} s  guess from {[round(2 + 1 / u, 4) if u else 'inf' for u in near]}", flush=True)


if __name__ == "__main__":
    main()
