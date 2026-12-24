#!/usr/bin/env python3
"""The report's lists, from gap_count.py's CSV and area 10's grid: list10.py CSV. Every leaf cell that is not CLEAR, as
merged A intervals per class and w strip (with the number of cells in each), the cells with nonzero winding one by one,
and every point recorded "no value" with its last step. A cell is "open" (t5) if w1 <= 0.4 and A0 >= 5.65."""
import csv
import json
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
EPS = 1e-9


def is_open(r):
    return float(r["w1"]) <= 0.4 + EPS and float(r["A0"]) >= 5.65 - EPS


with open(sys.argv[1]) as fh:
    rows = [r for r in csv.DictReader(fh) if r["gap"] == "10"]
area = lambda rs: sum((float(r["A1"]) - float(r["A0"])) * (float(r["w1"]) - float(r["w0"])) for r in rs)  # noqa: E731
total = area(rows)
print("class | cells | share of area")
for name, rs in [("open (w <= 0.4, A >= 5.65)", [r for r in rows if is_open(r)])] + [
        (c, [r for r in rows if r["class"] == c and not is_open(r)]) for c in ("CLEAR", "REFINE", "INCOMPLETE", "ZERO")]:
    print(f"{name} | {len(rs)} | {100 * area(rs) / total:.2f}%")
print("\nnot CLEAR: class | w strip | A intervals (cells)")
keys = sorted({("open" if is_open(r) else r["class"], float(r["w0"]), float(r["w1"])) for r in rows
               if r["class"] != "CLEAR" or is_open(r)}, key=lambda k: (k[1], k[2], k[0]))
for cl, w0, w1 in keys:
    rs = sorted((r for r in rows if float(r["w0"]) == w0 and float(r["w1"]) == w1
                 and ("open" if is_open(r) else r["class"]) == cl), key=lambda r: float(r["A0"]))
    spans = []
    for r in rs:
        a0, a1 = float(r["A0"]), float(r["A1"])
        if spans and abs(spans[-1][1] - a0) < EPS:
            spans[-1][1], spans[-1][2] = a1, spans[-1][2] + 1
        else:
            spans.append([a0, a1, 1])
    print(f"{cl} | {w0:g}-{w1:g} | " + ", ".join(f"{a:g}-{b:g} ({n})" for a, b, n in spans))
wound = [r for r in rows if r["winding"] not in ("", "0")]
print(f"\ncells with nonzero winding: {len(wound)}: A | w | winding | largest step, deg | class | reason")
for r in sorted(wound, key=lambda r: (float(r["w0"]), float(r["A0"]))):
    print(f"{r['A0']}-{r['A1']} | {r['w0']}-{r['w1']} | {int(r['winding']):+d} | {r['max_step_deg']} | {r['class']} | "
          f"{r['reason']}")
last = {}
with open(f"{OUT}/count/gap10/g_grid.jsonl") as fh:
    for line in fh:
        d = json.loads(line)
        last[(float(d["A"]), float(d["w"]))] = d
dead = sorted(k for k, d in last.items() if d["status"] == "no value")
print(f"\nno value at the 6-minute CPU limit: {len(dead)} points: A | w | path leg | t | h | steps")
for k in dead:
    s = last[k].get("last_step") or {}
    print(f"{k[0]:.9g} | {k[1]:.9g} | {s.get('leg', '')} | {s.get('t', '')} | {s.get('h', '')} | {s.get('steps', '')}")
