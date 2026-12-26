# low.py SOL: solution 8 or 9 at D 50 and 46: the polynomial carried down, then two M, two J and a second a
import csv, glob, math, os, sys
import numpy as np
from decimal import Decimal
import ladder_low as W, ladder_n as L
N = os.environ["N"]; sol = sys.argv[1]; out = f"{N}/low89/s{sol}"; os.makedirs(out, exist_ok=True)
R = list(csv.DictReader(open(f"{N}/nodes_{'eight' if sol == '8' else 'nine'}.csv"))); nodes = [r for r in R if r["kind"] == "node"]
def poly(pts, x): return sum(f * math.prod((x - v) / (u - v) for v, _ in pts if v != u) for u, f in pts)
P = [(W.x_of(r["D"]), float(r["Delta"])) for r in nodes]; low4 = sorted(P, reverse=True)[:4]
M1, M2 = (49, 57) if sol == "8" else (57, 65)
def step(a, b): return float(Decimal(2 * np.pi / b["w"]) * (a["wd"] - b["wd"]) / a["wd"])
def run(D, start, M, J, a):
    base = f"{out}/s{sol}_D{D}_M{M}_J{J}_a{a:g}"; t = W.shape(start, M, J, a); L.write(base + ".in", M, J, a, t["w"], t["Y"], t["Z"])
    rc, line, sec = L.solve(base + ".in", base + ".npz", D, W.EXE)
    if rc: raise SystemExit(f"solution {sol} D {D} M {M} J {J} a {a:g}: no solve: {line[-300:]}")
    os.remove(base + ".in"); s = W.load(base + ".txt"); print(f"solution {sol} D {D} M {M} J {J} a {a:g}: Delta {2 * np.pi / s['w']:.12f}  {sec:.0f} s", flush=True); return s
def node(D):
    r = next(r for r in nodes if r["D"] == D); return W.load(glob.glob(f"{N}/nodes/s{sol}*/s{sol}_D{D}_M{r['M']}_J{r['J']}_a{float(r['a']):g}.txt")[0])
done = [(W.x_of(D), W.shape(node(D), 33, 250, node(D)["a"])) for D in ("67.2623", "60.6557", "57.1163", "56")]
for D in ("53", "50", "48", "46"):
    x = W.x_of(D); g = W.guess(done, x); walk = f"{N}/low/w9/s9_D{D}_M25_J210_a0.028.txt"
    if sol == "9" and os.path.exists(walk): g = W.load(walk)
    s = run(D, g, 33, 250, g["a"]); done.append((x, s))
    if D not in ("50", "46"): continue
    two, all_ = poly(low4, x), poly(P, x); print(f"solution {sol} D {D}: the polynomial from D 56 carried down gives {two:.9f} (4 lowest nodes), {all_:.9f} (all 12); M 33 is {2 * np.pi / s['w']:.9f}", flush=True)
    a = s["a"]; s1 = run(D, s, M1, 300, a); s2 = run(D, s1, M2, 300, a); s3 = run(D, s2, M2, 340, a); s4 = run(D, s3, M2, 340, a + 0.002)
    row = f"{sol},{D},{2 * np.pi / s3['w']:.12f},{M2},340,{a:g},{step(s1, s2):+.1e},{step(s2, s3):+.1e},{step(s3, s4):+.1e},{two:.9f},{all_:.9f}"
    with open(f"{out}/low.csv", "a") as f: f.write(row + "\n")
    print("ROW", row, flush=True)
print("DONE", flush=True)
