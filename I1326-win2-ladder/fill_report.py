"""Fills REPORT.md's placeholders from the march table, the walk logs, git and the parts below."""
import csv
import json
import subprocess
import sys

parts = json.load(open("report_parts.json", encoding="utf-8"))
rows = list(csv.DictReader(open("D:/choptuik-ladder8/hp/data/ladder_8up_march.csv")))
own = sorted((r for r in rows if r["ties"] == "own"), key=lambda r: float(r["D"]))
picked = []
for want in (63, 64, 66, 68, 70, 72, 74):
    r = min(own, key=lambda r: abs(float(r["D"]) - want))
    if abs(float(r["D"]) - want) < 0.3 and r not in picked:
        picked.append(r)
table = "Solution 6 on M 48, kf 5, tied to its own ratios:\n\n| D | Δ | A | h3/h1 | \\|F\\| |\n|---|---|---|---|---|\n"
table += "".join(f"| {float(r['D']):.5f} | {r['Delta'][:17]} | {r['A']} | {r['h3/h1']} | {r['|F|']} |\n" for r in picked)
table += f"\n{len(own)} of the {len(rows)} rows are own-tied.\n"
log = subprocess.run(["git", "-C", "D:/choptuik-ladder8", "log", "--reverse", "--format=- `%h` %s", "origin/wip/i1326-curve..HEAD"],
                     capture_output=True, text=True, encoding="utf-8", check=True).stdout
s = open("REPORT.md", encoding="utf-8").read()
for key, value in dict(parts, MARCH_TABLE=table, COMMITS=log.rstrip()).items():
    if s.count(key) != 1:
        sys.exit(f"{key}: {s.count(key)} places")
    s = s.replace(key, value)
open("REPORT.md", "w", encoding="utf-8", newline="").write(s)
print("filled", ", ".join(list(parts) + ["MARCH_TABLE", "COMMITS"]))
