"""condition numbers of the three radius fits on typical discs, and ranges quoted in REPORT.md"""
import json
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import analysis as An  # noqa: E402
import disc as Dc  # noqa: E402
import states as St  # noqa: E402

for key, x in (("D3.045", 0.01), ("D3.05", 0.005), ("D3.1", 0.02), ("D3.04", 0.01)):
    S = St.load(key)
    nd = St.node_at(S, x)
    lam = An.choose_lam(S["D"], S["Delta"], nd)
    P = Dc.coeffs(S["D"], S["Delta"], nd, 300, lam)
    w = P[3][149:302]
    cols = np.argsort(-np.max(np.abs(w), axis=0))[:8]
    w = w[:, cols] / np.max(np.abs(w[:, cols]), axis=0)
    A = np.vstack([w[1:-1].ravel(), -w[:-2].ravel()]).T
    k = np.arange(150, 301)
    A1 = np.vstack([np.ones_like(k, float), 1.0 / k]).T
    A2 = np.vstack([np.ones_like(k, float), k.astype(float), np.log(k)]).T
    print(key, x, "cond two-term %.2f  DS %.2e  LS3 %.2e" % (np.linalg.cond(A), np.linalg.cond(A1), np.linalg.cond(A2)))
sf = []
for k in ["D3.1", "D3.05", "D3.045", "D3.0425", "D3.04"]:
    for r in json.load(open("results/discs_%s.json" % k))["rows"]:
        sf.append(r["head"]["sign_fraction"])
print("low-D sign flips per order: min %.2f max %.2f (n %d)" % (min(sf), max(sf), len(sf)))
md = json.load(open("results/mdep.json"))
v = [r["kappa_R"] * r["M"] for r in md if not r["flag_x0"] and r["M"] >= 80]
print("R*M*omega/g over %d mdep rows with M >= 80, not x=0: min %.1f max %.1f" % (len(v), min(v), max(v)))
print("mdep M=48 row:", [(r["label"], round(r["kappa_R"] * r["M"], 1)) for r in md if r["M"] == 48])
