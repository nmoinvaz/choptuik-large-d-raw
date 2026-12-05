"""diffcsv.py OLD.csv NEW.csv: rows of the audit table that moved, aligned by (check, label), then by order within a check"""
import csv, sys
from collections import Counter, defaultdict
old = list(csv.DictReader(open(sys.argv[1], newline="", encoding="utf-8")))
new = list(csv.DictReader(open(sys.argv[2], newline="", encoding="utf-8")))
print("rows", len(old), "->", len(new))
cols = list(new[0])
assert list(old[0]) == cols, (list(old[0]), cols)
ok = {"where", "tol_func", "worst_where"}
def key(r): return (r["check"], r["label"])
o, n = defaultdict(list), defaultdict(list)
for r in old: o[key(r)].append(r)
for r in new: n[key(r)].append(r)
same = [k for k in n if k in o and len(o[k]) == len(n[k])]
only_old = sorted((Counter(map(key, old)) - Counter(map(key, new))).elements())
only_new = sorted((Counter(map(key, new)) - Counter(map(key, old))).elements())
print("rows with the same (check, label):", sum(len(n[k]) for k in same), "; only in old:", len(only_old), "; only in new:", len(only_new))
chg = Counter(); verdict = []
for k in same:
    for a, b in zip(o[k], n[k]):
        for c in cols:
            if a[c] != b[c]:
                chg[c] += 1
                if c not in ok: verdict.append((k, c, a[c], b[c]))
print("columns that changed among the matched rows:", dict(chg))
print("changes in a column other than where/tol_func:", len(verdict))
for v in verdict[:40]: print("  ", v)
print("--- only in old"); [print("  ", k) for k in only_old]
print("--- only in new"); [print("  ", k) for k in only_new]
