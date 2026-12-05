"""C1: the march reproduces each stored next node (bar 1e-8 relative); --mutate=flip must exceed 1e-3. Writes c1.json."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import files1204 as F
import lib1204 as L

flip = "--mutate=flip" in sys.argv
rows = []
bad = 0
for which in ("H", "L"):
    for D, f in F.chain(which):
        t = time.time()
        r = L.sample_state(f, flip=flip)
        worst = max(s["err"] for s in r["seg"])
        ok = worst > 1e-3 if flip else worst <= 1e-8
        bad += not ok
        rows.append(dict(chain=which, D=D, M=r["M"], file=f.split("/")[-1], worst=worst, nseg=len(r["seg"]),
                         nwarn=r["nwarn"], sec=round(time.time() - t, 1)))
        print("%s D %.4f M %d worst %.2e nseg %d nwarn %d %.1fs %s" % (which, D, r["M"], worst, len(r["seg"]), r["nwarn"], rows[-1]["sec"], "ok" if ok else "FAIL"), flush=True)
for tag, f in F.nodeset():
    r = L.sample_state(f, flip=flip)
    worst = max(s["err"] for s in r["seg"])
    ok = worst > 1e-3 if flip else worst <= 1e-8
    bad += not ok
    rows.append(dict(chain="node", D=3.1, M=r["M"], file=f.split("/")[-1], worst=worst, nseg=len(r["seg"]), nwarn=r["nwarn"]))
    print("node %s worst %.2e %s" % (tag, worst, "ok" if ok else "FAIL"), flush=True)
json.dump(dict(mutate="flip" if flip else "", rows=rows, bad=bad), open("c1_flip.json" if flip else "c1.json", "w"), indent=1)
sys.exit(1 if bad else 0)
