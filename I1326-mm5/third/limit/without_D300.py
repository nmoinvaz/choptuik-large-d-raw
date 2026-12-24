import sys; sys.path.insert(0, ".")
import mpmath as mp
from second_solution_limit import data, value
mp.mp.dps = 40
rows = {}
for r in data("third_solution.csv"):
    if r["solution"] == "third" and r["released"] == "13":
        rows[r["D"]] = mp.mpf(r["Delta"])
for name, drop in (("D >= 250", ()), ("D >= 250 without 300", ("300",))):
    y = {d: v for d, v in rows.items() if float(d) >= 250 and d not in drop}
    ds = sorted(y, key=float)
    fits = [(k, value(y, ds[-k:])[0]) for k in (4, 5, 6, 7) if k <= len(ds)]
    print(name, len(ds), "points; limits", " ".join(f"K{k} {mp.nstr(v, 11)}" for k, v in fits))
    for d in ds[1:-1]:
        near = sorted((x for x in y if x != d), key=float)
        v, w = value(y, near, 1 / (mp.mpf(d) - 2))
        print("   left out", d, "off by", mp.nstr(v - y[d], 3), "weight", mp.nstr(w, 3))
