"""cmpjson.py TREE_A TREE_B FILE...: leaves that differ between two JSON outputs (numbers: relative difference; strings: count)"""
import json, sys, math
a, b = sys.argv[1], sys.argv[2]
def walk(x, y, path, out):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k not in x or k not in y: out.append((path + "/" + k, "key", None)); continue
            walk(x[k], y[k], path + "/" + k, out)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y): out.append((path, "len", None)); return
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, f"{path}[{i}]", out)
    elif isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        if x != y: out.append((path, "num", abs(x - y) / max(abs(x), abs(y), 1e-300)))
    elif x != y:
        out.append((path, "str", None))
for f in sys.argv[3:]:
    try:
        x = json.load(open(f"{a}/solver/proof/{f}")); y = json.load(open(f"{b}/solver/proof/{f}"))
    except Exception as e:
        print(f"{f}: cannot compare ({type(e).__name__}: {e})"); continue
    out = []; walk(x, y, "", out)
    nums = [d for _, k, d in out if k == "num"]
    strs = [p for p, k, _ in out if k == "str"]
    sec = [p for p, k, d in out if p.split("/")[-1] in ("sec", "time", "seconds", "wall") ]
    real = [o for o in out if o[0].split("/")[-1] not in ("sec", "time", "seconds", "wall")]
    rn = [d for _, k, d in real if k == "num"]
    print(f"{f}: {len(real)} leaves differ ({len(rn)} numbers, max rel {max(rn) if rn else 0:.3g}; {sum(1 for _,k,_ in real if k=='str')} strings; {sum(1 for _,k,_ in real if k in ('key','len'))} shape)" + (" [only timings]" if not real and out else ""))
