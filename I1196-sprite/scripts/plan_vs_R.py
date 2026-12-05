"""hp's stored plan step at x_a against the disc radius (float64, this report) and the model check of step 3. usage: plan_vs_R.py OUT.md"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import states as St  # noqa: E402

L = ["| D | x_a | hp plan step h at x_a (kt = 36) | R (float64, two-term) | h / R | R·ω/g | model check of step 3: 1 − (η_valid/η₀)² | measured min \\|x − c\\|/g |", "|---|---|---|---|---|---|---|---|"]
for key in ["D3.1", "D3.05", "D3.045", "D3.0425", "D3.04"]:
    S = St.load(key)
    segs = S["meta"]["segs"]
    segs = json.loads(segs) if isinstance(segs, str) else segs
    pts = np.array(sorted({x for sg in segs for x in sg}))
    J = json.load(open("results/discs_%s.json" % key))
    C = {r["tag"]: r for r in json.load(open("results/ctheta_%s.json" % key))["rows"]}
    for r in J["rows"]:
        if r["tag"].startswith(("left", "right")) and r["tag"] not in ("left gap 1.5e-04", "right gap 1.5e-04"):
            continue
        x = r["x"]
        i = np.searchsorted(pts, x) - 1
        i = min(max(i, 0), len(pts) - 2)
        h = pts[i + 1] - pts[i]
        c = C.get(r["tag"])
        if c:
            q = [z for z in c["res"] if z["f"] == 0.5 and z["sign"] == 1][0]
            pred = 1 - (q["bmax"] / c["eta0"]) ** 2
            meas = q["min_F1_over_g"]
        else:
            pred = meas = float("nan")
        L.append("| %.4f | %.6f (%s) | %.2e | %.2e | %.2f | %.3f | %.3f | %.3f |" % (S["D"], x, r["tag"], h, r["head"]["R"], h / r["head"]["R"], r["R_omega_over_g"], pred, meas))
open(sys.argv[1], "w").write("\n".join(L) + "\n")
print("\n".join(L[:40]))
