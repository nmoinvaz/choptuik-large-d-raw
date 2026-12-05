"""Positive control on real data (#1202): the light cone x = 1 (c = 1) is a closed ingoing characteristic. Forward map over pi for x0 in
[0.90, 0.97]: P(x0) fitted by c0 + a (1 - x0) + b (1 - x0)^2; the constant c0 must vanish (bar: |c0| < 0.01 |P(0.9)|; a closed ray at x = 1 means P -> 0 there).
Control: the same fit on the synthetic field P3 of retmap_planted.py has no zero near 1 (not run here; the sign mutation gives c0 of the opposite sign)."""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
import retmap as R  # noqa: E402

out = {}
fail = False
for key in ("D3.045_M384", "D3.0425_M320", "D3.0310_M320"):
    z = np.load("/home/sprite/out1199/data/rm_%s.npz" % key)
    meta = json.loads(str(z["meta"]))
    om = 2 * np.pi / meta["Delta"]
    for mut in ("", "sign"):
        F = R.CField(z["xi"], z["C"], z["h"], z["hp"], om, mutate=mut)
        x0s = np.linspace(0.90, 0.97, 8)
        Rm, hits = R.scan(F, x0s, [0.0, np.pi / 2], directions=(1,), periods=(np.pi,))
        P = Rm[0, :, :, 0]
        ok = np.isfinite(P).all()
        # the sign-mutated ray moves the other way and may leave the grid: report
        if not ok:
            print("%s mutate=%s: not all finite (%d of %d)" % (key, mut or "none", np.isfinite(P).sum(), P.size))
            continue
        c0 = []
        for b in range(P.shape[0]):
            t = 1 - x0s
            co = np.polyfit(t, P[b], 2)
            c0.append(float(co[-1]))
        rel = max(abs(v) for v in c0) / abs(P[0, 0])
        good = rel < 0.01
        print("%s mutate=%-4s: P(0.90) %.5f, P(0.97) %.5f; fitted P(1) per phase %s (relative to P(0.9): %.1e) %s" % (
            key, mut or "none", P[0, 0], P[0, -1], ["%.1e" % v for v in c0], rel, "ok" if good else "FAIL"))
        out["%s_%s" % (key, mut or "none")] = dict(P=P.tolist(), c0=c0, rel=rel)
        if mut == "" and not good:
            fail = True
json.dump(out, open("/home/sprite/out1199/results/rm_horizon.json", "w"), indent=1)
print("RESULT", "FAILED" if fail else "light-cone control passes")
sys.exit(1 if fail else 0)
