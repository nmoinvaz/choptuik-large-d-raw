"""tuned B3 and C3 over a grid's points, one table each, rows w, columns A: python tab.py grid.jsonl A0 A1"""
import json, sys
best = {}
for line in open(sys.argv[1]):
    r = json.loads(line)
    k = (round(float(r["A"]), 9), round(float(r["w"]), 9))
    d = json.load(open(r["file"]))
    best[k] = [float(x) for x in d["p_tuned"][2:]]
a0, a1 = float(sys.argv[2]), float(sys.argv[3])
As = sorted({k[0] for k in best if a0 <= k[0] <= a1 and abs(k[0] * 20 - round(k[0] * 20)) < 1e-9 and (round(k[0] * 20) % 2 == 1)})
ws = sorted({k[1] for k in best})
for i, name in ((0, "B3"), (1, "C3")):
    print(name, "A:", As)
    for w in ws:
        print(f"{w:5.2f} " + " ".join(f"{best[(a, w)][i]:8.4f}" if (a, w) in best else "       ." for a in As))
