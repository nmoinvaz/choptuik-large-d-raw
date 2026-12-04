# categorize.py A.json B.json: the differing leaves of two checks files by category (count, largest relative difference)
import json, sys, re, collections
def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, p + f"[{i}]")
    else: yield p, x
a = dict(leaves(json.load(open(sys.argv[1])))); b = dict(leaves(json.load(open(sys.argv[2]))))
def cat(p):
    if "noise_shift" in p: return "project/noise_shift"
    if re.search(r"/(sigma|tau)\d+_rel", p): return "ring test sigma_rel, tau_rel (C-ARC)"
    if p.endswith("/truth") or "/truth" in p: return "ring test truth"
    if "G_minima" in p: return "combine G_minima"
    if "/trend_" in p: return "project trend_*"
    if "ratiolaw_d2" in p: return "converge ratiolaw_d2"
    return "other"
rows = collections.defaultdict(list)
for k in a:
    x, y = a[k], b.get(k)
    if x != y and isinstance(x, (int, float)) and isinstance(y, (int, float)):
        rows[cat(k)].append(abs(x - y) / max(abs(x), abs(y), 1e-300))
tot = 0
for c, v in sorted(rows.items(), key=lambda kv: -max(kv[1])):
    print(f"| {c} | {len(v)} | {max(v):.2e} |"); tot += len(v)
print(f"| total | {tot} | |")
