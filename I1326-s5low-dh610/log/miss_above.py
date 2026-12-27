"""miss_above.py D: as miss.py, but only from rows above D (the prediction at the time D was solved); the prediction of Delta at D from the 6 nearest rows (series rows of points_series_s5low.csv and this task's POINT rows, the latter replacing a series row at the same D), in ln(D - 3), and its miss with the sum of the weights"""
import sys, json, csv
import mpmath as mp
mp.mp.dps = 50
D = mp.mpf(sys.argv[1]); var = lambda d: mp.log(mp.mpf(str(d)) - 3)
rows = {}
for r in csv.DictReader(open("/home/nathan/Source/choptuik-1326s5low/hp/data/points_series_s5low.csv")): rows[r["D"]] = ("series", mp.mpf(r["Delta"]))
for l in open("st/p5_points.jsonl"):
    r = json.loads(l); rows[str(r["D"])] = ("log", mp.mpf(r["Delta"]))
use = sorted((k for k in rows if mp.mpf(k) > D + mp.mpf('0.1')), key=lambda k: abs(var(k) - var(D)))[:6]
X = [var(k) for k in use]; x = var(D)
w = [mp.fprod((x - b) / (a - b) for j, b in enumerate(X) if j != i) for i, a in enumerate(X)]
p = sum(a * rows[k][1] for a, k in zip(w, use))
print("rows", [(k, rows[k][0]) for k in use]); print(f"prediction {mp.nstr(p, 13)}  sum of |weights| {mp.nstr(sum(abs(a) for a in w), 4)}")
if len(sys.argv) > 2: print(f"miss {mp.nstr(mp.mpf(sys.argv[2]) - p, 3)}")
