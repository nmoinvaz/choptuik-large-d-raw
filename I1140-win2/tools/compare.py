"""the hp80 join records of I1126-mac (stored) against the reruns with main's profile_s (old, D 1000 only) and with the fix (new)"""
import json
import os
import subprocess
import sys

S = os.path.dirname(os.path.abspath(__file__))
RAW = "D:/choptuik-i1157-raw-push"
names = sys.argv[1:] or ["D1000", "D2000", "D4000", "D8000", "D20000s", "D10000"]
print(f"{'state':8s} {'':6s} {'p':>8s} {'m':>8s} {'c':>8s}  {'|F_fact| max':>12s} {'held part':>9s}  step 4   (log10 of |F_fact| per field; the stored note-table values are the first row)")
for nm in names:
    st = json.loads(subprocess.check_output(["git", "-C", RAW, "show", f"origin/main:I1126-mac/join/{nm}_hp80.json"], text=True))
    rows = [("stored", st)]
    for kind in ("old", "new"):
        f = f"{S}/runs/{kind}/{nm}_join.json"
        if os.path.exists(f):
            rows.append((kind, json.load(open(f))))
    for kind, d in rows:
        fl = d["fields"]
        print(f"{nm:8s} {kind:6s} {fl['p']['fact']:8.2f} {fl['m']['fact']:8.2f} {fl['c']['fact']:8.2f}  {d['fact']:12.2f} {d['held_part']:9.2f}  {d['step4']}")
    if len(rows) > 1:
        a, b = rows[0][1], rows[-1][1]
        print(f"{'':8s} {'move':6s} {b['fields']['p']['fact'] - a['fields']['p']['fact']:+8.2f} {b['fields']['m']['fact'] - a['fields']['m']['fact']:+8.2f} "
              f"{b['fields']['c']['fact'] - a['fields']['c']['fact']:+8.2f}  (log10 ratio, {rows[-1][0]} against stored)")
