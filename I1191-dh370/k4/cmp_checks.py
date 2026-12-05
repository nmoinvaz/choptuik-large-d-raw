"""cmp_checks.py K: every leaf of planted_checks_kK.json (working tree) that differs from HEAD's, with the relative change"""
import json, subprocess, sys
k = sys.argv[1]
p = f"solver/inner_amp/planted_checks_k{k}.json"
old = json.loads(subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True, text=True, check=True).stdout)
new = json.load(open(p))
rows = []
def walk(a, b, path):
    if isinstance(a, dict):
        assert a.keys() == b.keys(), path
        for x in a: walk(a[x], b[x], path + [x])
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, path + [str(i)])
    elif a != b:
        rel = abs(b - a) / abs(a) if isinstance(a, (int, float)) and a else float("nan")
        rows.append(("/".join(path), a, b, rel))
walk(old, new, [])
for r in rows:
    print(f"K{k} {r[0]:50s} stored {r[1]:.16g} routed {r[2]:.16g} rel {r[3]:.2e}")
print(f"K{k}: {len(rows)} leaves differ")
