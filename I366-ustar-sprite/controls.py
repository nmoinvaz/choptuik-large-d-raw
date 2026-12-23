import json, os, re
H = os.path.expanduser("~/out366x")
out = {}


def parse(path):
    d = {}
    if not os.path.exists(path):
        return d
    for ln in open(path):
        m = re.match(r"(.*?) exit (\d+)\s*(.*)$", ln.strip())
        if m:
            k = m.group(1).strip()
            new = dict(exit=int(m.group(2)), note=m.group(3).strip()[:200])
            if k in d:
                new["earlier_exits"] = d[k].get("earlier_exits", []) + [d[k]["exit"]]
            d[k] = new
    return d


for t, d in (("A", "final_A"), ("B", "repro_B"), ("C", "final_C"), ("D", "final_D")):
    out[t] = parse(f"{H}/{d}/done.txt")
out["default path, u* = 0.00919681"] = parse(f"{H}/ctl2/done.txt")
out["B, first controls (before the isfinite fix; old chain script)"] = parse(f"{H}/s2_B/ctl/done.txt")
json.dump(out, open(os.path.expanduser("~/w366x/solver/proof/b1_ustar_controls.json"), "w"), indent=1)
for k, v in out.items():
    print(k, len(v))
