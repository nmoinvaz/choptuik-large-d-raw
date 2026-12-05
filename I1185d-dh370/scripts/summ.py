"""summ.py OLD NEW: what moved between two float64_audit.csv: columns changed, verdict counts, and the rows whose err, cond or verdict moved, by check and by cause"""
import csv, collections, sys
rd = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8")))
old, new = rd(sys.argv[1]), rd(sys.argv[2])
assert [(r["check"], r["label"]) for r in old] == [(r["check"], r["label"]) for r in new], "rows differ"
o = dict(enumerate(old))
n = dict(enumerate(new))
cols = collections.Counter()
for k in o:
    for c in o[k]:
        if o[k][c] != n[k][c]:
            cols[c] += 1
print("columns changed:", dict(cols))
for c in ("verdict", "verdict_result", "status", "coverage", "tol_verdict"):
    print(c, "old", dict(collections.Counter(r[c] for r in old)), "new", dict(collections.Counter(r[c] for r in new)))
mv = collections.Counter(); chg = []
for k in o:
    a, b = o[k], n[k]
    if (a["verdict"], a["verdict_result"], a["status"]) != (b["verdict"], b["verdict_result"], b["status"]):
        mv[(a["verdict"], b["verdict"], a["verdict_result"], b["verdict_result"], a["status"], b["status"])] += 1
    if (a["err"], a["cond"], a["func"], a["where"]) != (b["err"], b["cond"], b["func"], b["where"]):
        chg.append(k)
print("verdict/status moves:", dict(mv))
print("rows whose err/cond/func/where moved:", len(chg), collections.Counter(o[k]["check"] for k in chg))
ex = collections.Counter()
for k in chg:
    a, b = o[k], n[k]
    ex[(a["func"], a["where"], a["err"], a["cond"], "->", b["func"], b["where"], b["err"], b["cond"])] += 1
for t, v in ex.most_common(12): print(v, t)
