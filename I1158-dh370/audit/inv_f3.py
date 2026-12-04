#!/usr/bin/env python3
"""Compare each stored inventory output with the same file of the F3 step 5 run (I1159-dh370/step5-F3, commit 2ab9d5f4).
usage: inv_f3.py REPO F3DIR > inv_f3.tsv"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO, F3 = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(REPO, "solver", "proof"))
import audit_run as A
rows = list(csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs2.tsv")), delimiter="\t"))[1:]
print("file\tstep\tstatus\tdetail")
for r in rows:
    f, inv = r[0], r[2]
    if not inv.startswith("output of "):
        continue
    step = inv[len("output of "):]
    st = os.path.join(REPO, "solver", "proof", f)
    nw = os.path.join(F3, f)
    if not os.path.exists(nw):
        print(f"{f}\t{step}\tno F3 file\t")
        continue
    c = A.cmp_json(nw, st) if f.endswith(".json") else A.cmp_text(nw, st)
    d = {k: v for k, v in c.items() if k not in ("status",)}
    print(f"{f}\t{step}\t{c['status']}\t{json.dumps(d)}")
