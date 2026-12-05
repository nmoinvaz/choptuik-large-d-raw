"""cmpjson.py A.json B.json [LABEL]: the leaves of two json files that differ, the largest relative difference, and the quoted-unit keys"""
import json, sys
def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, p + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from flat(v, p + "[%d]" % i)
    else: yield p, o
a = dict(flat(json.load(open(sys.argv[1])))); b = dict(flat(json.load(open(sys.argv[2]))))
print(sys.argv[1], "vs", sys.argv[2], "| leaves", len(a), len(b), "same keys", a.keys() == b.keys())
same = nd = 0; rows = []
for k in a:
    x, y = a[k], b.get(k)
    if x == y: same += 1; continue
    nd += 1
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        rows.append((abs(x - y) / max(abs(x), abs(y), 1e-300), k, x, y))
    else: rows.append((9.0, k, x, y))
rows.sort(reverse=True)
print("identical", same, "differ", nd)
for r in rows[:int(sys.argv[3]) if len(sys.argv) > 3 else 8]: print("  %.2e %s %r %r" % r)
