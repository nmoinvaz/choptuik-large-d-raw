"""The report's row table: the low rows of the two CSVs with the four misses and the time of each point."""
import csv, json, re, sys

sys.path.insert(0, r"C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv")
from series_low_a import leave_one_out

DATA = r"C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv\data"
OUT = r"C:\Users\nathan\Source\out-1326s89"
ABOVE = {8: [("46", 1.997465128174), ("50", 1.918980607575)], 9: [("46", 2.033855911566), ("50", 1.948220176121)]}

for sol, name in ((8, "eight"), (9, "nine")):
    with open(f"{DATA}/nodes_{name}.csv") as f:
        rows = [r for r in csv.DictReader(f) if r["D"] != "inf"]
    points = [(r["D"], float(r["Delta"])) for r in rows] + ABOVE[sol]
    with open(f"{OUT}/walk{sol}/walk.jsonl") as f:
        walk = {r["D"]: r for r in map(json.loads, f) if r["counts"]}
    with open(f"{OUT}/walk{sol}/solver.log", errors="replace") as f:
        solved = re.findall(r"== solution \d D (\S+) M (\d+) J (\d+) a (\S+): exit 0", f.read())
    print(f"\nSolution {sol}\n\n| D | Delta | M | J | J below | a | M step | J step | a step | leave-one-out | point, s |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for r in (r for r in rows if r["kind"] == "low"):
        w = walk[r["D"]]
        assert abs(float(w["Delta"]) - float(r["Delta"])) < 1e-11, (sol, r["D"])
        below = max(int(j) for D, M, j, a in solved if D == r["D"] and M == r["M"] and abs(float(a) - float(r["a"])) < 1e-6 and int(j) < int(r["J"]))
        print(f"| {r['D']} | {r['Delta']} | {r['M']} | {r['J']} | {below} | {r['a']} | {w['M_step']:+.0e} | {w['J_step']:+.0e} | {w['a_step']:+.0e} | "
              f"{leave_one_out(points, r['D'], float(r['Delta']), 6 if r['D'] == '19' else 8):+.0e} | {w['point_seconds']:.0f} |")
