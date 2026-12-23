import json, os, sys
R, O = sys.argv[1:3]; SKIP = ("sec", "time", "date", "wall", "json", "log", "argv", "cmd", "host", "seconds", "file", "label", "flow_file")
def walk(a, b, p, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if not any(s == k.lower() or k.lower().endswith("_" + s) for s in SKIP): walk(a.get(k), b.get(k), p + "/" + str(k), out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, f"{p}/{i}", out)
    elif a != b: out.append((p, str(a)[:50], str(b)[:50]))
bad = 0
for f in sorted(os.listdir(O)):
    if f.endswith(".json"):
        if not os.path.exists(os.path.join(R, f)): print("NO STORED", f); bad += 1; continue
        out = []; walk(json.load(open(os.path.join(R, f))), json.load(open(os.path.join(O, f))), "", out)
        print(f"{'same' if not out else 'DIFFERS'} {f} {len(out)} {out[:3] if out else ''}"); bad += bool(out)
sys.exit(1 if bad else 0)
