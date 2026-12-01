"""#1129 measurement 3: measured C(N) slope c_1 (judge.json, fit through N 124 and 499) against the model's
log10((3 + a)/(2 + a)), and the offset C - model at each N. Usage: judge_slopes.py fam/judge.json"""
import json
import math
import sys

r = json.load(open(sys.argv[1]))["rows"]
print("a | c1 measured | c1 model | C - model, N 124 | C - model, N 499 | entry")
for a, row in r.items():
    if a == "inf":
        continue
    m = math.log10((3 + float(a)) / (2 + float(a)))
    e2, e1 = row.get("250"), row.get("1000")
    o2 = f"{e2['C'] - e2['model_C']:.2f}" if e2 else "-"
    o1 = f"{e1['C'] - e1['model_C']:.2f}" if e1 else "-"
    c1 = f"{row['c1']:.4f}" if row.get("c1") is not None else "-"
    void = "void at D 1e3 (K2)" if e1 and e1.get("K2") is False else ""
    print(f"{a} | {c1} | {m:.4f} | {o2} | {o1} | {void}")
