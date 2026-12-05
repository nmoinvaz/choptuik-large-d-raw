"""Planted control, part 1 (#1196 step 4): chain my Taylor steps (order kt) along hp's stored plan (meta['segs']) from node b-1 to
node b and compare with the stored node b. Also the tolerance each step implies:  hp's planner takes h from the last two
coefficients, h = min((tol/e_{kt-1})^(1/(kt-1)), (tol/e_kt)^(1/kt), hmax), so tol_i = max(e_{kt-1} h^(kt-1), e_kt h^kt) must be one
number for a plan made with one tol (hp's low-D runs: 1e-30, notes/LOW_D.md).
usage: plan_check.py KEY OUT.json [--mutate=m] [--segs=i,j,...] [--bar=1e-9]"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import disc as Dc  # noqa: E402
import states as St  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
key, out = args[0], args[1]
mut = opt.get("mutate", "")
bar = float(opt.get("bar", "1e-9"))
S = St.load(key)
D, M, Delta = S["D"], S["M"], S["Delta"]
kt = int(S["meta"]["kt"])
segs = S["meta"]["segs"]
segs = json.loads(segs) if isinstance(segs, str) else segs
tilted = St.STATES[key][2]
which = [int(i) for i in opt["segs"].split(",")] if "segs" in opt else range(len(segs))
rows = []
for b in which:
    xs = segs[b]
    n0, n1 = S["nodes"][b], S["nodes"][b + 1]
    if abs(xs[0] - n0["x"]) > 1e-12 or abs(xs[-1] - n1["x"]) > 1e-12:
        print("segment %d: plan ends %g %g do not match nodes %g %g, skipped" % (b, xs[0], xs[-1], n0["x"], n1["x"]))
        continue
    in_band = tilted and abs(n0["x"] - 0.01) < 1e-12 and abs(n1["x"] - 0.02) < 1e-12
    st = dict(x=n0["x"], p=n0["p"], m=n0["m"], a=n0["a"], c=n0["c"])
    tols = []
    t0 = time.time()
    for i in range(len(xs) - 1):
        h = xs[i + 1] - xs[i]
        st["x"] = xs[i]
        P = Dc.coeffs(D, Delta, st, kt, abs(h), mut)
        N = [np.max(np.abs(Y), axis=1) for Y in P]
        Nk1 = max(n[kt - 1] for n in N)
        Nk = max(n[kt] for n in N)
        tols.append(max(Nk1, Nk))
        sgn = 1.0 if h > 0 else -1.0
        new = [Dc.horner(Y, sgn) for Y in P]
        st = dict(x=xs[i + 1], p=new[0], m=new[1], a=new[2], c=new[3])
    err = {q: float(np.max(np.abs(st[q] - n1[q])) / np.max(np.abs(n1[q]))) for q in "pmac"}
    worst = max(err.values())
    tols = np.array(tols[:-1] if len(tols) > 2 else tols)  # the last step is shortened to land on the node: its tol is smaller
    rows.append(dict(seg=b, x0=n0["x"], x1=n1["x"], steps=len(xs) - 1, err=err, worst=worst, in_band=bool(in_band), tol_min=float(tols.min()), tol_med=float(np.median(tols)),
                     tol_max=float(tols.max()), seconds=time.time() - t0))
    print("%s seg %2d %.6g -> %.6g steps %4d  worst rel err %.2e (p %.1e m %.1e a %.1e c %.1e)  implied tol min/med/max %.1e %.1e %.1e%s  [%.1fs]" % (
        key, b, n0["x"], n1["x"], len(xs) - 1, worst, err["p"], err["m"], err["a"], err["c"], tols.min(), np.median(tols), tols.max(),
        "  (tilted band: x-chart chain not meaningful)" if in_band else "", time.time() - t0), flush=True)
    json.dump(dict(key=key, mutate=mut, kt=kt, bar=bar, rows=rows), open(out, "w"), indent=1)
use = [r for r in rows if not r["in_band"]]
w = max(r["worst"] for r in use) if use else float("nan")
print("RESULT %s mutate=%s: worst chain error over %d segments %.2e (bar %.0e): %s" % (key, mut or "none", len(use), w, bar, "within bar" if w <= bar else "EXCEEDS bar"))
sys.exit(0 if (w <= bar) == (mut == "") else 1)  # control semantics: an unmutated run must pass, a mutated run must fail the bar
