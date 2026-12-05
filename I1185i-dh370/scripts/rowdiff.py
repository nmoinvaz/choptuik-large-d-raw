"""rowdiff.py OLD.csv NEW.csv: the rows of float64_audit.csv (keyed by check and label) that differ, by check and by column"""
import csv, sys, collections
old = list(csv.DictReader(open(sys.argv[1])))
new = list(csv.DictReader(open(sys.argv[2])))
key = lambda r: (r["check"], r["label"])
od, nd = {key(r): r for r in old}, {key(r): r for r in new}
print(f"rows {len(old)} -> {len(new)}; only in old {len(set(od) - set(nd))}, only in new {len(set(nd) - set(od))}")
by, col = collections.Counter(), collections.Counter()
for k in od.keys() & nd.keys():
    d = [c for c in od[k] if od[k][c] != nd[k][c]]
    if d:
        by[k[0]] += 1
        col.update((k[0], c) for c in d)
print("changed rows by check:", dict(by), "total", sum(by.values()))
for k in sorted(od.keys() & nd.keys()):
    o, n = od[k], nd[k]
    if o != n:
        f = lambda r: f"{r['func'] or '-'} err {r['err'][:9] or '-'} margin {r['margin'][:9] or '-'} verdict_result {r['verdict_result'] or '-'} kind {r['kind']}"
        print(f"{k[0]:15} {k[1][:50]:50} | {f(o)} -> {f(n)}")
