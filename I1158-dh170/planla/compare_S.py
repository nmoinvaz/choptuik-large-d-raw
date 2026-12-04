#!/usr/bin/env python3
"""Criteria 1, 3 and 4 of README.md, numerically. For a centre JSON (real, or the planted one of mk_planted.py):
    exact   S of the float64 Dg formed in arb at 300 bits (the value plan_exact.py found)
    new     certify_M.py's plan path: S = la.inv(la.inv(D)[o, o])           (la.py flint mode)
    numpy   the same expression with np.linalg.inv                            (what --la=numpy runs)
    old     the expression before the change: Doo - (DoH inv(DHH)) DHo in numpy float64
    compare_S.py WORKTREE CENTRE.json [--target=a,b] [--printed=LOG] [--agree=1] [--mutate=old_as_new]
Exit 0 iff: new within 1e-8 of exact; old farther than 100 x new's distance (--agree=1, for M = 3: old and numpy mode within 1e-8 of exact instead); with --target, new within 1e-5 of the target and old
farther than 1e-2; with --printed, the log's printed S equals exact rounded to 3 decimals. --mutate=old_as_new puts the old
expression in the place of the new one: the checks must fail (exit 1)."""
import json
import re
import sys

import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 300
wt, centre = sys.argv[1], sys.argv[2]
opt = dict(a[2:].split("=", 1) for a in sys.argv[3:] if a.startswith("--") and "=" in a)
sys.path.insert(0, wt + "/solver/proof")
sys.argv = [sys.argv[0]]                      # la reads --la= from argv
import la  # noqa: E402

d = json.load(open(centre))
M = d["M"]
rec = d["history"][-1]
D = np.array([[float(arb(x).mid()) for x in r] for r in rec["Dg"]])
o, H = [0, 1], list(range(2, M + 1))
DHH, DHo, DoH, Doo = D[np.ix_(H, H)], D[np.ix_(H, o)], D[np.ix_(o, H)], D[np.ix_(o, o)]
sv = lambda S: np.linalg.svd(S, compute_uv=False)
blk = lambda r, c: arb_mat([[arb(float(D[i, j])) for j in c] for i in r])
Sx = blk(o, o) - blk(o, H) * blk(H, H).inv() * blk(H, o)
exact = sv(np.array([[float(Sx[i, j].mid()) for j in range(2)] for i in range(2)]))
old = sv(Doo - (DoH @ np.linalg.inv(DHH)) @ DHo)
new = sv(la.inv(la.inv(D)[np.ix_(o, o)]))
nump = sv(np.linalg.inv(np.linalg.inv(D)[np.ix_(o, o)]))
if opt.get("mutate") == "old_as_new":
    new = old
err = lambda v: float(np.abs(v - exact).max())
print(f"{centre}: M = {M}, la mode {la.MODE}")
print("| path | singular values | max distance from exact |")
print("|---|---|---|")
for n, v in (("exact (arb, 300 bits)", exact), ("new (la.inv of the inverse's outer block)", new),
             ("numpy mode of the new expression", nump), ("old (Doo - L DHo, float64)", old)):
    print(f"| {n} | {v[0]:.8f}, {v[1]:.8f} | {err(v):.2e} |")
ok = True
def check(label, cond):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + label)
check(f"new within 1e-8 of exact ({err(new):.1e})", err(new) < 1e-8)
if "agree" in opt:
    check(f"old and numpy mode within 1e-8 of exact ({err(old):.1e}, {err(nump):.1e}): the paths agree", max(err(old), err(nump)) < 1e-8)
else:
    check(f"old farther than 100 x new ({err(old):.1e} against {err(new):.1e})", err(old) > 100 * err(new))
if "target" in opt:
    t = np.array([float(x) for x in opt["target"].split(",")])
    et = lambda v: float(np.abs(v - t).max())
    check(f"new within 1e-5 of the planted target ({et(new):.1e})", et(new) < 1e-5)
    check(f"old farther than 1e-2 from the planted target ({et(old):.1e})", et(old) > 1e-2)
if "printed" in opt:
    m = re.search(r"Schur complement S singular values \[([0-9. ]+)\]", open(opt["printed"]).read())
    got = m.group(1).split() if m else None
    want = [f"{x:.3f}" for x in exact]
    check(f"{opt['printed']}: printed S {got} equals exact to 3 decimals {want}", got == want)
sys.exit(0 if ok else 1)
