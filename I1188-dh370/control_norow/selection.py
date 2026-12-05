"""the best-valued row of the cache by the selection of 6abfc6c5 (every row) and by the fixed one (fu = mp rows skipped)
usage: python3 selection.py CACHE"""
import json, sys
rows = [l for l in open(sys.argv[1]) if l.strip()]
print(len(rows), "rows,", sum(json.loads(l).get("fu") == "mp" for l in rows), "fu = mp")


def sel(skip):
    g = []
    for n, l in enumerate(rows, 1):
        r = json.loads(l)
        if (not (skip and r.get("fu") == "mp") and r.get("sig") and r.get("re") is not None
                and abs(complex(r["re"], r["im"])) >= 1e3 * r["sig"] and abs(r.get("r1", 0.17) - 0.17) < 1e-12):
            g.append((n, r))
    g.sort(key=lambda t: -abs(complex(t[1]["re"], t[1]["im"])) / t[1]["sig"])
    return g[0]


for skip in (False, True):
    n, r = sel(skip)
    print("fixed" if skip else "6abfc6c5", "selection: line", n, "A", r["A"], "wf", r["wf"], "fu", r.get("fu"),
          "|R|/sigma %.2e" % (abs(complex(r["re"], r["im"])) / r["sig"]))
