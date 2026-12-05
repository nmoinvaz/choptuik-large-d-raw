"""Planted control of #1193 E1: form S's recursions reproduce hp's stored node fields inside each series' radius,
and a recursion with one coefficient changed does not.

usage: planted.py STATE.npz BAR_UVC BAR_X   (bars written before the runs, see REPORT.md)
For each recursion variant (none, ccoef, hcoef, noslave, evenD, sigma) the centre series is summed at the nodes with
x <= 0.75 x_c and the horizon series at the nodes with 1 - x^2 <= 0.9 rho_w, x_c and rho_w from the unmutated run
(e1.py's JSON for the same file). Exit 1 if the unmutated run misses a bar or a mutated one stays within it.
"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1193/solver/factored")
import e1lib as L  # noqa: E402
from fseries_s import FactoredS  # noqa: E402

path, bar_uvc, bar_x = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
S = L.load(path)
D, M = S["D"], S["M"]
om = 2 * np.pi / S["Delta"]
ej = json.load(open("/home/sprite/out1193/results/e1_%s.json" % S["meta"].get("_name", path.split("/")[-1][:-4])))
xc = ej["centre"]["rho_x_ds"]
rw = ej["horizon"]["raw"]["rho_w_ds"]
lam = ej["centre"]["lam"]
wK = ej["horizon"]["raw"]["wK"]
KC, KS = ej["centre"]["kc"], ej["horizon"]["raw"]["ks"]
cn = [nd for nd in S["nodes"] if nd["x"] <= 0.75 * xc]
hn = [nd for nd in S["nodes"] if (1 - nd["x"] ** 2) <= 0.9 * rw]
print("%s: D %.4f M %d  x_c %.5f  rho_w %.4f  centre nodes %s  horizon nodes %s" % (path.split("/")[-1], D, M, xc, rw, [n["x"] for n in cn], [n["x"] for n in hn]))
print("bars: U,V,c <= %.0e, X <= %.0e" % (bar_uvc, bar_x))
allok = True
for mut in ("", "ccoef", "hcoef", "noslave", "evenD", "sigma"):
    fc = FactoredS(D, M, kc=KC, zK=lam, mutate=mut)
    with np.errstate(all="ignore"):
        ce = fc.centre(S["p1"], S["c0"], om, lam=lam)
        fh = FactoredS(D, M, ks=KS, zK=1.0 - wK, mutate=mut)
        ho = fh.horizon(2 * S["mh"], om)
    worst = {"c": {"UVc": 0.0, "X": 0.0}, "h": {"UVc": 0.0, "X": 0.0}}
    for tag, nodes, ser, scale, t0 in (("c", cn, dict(zip("UVcX", ce["series"])), lam, None), ("h", hn, dict(zip("UVcX", ho["series"])), wK, 1)):
        for nd in nodes:
            x = nd["x"]
            t = (x * x / scale) if tag == "c" else ((1 - x * x) / scale)
            nf = L.node_fields(nd)
            for nm in "UVcX":
                with np.errstate(all="ignore"):
                    e = L.rel_err(L.eval_series(ser[nm], t), nf[nm])
                e = np.inf if not np.isfinite(e) else e
                key = "X" if nm == "X" else "UVc"
                worst[tag][key] = max(worst[tag][key], e)
    pas = {tag: worst[tag]["UVc"] <= bar_uvc and worst[tag]["X"] <= bar_x for tag in "ch"}
    both = pas["c"] and pas["h"]
    if mut == "":
        ok = both
    else:
        ok = not both  # a mutant must break at least one series
    allok = allok and ok
    print("  mutate=%-8s centre: U,V,c %.1e X %.1e [%s]   horizon: U,V,c %.1e X %.1e [%s]   -> %s" % (
        mut or "none", worst["c"]["UVc"], worst["c"]["X"], "pass" if pas["c"] else "FAIL", worst["h"]["UVc"], worst["h"]["X"],
        "pass" if pas["h"] else "FAIL", ("OK (passes)" if mut == "" else "OK (caught)") if ok else "BAD"))
print("PLANTED CONTROL", "PASS" if allok else "FAIL")
sys.exit(0 if allok else 1)
