"""diag_fields.py A.json B.json: the fields of two peak_plants.json that differ, grouped by block (errors, own, twins, twins_ctx) and leaf
name: how many, how many differ, the largest relative difference. The inputs of the minimisation (errors, own) show whether the two
machines solved the same problem."""
import json
import sys

A, B = (json.load(open(p))["nodes"] for p in sys.argv[1:3])


def walk(a, b, path, out):
    if isinstance(a, dict):
        for k in a:
            walk(a[k], b[k], path + "/" + k, out)
    elif isinstance(a, list):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f"{path}[{i}]", out)
    elif isinstance(a, float):
        out.append((abs(a - b) / max(abs(a), abs(b), 1e-300), path))


out = []
walk(A, B, "", out)
groups = {}
for r, p in out:
    parts = p.split("/")
    g = [x for x in parts[2:] if x in ("errors", "own", "twins", "twins_ctx")][0] + ":" + parts[-1].split("[")[0].split(":")[0]
    d = groups.setdefault(g, [0, 0, 0.0])
    d[0] += 1
    d[1] += r > 0
    d[2] = max(d[2], r)
print("block:leaf, number of floats, number that differ, largest relative difference")
for g, (n, nd, mx) in sorted(groups.items()):
    if not g.endswith(":seconds"):
        print(f"  {g:36s} {n:4d} {nd:4d} {mx:.1e}")
