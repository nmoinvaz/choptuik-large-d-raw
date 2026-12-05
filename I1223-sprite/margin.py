"""Post-hoc (#1223): how much h21's and h23's shifts at D 50000 could grow by D 100000 before reaching theta = 0.01 B,
against the log-slopes they showed between lower D. No verdict comes from it.   python3 -I margin.py SHIFTS.csv"""
import csv, math, sys
B = 2.1e-25; theta = 0.01 * B
t = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r["outcome"] in ("released", "floor"):
        t.setdefault(int(r["D"]), {})[int(r["harm"])] = float(r["shift"])
print(f"theta = {theta:.3e}; D 50000 -> 100000 is one doubling of D")
print("| n | |s| at D 50000 | margin theta/|s| | largest log-slope p allowed (2^p < margin) | observed slopes 10000-20000, 20000-50000 |")
print("|---|---|---|---|---|")
for n in (19, 21, 23):
    s50 = abs(t[50000][n]); m = theta / s50
    sl1 = math.log(abs(t[20000][n]) / abs(t[10000][n])) / math.log(2)
    sl2 = math.log(abs(t[50000][n]) / abs(t[20000][n])) / math.log(2.5)
    print(f"| h{n} | {s50:.3e} | {m:.3g} | {math.log2(m):.2f} | {sl1:+.2f}, {sl2:+.2f} |")
