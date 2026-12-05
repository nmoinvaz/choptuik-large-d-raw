"""Planted control, part 2 (#1196 step 4): the disc sums (order K = 300) equal hp's fields inside the radius, and a mutated coefficient does not.
Bars written before the run: sums at stored nodes with |t| <= 0.7 R: 1e-8; sums against the DOP853 marcher at |t| = 0.25 R: 1e-8, at 0.5 R: 1e-6
(the float64 recursion's hump terms carry ~5% noise, damped by s^k). A node beyond R (|t| in 1.3 R .. 2.5 R) must NOT agree (the series diverges there).
usage: planted_disc.py KEY MUTATE|none OUT.json"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import analysis as An  # noqa: E402
import disc as Dc  # noqa: E402
import states as St  # noqa: E402

key, mut, out = sys.argv[1], sys.argv[2], sys.argv[3]
mut = "" if mut == "none" else mut
S = St.load(key)
K = 300
BAR_NODE, BAR_025, BAR_05 = 1e-8, 1e-8, 1e-6


def relerr(a, b):
    return max(float(np.max(np.abs(x - y)) / np.max(np.abs(y))) for x, y in zip(a, b))


rows = []
fail = False
if key == "D4":  # nodes inside / beyond the radius
    for nd in S["nodes"]:
        if nd["x"] > 0.5:
            continue
        r, P = An.analyze(S, nd, K=K)  # unmutated analysis gives R and the scale
        R = r["head"]["R"]
        if r["flag_x0"]:
            continue
        lam = r["lam"]
        P = Dc.coeffs(S["D"], S["Delta"], nd, K, lam, mut)
        for nd2 in S["nodes"]:
            t = nd2["x"] - nd["x"]
            if t == 0 or abs(t) > 2.5 * R:
                continue
            s = t / lam
            with np.errstate(all="ignore"):
                fld = [Dc.horner(Y, s) for Y in P]
            e = relerr(fld, [nd2[q] for q in "pmac"])
            e = e if np.isfinite(e) else np.inf
            ratio = abs(t) / R
            kind = "inside" if ratio <= 0.7 else ("beyond" if ratio >= 1.3 else "edge")
            ok = (e <= BAR_NODE) if kind == "inside" else ((e > 1e-3) if kind == "beyond" else True)
            rows.append(dict(kind=kind, x_a=nd["x"], x_node=nd2["x"], R=R, t_over_R=ratio, err=e, ok=ok))
            print("  node disc x_a %.3f R %.3e -> node %.3f  |t|/R %.2f  %-6s rel err %.2e  %s" % (nd["x"], R, nd2["x"], ratio, kind, e, "ok" if ok else "FAIL"))
            if kind != "edge" and not ok and mut == "":
                fail = True
else:  # against the marcher, at the main discs
    for x in (0.005, 0.01, 0.02):
        nd = St.node_at(S, x)
        r, _ = An.analyze(S, nd, K=K)
        R, lam = r["head"]["R"], r["lam"]
        P = Dc.coeffs(S["D"], S["Delta"], nd, K, lam, mut)
        for f, bar in ((0.25, BAR_025), (0.5, BAR_05)):
            for sg in (+1, -1):
                t = sg * f * R
                x1 = x + t
                xs, Y, nf = S["mr"].march(nd, x1)
                ref = [Y[i * S["M"]:(i + 1) * S["M"], -1] for i in range(4)]
                fld = [Dc.horner(Yk, t / lam) for Yk in P]
                e = relerr(fld, ref)
                ok = e <= bar
                rows.append(dict(x_a=x, f=f, sign=sg, R=R, err=e, bar=bar, ok=ok))
                print("  disc x_a %.3f R %.3e  t = %+.2f R: rel err vs marcher %.2e (bar %.0e) %s" % (x, R, sg * f, e, bar, "ok" if ok else "FAIL"))
                if not ok and mut == "":
                    fail = True
anyfail = any(not r["ok"] for r in rows if r.get("kind") != "edge")
json.dump(dict(key=key, mutate=mut, rows=rows), open(out, "w"), indent=1)
if mut == "":
    print("RESULT %s unmutated: %s" % (key, "PASS" if not fail else "FAIL"))
    sys.exit(0 if not fail else 1)
else:
    caught = anyfail
    print("RESULT %s mutate=%s: %s" % (key, mut, "caught (some check fails the bar)" if caught else "NOT CAUGHT"))
    sys.exit(0 if caught else 1)
