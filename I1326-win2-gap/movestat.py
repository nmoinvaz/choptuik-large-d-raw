"""move of (B3,C3) from the predicted start, per tuned point of a grid jsonl: python movestat.py grid.jsonl"""
import json, sys, collections
best = {}
for line in open(sys.argv[1]):
    r = json.loads(line)
    k = (round(float(r["A"]), 9), round(float(r["w"]), 9))
    try:
        d = json.load(open(r["file"]))
        mv = max(abs(float(a) - float(b)) for a, b in zip(d["p_tuned"][2:], d["p_start"][2:]))
    except Exception:
        mv = None
    best.setdefault(k, []).append((r["status"], mv, r["from"], d.get("p_tuned", [None]*4)[2:]))
n = collections.Counter()
for k, v in best.items():
    mv = v[-1][1]
    n["<=1e-3" if mv is not None and mv <= 1e-3 else "<=5e-3" if mv is not None and mv <= 5e-3 else "<=2e-2" if mv is not None and mv <= 2e-2 else "more"] += 1
print(len(best), "points;", dict(n))
for k, v in sorted(best.items()):
    if v[-1][1] is None or v[-1][1] > 5e-3:
        print(k, [(s, m if m is None else float(f"{m:.2e}"), f) for s, m, f, p in v], v[-1][3])
