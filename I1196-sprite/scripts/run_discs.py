"""Step 1 and 2 of #1196: Taylor discs of hp's fields about real points x_a, one state.
usage: run_discs.py KEY OUT.json   (KEY in states.STATES; nice -n 10; ~2-4 min)"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import analysis as An  # noqa: E402
import states as St  # noqa: E402

key, out = sys.argv[1], sys.argv[2]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 300
S = St.load(key)
I = St.info(key)
D = S["D"]
LADDER = [1e-3, 5e-4, 3e-4, 2e-4, 1.5e-4]
rows = []


def add(tag, nd, how):
    t = time.time()
    r, P = An.analyze(S, nd, K=K)
    r.update(tag=tag, how=how, seconds=time.time() - t)
    r["R_at_xv"] = None
    rows.append(r)
    json.dump(dict(key=key, D=D, M=S["M"], info=I, rows=rows), open(out, "w"), indent=1, default=float)
    h = r["head"]
    print("%-14s x_a %.6f g %.3e | R %.4e (%s, %s) phi %.3f sign %.2f | R om/g %.3f | DS sup %.3e hankel %.3e LS3 %.3e | %.1fs" % (
        tag, nd["x"], r["g"], h["R"], h["field"], h["kind"], h["phi"], h["sign_fraction"], r["R_omega_over_g"], r["fields"]["all"]["ds_half"],
        r["hankel_ds"][1], r["fields"]["all"]["ls3"], r["seconds"]), flush=True)


# main points
for x in (0.005, 0.01, 0.02):
    nd = St.node_at(S, x)
    if nd is not None:
        add("node %g" % x, nd, "stored node")
    else:
        add("node %g" % x, St.march_to(S, x, base=0.01), "marched from 0.01 (DOP853)")
xv = I["xv"]
if not I["tilted"]:
    base = 0.1 if D == 4.0 else (0.02 if xv > 0.02 else 0.01)
    add("valley", St.march_to(S, xv, base=base), "marched from %g to x_v = %.6f (DOP853)" % (base, xv))
# ladders: the band's two sides, towards the valley (or the sonic patch)
if D < 3.5:
    for side, base, xmax in (("left", 0.01, 0.0199), ("right", 0.02, 0.0101)):
        for tgt in LADDER:
            nd = St.march_to_gap(S, tgt, base, xmax)
            if nd is None:
                print("%s ladder: gap %.1e not reached from %g" % (side, tgt, base), flush=True)
                continue
            add("%s gap %.1e" % (side, tgt), nd, "marched from %g until min c - x = %.1e" % (base, tgt))
