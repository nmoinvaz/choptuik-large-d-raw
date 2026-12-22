import csv, json, sys, os
sys.path.insert(0, os.path.expanduser('~/w1320/hp'))
import mpmath as mp, dd_parts
mp.mp.dps = 60
H = os.path.expanduser('~/w1320/hp')
KEEP = {("chain_fit", "fits d10"), ("chain_fit", "fits d6"), ("chain_fit", "fits d10 interp"), ("chain_fit", "fits d6 interp")}
pts = []
for r in [*csv.DictReader(open(H + "/data/delta_all.csv")), *csv.DictReader(open(H + "/data/delta_replaced.csv"))]:
    keep = (r["kind"], r["err_kind"]) in KEEP or (r["kind"] == "dd" and r["err_kind"].startswith("check"))
    if r["kind"] != "qd" and not keep: continue
    v = mp.fsum(dd_parts.part(r["Delta_q%d" % i]) for i in range(4) if r["Delta_q%d" % i])
    pts.append(dict(D=r["D"], kind=r["kind"], Delta=mp.nstr(v, 40), sigma=float(r["err"]), src=r["source"]))
# ladder rows: the table's direct and ladder_fit rows stand in (kind ladder)
for r in csv.DictReader(open(H + "/data/delta_all.csv")):
    if r["kind"] == "direct" and r["err"] and r["err_kind"].startswith("ladder err_sum"):
        pts.append(dict(D=r["D"], kind="ladder", Delta=r["Delta"], sigma=float(r["err"]), src=r["source"]))
pts.sort(key=lambda p: float(p["D"]))
json.dump(dict(folders=[], points=pts), open(sys.argv[1], "w"))
import collections; print(collections.Counter(p["kind"] for p in pts))
