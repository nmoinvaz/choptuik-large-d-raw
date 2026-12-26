#!/usr/bin/env python3
"""chain.py OUT D a threads START: solves one D at M 17, 25, 33, 41, 49 (J 130), then the J 170 states, logging each solve to OUT/chain.jsonl"""
import json, math, os, re, subprocess, sys, time
from decimal import Decimal
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5low/solver/inner_conv")
import ladder_n as L
from conv_v import revar
out, D, a, threads, start = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
B = "/home/nathan/Source/out-1326s5low/bin/"
os.makedirs(out, exist_ok=True)
def load(p, M, J):
    M0, J0, a0, w, Y, Z = L.read(p)
    if a != a0: Y, Z = revar(Y, a0, a, J), revar(Z, a0, a, J)
    return w, L.fit(Y, M, J), L.fit(Z, M, J)
def solve(src, M, J):
    dst = f"{out}/D{D}_M{M}_J{J}_a{a:g}.txt"
    if os.path.exists(dst): return dst
    g = load(src, M, J); L.write(dst + ".in", M, J, a, *g)
    for exe in ("ladder_newton_il3", "ladder_newton_il4"):
        t = time.time()
        r = subprocess.run(["/usr/bin/time", "-f", "MAXRSS %M", "nice", "-n", "12", B + exe, dst + ".in", dst + ".part", str(Decimal(D) - 2), "0", threads, "20"], capture_output=True, text=True)
        sec = time.time() - t
        with open(f"{out}/solver.log", "a") as f: f.write(f"== D {D} M {M} J {J} a {a:g} {exe}: exit {r.returncode}, {sec:.0f} s\n{r.stdout}{r.stderr}")
        if r.returncode == 0: break
    rec = dict(D=D, M=M, J=J, a=a, exe=exe, exit=r.returncode, seconds=round(sec), steps=len(re.findall(r"^it ", r.stdout, re.M)), rss_mb=int(re.search(r"MAXRSS (\d+)", r.stderr)[1]) // 1024)
    if r.returncode == 0:
        os.replace(dst + ".part", dst); os.remove(dst + ".in")
        _, _, _, w, Y, _ = L.read(dst); rec.update(omega=w, Delta=2 * math.pi / w, last=r.stdout.strip().splitlines()[-1])
    with open(f"{out}/chain.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")
    print(rec, flush=True)
    if r.returncode: sys.exit(1)
    return dst
s = start
for M in (17, 25, 33): s = solve(s, M, 130)
s33 = s
s41 = solve(s33, 41, 130); s49 = solve(s41, 49, 130)
solve(s33, 33, 170); solve(s41, 41, 170); solve(s49, 49, 170)
