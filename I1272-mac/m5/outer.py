"""Damped Newton on (A, w) for r_1 = 0 at M = 5, each r_1 from a fixed-(A, w) hier_nb solve of levels 3 and 5
(--fixA, radius 0.15), the inner unknowns carried from the last accepted point. The step is capped so the nested
solves stay in their basin. Finite-difference Jacobian with steps HA, HW, both points in parallel.

    python3 outer.py TAG A W B3,C3,B5,C5 [--seed=FILE] [--mutate=flipw]

Stops when a step is below 1e-7 in both A and w, or when a fresh Jacobian's step cuts |r_1| by less than 10x while it
is below 1e-6 (floor), or after 30 iterations or 75 min. Writes TAG.jsonl (every evaluation) and prints each iteration.
--mutate=flipw flips the sign of the w column of the Jacobian (the control must then fail to converge).
"""
import json
import math
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.expanduser("~/venv-i1021nb/bin/python")
IS = os.path.expanduser("~/Source/choptuik-large-d/solver/inner_stokes")
HA, HW = 1e-4, 1e-4
CAP_A, CAP_W = 0.004, 0.002

tag, A, W, X = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
opts = dict(a.split("=", 1) for a in sys.argv[5:] if a.startswith("--") and "=" in a)
seed = [f"--seed={opts['--seed']}"] if "--seed" in opts else []
mutate = opts.get("--mutate", "")
out = open(os.path.join(HERE, f"{tag}.jsonl"), "a")
n_eval = 0


def ev(a, w, x):
    """r_1 and the solved inner x at fixed (a, w); None if the solve fails."""
    global n_eval
    n_eval += 1
    log = os.path.join(HERE, "fx", f"{tag}_{n_eval:03d}.log")
    cmd = [PY, "-u", "hier_nb.py", "5", f"{a:.12f}", f"{w:.12f}", "--fixA", f"--x={x}", *seed, "--xi1=0.15", "--schur",
           "--floor", "--procs", "1", "--verbose=1"]
    t0 = time.time()
    try:
        r = subprocess.run(["nice", "-n", "10", *cmd], cwd=IS, capture_output=True, text=True, timeout=600)
        txt = r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        txt = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        txt += "\nTIMEOUT"
    open(log, "w").write(txt)
    m = re.search(r"FIXED-A M 5: .*r_1 ([-+][0-9.]+e[-+][0-9]+)([-+][0-9.]+e[-+][0-9]+)i", txt)
    r3 = re.findall(r"F_3/F_1 .* r_3 ([0-9.e+-]+)", txt)
    r5 = re.findall(r"F_5/F_1 .* r_5 ([0-9.e+-]+)", txt)
    xs = re.findall(r"x \[([^\]]*)\]", txt)
    rec = {"tag": tag, "n": n_eval, "A": a, "w": w, "sec": round(time.time() - t0, 1)}
    if not (m and xs and r3):
        rec["fail"] = True
        out.write(json.dumps(rec) + "\n"); out.flush()
        return None
    xx = ",".join(s.strip() for s in xs[-1].split(",")[2:])
    rec.update(r1=[float(m[1]), float(m[2])], r3=float(r3[-1]), r5=float(r5[-1]) if r5 else None, x=xx)
    out.write(json.dumps(rec) + "\n"); out.flush()
    if rec["r3"] > 1e-1:
        return None
    return complex(float(m[1]), float(m[2])), xx


t_start = time.time()
c = ev(A, W, X)
if c is None:
    print("start evaluation failed"); sys.exit(1)
r, X = c
print(f"{tag} it 0: A {A:.9f} w {W:.9f} |r_1| {abs(r):.4e}", flush=True)
pool = ThreadPoolExecutor(2)
for it in range(1, 31):
    if time.time() - t_start > 4500:
        print("stop: 75 min"); break
    fa, fw = pool.submit(ev, A + HA, W, X), pool.submit(ev, A, W + HW, X)
    ca, cw = fa.result(), fw.result()
    if ca is None or cw is None:
        print("stop: a Jacobian evaluation failed"); break
    J = np.array([[(ca[0] - r).real / HA, (cw[0] - r).real / HW], [(ca[0] - r).imag / HA, (cw[0] - r).imag / HW]])
    if mutate == "flipw":
        J[:, 1] *= -1
    d = -np.linalg.solve(J, [r.real, r.imag])
    s = min(1.0, CAP_A / abs(d[0]) if d[0] else 1.0, CAP_W / abs(d[1]) if d[1] else 1.0)
    d = d * s
    acc = None
    for lam in (1.0, 0.5, 0.25, 0.125):
        c = ev(A + lam * d[0], W + lam * d[1], X)
        if c is not None and abs(c[0]) < (1 - 1e-4 * lam) * abs(r):
            acc = (lam, c)
            break
    if acc is None:
        print(f"stop: no decrease along the step (|d| {np.abs(d).max():.2e}) at |r_1| {abs(r):.4e}"); break
    lam, (rn, X) = acc
    A, W = A + lam * d[0], W + lam * d[1]
    cut = abs(r) / abs(rn)
    r = rn
    step = lam * np.abs(d).max()
    print(f"{tag} it {it}: A {A:.9f} w {W:.9f} |r_1| {abs(r):.4e} cut {cut:.2f} step {step:.2e} lam {lam} "
          f"capped {s < 1} [{time.time() - t_start:.0f} s, {n_eval} evals]", flush=True)
    if step < 1e-7:
        print("stop: step below 1e-7"); break
    if s >= 1 and lam == 1.0 and cut < 10 and step <= 1e-6:
        print("stop: floor (cut < 10 at a step below 1e-6)"); break
print(f"END {tag}: A {A:.9f} w {W:.9f} |r_1| {abs(r):.4e} x {X} [{time.time() - t_start:.0f} s, {n_eval} evals]")
