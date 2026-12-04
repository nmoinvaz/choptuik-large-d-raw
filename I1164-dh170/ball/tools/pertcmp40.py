import re, sys, os, json
B = "pert"
ids = "A1 A3 A4 B3 C2 C3 C4 E1 E2 E3 F1 F3 F4".split()
T = re.compile(r"[0-9.]+ ?s\b|\"(time|sec|seconds|wall)\": [0-9.e+-]+|/tmp\S*/(numpy|flint)_[01]/")
def norm(p):
    try: t = open(p).read()
    except FileNotFoundError: return None
    return T.sub("", t)
def jnorm(p):
    try: d = json.load(open(p))
    except Exception: return None
    def strip(x):
        if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if k not in ("time", "sec", "seconds", "wall")}
        if isinstance(x, list): return [strip(v) for v in x]
        return x
    return json.dumps(strip(d), sort_keys=True)
print(f"{'id':3s} {'numpy: p=40 vs p=0':>22s} {'flint: p=40 vs p=0':>22s}")
for i in ids:
    row = []
    for m in ("numpy", "flint"):
        diff = []
        for ext, f in (("out", norm), ("err", norm), ("json", jnorm), ("log", norm)):
            a, b = f(f"{B}/{m}_0/{i}.{ext}"), f(f"{B}/{m}_40/{i}.{ext}")
            if ext == "log":
                if i != "C4": continue
                a, b = f(f"{B}/{m}_0/solver/proof/b8m_scan_K4_box.log"), f(f"{B}/{m}_40/solver/proof/b8m_scan_K4_box.log")
            if (a is not None or b is not None) and a != b: diff.append(ext)
        row.append("DIFFERS(" + ",".join(diff) + ")" if diff else "same")
    print(f"{i:3s} {row[0]:>22s} {row[1]:>22s}")
