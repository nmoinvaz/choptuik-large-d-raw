import json, sys, glob
R = "/home/sprite/out1328res/"
def load(n):
    return json.load(open(R + n + ".json"))
rows = [("s1_d4_M48", "first, 4"), ("s2_d8_M48", "second, 8"), ("s1_d3003_M48", "first, 3.003"), ("d40_new", "d40_new, 40.020065"), ("d40_old", "d40_old, 40.020065")]
print("| state | M | centre | interior max | cone | constraint | Omega_5 | vary |")
print("|---|---|---|---|---|---|---|---|")
for n, lab in rows:
    d = load(n)
    b = d["blocks"]
    mx = lambda x: max(x["mismatch"])
    cen = mx(b[0]); cone = mx(b[-1]); inner = max(mx(x) for x in b[1:-1])
    va = [x["vary"] for x in b if "vary" in x]
    print(f"| {lab} | {d['M']} | {cen:.1e} | {inner:.1e} | {cone:.1e} | {d['constraint']:.1e} | {d['omega5']:.1e} | {max(va) if va else float('nan'):.0e} |")
print()
o, n = load("d40_old"), load("d40_new")
print("old / new per block (max over the 7 mismatches):")
for a, b in zip(o["blocks"], n["blocks"]):
    print(f"  {a['block']:12s} old {max(a['mismatch']):.1e} new {max(b['mismatch']):.1e} ratio {max(a['mismatch'])/max(b['mismatch']):.0f}")
