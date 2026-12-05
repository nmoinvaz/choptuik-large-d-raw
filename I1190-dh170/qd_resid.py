#!/usr/bin/env python3
"""qd_resid.py HP_DIR DATA [--mode=plain|qd_fixed|qd_err] [--cuts=16x,36]: the qd rows' distance from the accepted
rational fits (sing_types.accepted_fits at the cut, as reach and ratscan run it), by source file of the row. data -
fit is evaluated at every qd row of the cut, not only at the thinned rows the fit used. Prints, per source: the
rows, the median over fits of the median signed (data - fit), the largest |data - fit| over fits and rows, the
table err and sigma of the rows, and the largest |data - fit| / sigma."""
import json
import statistics
import sys

hp, data = sys.argv[1], sys.argv[2]
args = dict(a.lstrip("-").split("=", 1) for a in sys.argv[3:] if "=" in a)
sys.path.insert(0, hp)
sys.argv = ["x", "reach", data, "--thin_dd=120"]
import mpmath as mp                                                                          # noqa: E402
import sing_core as S                                                                        # noqa: E402
import sing_sigma_check as C                                                                 # noqa: E402
import sing_types as T                                                                       # noqa: E402

mode = args.get("mode", "plain")
S.sigma_eff = C.mutant(mode) if mode != "plain" else C.SIGMA_EFF
src = {float(p["D"]): p["src"] for p in json.load(open(data))["points"] if p["kind"] == "qd"}
grp = lambda D: "delta_kf21" if "delta_kf21" in src[D] else "delta_qd"                    # noqa: E731
for cut in args.get("cuts", "16x,36").split(","):
    kw = dict(C.CUTS[cut])
    pts = S.load(data, kinds=("ladder", "qd", "dd"), thin=C.THIN, **kw)
    allq = S.load(data, kinds=("qd",), **kw)
    fits = T.accepted_fits(pts, [2, 3, 4, 5, 6], 1 if cut == "16x" else 2)
    print("mode %s, cut %s: %d accepted fits (%s)" % (mode, cut, len(fits), ", ".join("[%d/%d]" % k for k, _ in fits)))
    for g in ("delta_qd", "delta_kf21"):
        rows = [p for p in allq if grp(float(p["D"])) == g]
        tab = S.load(data, kinds=("qd",), sig="table", **kw)
        err = [p["sigma"] for p in tab if grp(float(p["D"])) == g]
        if not fits or not rows:
            print("  %-10s %d rows, no fits" % (g, len(rows)))
            continue
        d = [[float(p["y"] - f(p["e"])) for p in rows] for _, f in fits]
        med = statistics.median(statistics.median(v) for v in d)
        big = max(abs(x) for v in d for x in v)
        sig = [p["sigma"] for p in rows]
        worst = max(abs(x) / s for v in d for x, s in zip(v, sig))
        print("  %-10s %2d rows, table err %.1e-%.1e, sigma %.1e-%.1e: median data - fit %+.2e, max |data - fit| %.2e,"
              " max |data - fit| / sigma %.1f" % (g, len(rows), min(err), max(err), min(sig), max(sig), med, big, worst))
